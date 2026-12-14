"""Bảng xe đỗ / xe chạy theo camera: tách lệch calibration khỏi lệch đồng bộ thời gian.

Dùng cùng độ lệch hình chiếu (px) với fusion_checks_l2.py, không tốn lượt mở ảnh.

  python scripts/park_vs_move.py --seq data/sequence_01 data/sequence_02 data/sequence_03 data/sequence_04 \
      --thresholds ket-qua/thresholds.yaml --out ket-qua/park_vs_move.md

Đọc bảng:
- Xe đỗ lệch > ngưỡng calib (≈ 9 px với 0,5°) và xe chạy lệch tương đương  -> nghi calibration (SNS).
- Xe đỗ khớp, xe chạy lệch hơn xe đỗ > moving_px, độ dốc theo tốc độ > 0  -> nghi đồng bộ (SNS/PRC).
- "Từ frame": frame đầu tiên mà trung vị mọi xe trên camera vượt ngưỡng calib liên tục calib_min_frames frame.
- Độ dốc (px per m/s) và hệ số chặn (px) là hồi quy px ~ tốc độ track (nhánh C): dốc ≠ 0 -> đồng bộ, chặn ≠ 0 -> calib.
- Nhánh C: CUSUM một phía trên chuỗi trung vị px theo frame (calib) và chuỗi chênh chạy − đỗ theo frame (đồng bộ)
  ước lượng frame bắt đầu (chạy xuôi) và frame kết thúc (chạy ngược). Mốc μ0 calib = trung vị mọi frame mọi camera
  trong lần chạy; k = nửa ngưỡng (calib: 0,5° ≈ 8,7 px → 4,35 px; đồng bộ: moving_px / 2), h = 2 × ngưỡng.
  Hồi quy Theil–Sen px ~ tốc độ trên trung vị từng track trong cửa sổ lỗi (bền với track ở mép ảnh).
Đây là gợi ý để chọn chỗ mở ảnh, không phải kết luận.
"""
import argparse
import math
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fusion_checks_l2 import DEFAULTS, load_context, runs  # noqa: E402


def med(values):
    return float(np.median(values)) if values else float("nan")


def fmt(value, digits=1):
    return "–" if value is None or (isinstance(value, float) and math.isnan(value)) else f"{value:.{digits}f}"


def cusum(series, mu0, k, h):
    """CUSUM một phía tăng. series: list (frame, value) theo thứ tự. Trả (frame bắt đầu ước lượng, frame báo động) hoặc None."""
    total, last_zero = 0.0, series[0][0] - 1 if series else 0
    for frame, value in series:
        total = max(0.0, total + value - mu0 - k)
        if total == 0.0:
            last_zero = frame
        if total > h:
            return last_zero + 1 if last_zero + 1 <= frame else frame, frame
    return None


def cusum_window(series, mu0, k, h):
    """(bắt đầu, kết thúc, frame báo động) từ CUSUM xuôi và ngược, hoặc None."""
    fwd = cusum(series, mu0, k, h)
    if not fwd:
        return None
    rev = [(-f, v) for f, v in reversed(series)]
    back = cusum(rev, mu0, k, h)
    end = -back[0] if back else series[-1][0]
    return fwd[0], end, fwd[1]


def theil_sen(points):
    """points: list (x, y). Trả (dốc, chặn) bền với điểm ngoại lai, hoặc (nan, nan)."""
    slopes = [(y2 - y1) / (x2 - x1) for i, (x1, y1) in enumerate(points) for x2, y2 in points[i + 1:] if abs(x2 - x1) > 1.0]
    if not slopes:
        return float("nan"), float("nan")
    slope = float(np.median(slopes))
    return slope, float(np.median([y - slope * x for x, y in points]))


def onset(rows, tol_px, min_frames):
    per_frame = {}
    for r in rows:
        per_frame.setdefault(r["frame"], []).append(r["px"])
    bad = [f for f, v in per_frame.items() if np.median(v) > tol_px]
    found = runs(bad, min_frames)
    return found[0] if found else None


