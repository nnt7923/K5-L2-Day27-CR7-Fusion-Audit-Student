# Xe đỗ / xe chạy theo camera · Day 27 · sequence 05 (hold-out, sau tag lock-d27)

Ngưỡng: `calib_deg=0.5` (≈ 8.7 px ở fx = 1000), `moving_px=5.0`, `moving_speed_ms=3.0`, `calib_min_frames=3`.

| Sequence | Camera | Xe đỗ: n / trung vị px | Xe chạy: n / trung vị px | Chạy − đỗ (px) | Dốc (px per m/s) | Chặn (px) | Lệch từ frame | Gợi ý |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| sequence_05 | cam01 | 120 / 5.4 | 69 / 3.2 | -2.2 | -0.20 | 7.9 | 12–19 | trong ngưỡng |
| sequence_05 | cam03 | 85 / 2.3 | 64 / 2.6 | 0.3 | 0.04 | 2.5 | – | trong ngưỡng |
| sequence_05 | cam05 | 100 / 2.2 | 63 / 2.1 | -0.1 | -0.04 | 2.8 | – | trong ngưỡng |

## Nhánh C · CUSUM và hồi quy theo camera

CUSUM calib: μ0 = 2.4 px (trung vị mọi frame mọi camera), k = 4.36 px, h = 17.5 px. CUSUM đồng bộ: μ0 = 0, k = 2.5 px, h = 10.0 px. Theil–Sen tính trên trung vị px của từng track trong cửa sổ lỗi (không có cửa sổ thì cả sequence).

| Sequence | Camera | CUSUM calib: frame bắt đầu–kết thúc | CUSUM đồng bộ: frame bắt đầu–kết thúc | Cửa sổ hồi quy | Track | Dốc Theil–Sen (px per m/s) | Chặn Theil–Sen (px) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| sequence_05 | cam01 | 12–19 (báo ở 14) | – | 12–19 | 9 | -0.12 | 13.0 |
| sequence_05 | cam03 | – | – | 0–19 | 9 | -0.01 | 2.8 |
| sequence_05 | cam05 | – | – | 0–19 | 9 | 0.03 | 2.0 |

Đọc: chặn lớn, dốc ≈ 0 → calibration; chặn ≈ 0, dốc > 0 → đồng bộ.

Gợi ý chỉ để chọn chỗ mở ảnh; kết luận ghi sau khi xác nhận trên CVAT và có dòng trong `audit_log.csv`.