def analyse(ctx, th, mu0):
    out = []
    for cam, intrinsic in ctx["calib"]["intrinsic"].items():
        tol_px = intrinsic[0][0] * math.tan(math.radians(th["calib_deg"]))
        rows = [r for r in ctx["residuals"] if r["cam"] == cam]
        parked = [r["px"] for r in rows if not r["moving"]]
        moving = [r["px"] for r in rows if r["moving"]]
        speeds = np.array([ctx["speeds"][r["track_id"]] for r in rows])
        px = np.array([r["px"] for r in rows])
        slope = intercept = float("nan")
        if len(rows) >= 3 and np.ptp(speeds) > 0.5:
            slope, intercept = (float(v) for v in np.polyfit(speeds, px, 1))
        span = onset(rows, tol_px, th["calib_min_frames"])
        frames = sorted({r["frame"] for r in rows})
        med_series = [(f, float(np.median([r["px"] for r in rows if r["frame"] == f]))) for f in frames]
        gap_series = []
        for f in frames:
            mv = [r["px"] for r in rows if r["frame"] == f and r["moving"]]
            st = [r["px"] for r in rows if r["frame"] == f and not r["moving"]]
            if mv and st:
                gap_series.append((f, float(np.median(mv) - np.median(st))))
        win_calib = cusum_window(med_series, mu0, tol_px / 2, 2 * tol_px) if med_series else None
        win_sync = cusum_window(gap_series, 0.0, th["moving_px"] / 2, 2 * th["moving_px"]) if gap_series else None
        win = win_calib or win_sync
        lo, hi = (win[0], win[1]) if win else (frames[0] if frames else 0, frames[-1] if frames else 0)
        per_track = {}
        for r in rows:
            if lo <= r["frame"] <= hi:
                per_track.setdefault(r["track_id"], []).append(r["px"])
        ts_slope, ts_icpt = theil_sen([(ctx["speeds"][t], float(np.median(v))) for t, v in per_track.items()])
        gap = med(moving) - med(parked)
        if not rows:
            hint = "không có hình chiếu"
        elif med(parked) > tol_px:
            hint = "nghi calibration"
        elif moving and gap > th["moving_px"]:
            hint = "nghi đồng bộ"
        elif moving and gap > th["moving_px"] / 2 and slope > 0.5:
            hint = "dấu hiệu đồng bộ yếu (dưới moving_px, dốc > 0)"
        elif not parked or not moving:
            hint = "thiếu xe đỗ hoặc xe chạy"
        else:
            hint = "trong ngưỡng"
        out.append({
            "seq": ctx["seq"], "cam": cam, "tol": tol_px,
            "n_parked": len(parked), "parked": med(parked), "n_moving": len(moving), "moving": med(moving),
            "gap": gap, "slope": slope, "intercept": intercept,
            "onset": f"{span[0]}–{span[1]}" if span else "–", "hint": hint,
            "cusum_calib": f"{win_calib[0]}–{win_calib[1]} (báo ở {win_calib[2]})" if win_calib else "–",
            "cusum_sync": f"{win_sync[0]}–{win_sync[1]} (báo ở {win_sync[2]})" if win_sync else "–",
            "window": f"{lo}–{hi}", "ts_slope": ts_slope, "ts_icpt": ts_icpt, "n_tracks": len(per_track),
        })
    return out


def to_markdown(results, th):
    lines = [
        "# Xe đỗ / xe chạy theo camera · Day 27",
        "",
        f"Ngưỡng: `calib_deg={th['calib_deg']}` (≈ {results[0]['tol']:.1f} px ở fx = 1000), "
        f"`moving_px={th['moving_px']}`, `moving_speed_ms={th['moving_speed_ms']}`, `calib_min_frames={th['calib_min_frames']}`."
        if results else "",
        "",
        "| Sequence | Camera | Xe đỗ: n / trung vị px | Xe chạy: n / trung vị px | Chạy − đỗ (px) | Dốc (px per m/s) | Chặn (px) | Lệch từ frame | Gợi ý |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |",
    ]
    for r in results:
        lines.append(
            f"| {r['seq']} | {r['cam']} | {r['n_parked']} / {fmt(r['parked'])} | {r['n_moving']} / {fmt(r['moving'])} | "
            f"{fmt(r['gap'])} | {fmt(r['slope'], 2)} | {fmt(r['intercept'])} | {r['onset']} | {r['hint']} |"
        )
    lines += [
        "",
        "## Nhánh C · CUSUM và hồi quy theo camera",
        "",
        f"CUSUM calib: μ0 = {results[0]['mu0']:.1f} px (trung vị mọi frame mọi camera), k = {results[0]['tol'] / 2:.2f} px, h = {2 * results[0]['tol']:.1f} px. "
        f"CUSUM đồng bộ: μ0 = 0, k = {th['moving_px'] / 2:.1f} px, h = {2 * th['moving_px']:.1f} px. "
        "Theil–Sen tính trên trung vị px của từng track trong cửa sổ lỗi (không có cửa sổ thì cả sequence)."
        if results else "",
        "",
        "| Sequence | Camera | CUSUM calib: frame bắt đầu–kết thúc | CUSUM đồng bộ: frame bắt đầu–kết thúc | Cửa sổ hồi quy | Track | Dốc Theil–Sen (px per m/s) | Chặn Theil–Sen (px) |",
        "| --- | --- | --- | --- | --- | ---: | ---: | ---: |",
    ]
    for r in results:
        lines.append(
            f"| {r['seq']} | {r['cam']} | {r['cusum_calib']} | {r['cusum_sync']} | {r['window']} | {r['n_tracks']} | "
            f"{fmt(r['ts_slope'], 2)} | {fmt(r['ts_icpt'])} |"
        )
    lines += ["", "Đọc: chặn lớn, dốc ≈ 0 → calibration; chặn ≈ 0, dốc > 0 → đồng bộ.",
              "", "Gợi ý chỉ để chọn chỗ mở ảnh; kết luận ghi sau khi xác nhận trên CVAT và có dòng trong `audit_log.csv`."]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seq", nargs="+", required=True)
    parser.add_argument("--thresholds", required=True)
    parser.add_argument("--out")
    args = parser.parse_args()
    th = {**DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}
    contexts = [load_context(seq, th) for seq in args.seq]
    per_frame = []
    for ctx in contexts:
        for cam in ctx["calib"]["intrinsic"]:
            for f in {r["frame"] for r in ctx["residuals"] if r["cam"] == cam}:
                per_frame.append(np.median([r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f]))
    mu0 = float(np.median(per_frame)) if per_frame else 0.0
    results = [row for ctx in contexts for row in analyse(ctx, th, mu0)]
    for row in results:
        row["mu0"] = mu0
    text = to_markdown(results, th)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"{len(results)} dòng camera × sequence -> {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
