# Xe đỗ / xe chạy theo camera · Day 27

Ngưỡng: `calib_deg=0.5` (≈ 8.7 px ở fx = 1000), `moving_px=5.0`, `moving_speed_ms=3.0`, `calib_min_frames=3`.

| Sequence | Camera | Xe đỗ: n / trung vị px | Xe chạy: n / trung vị px | Chạy − đỗ (px) | Dốc (px per m/s) | Chặn (px) | Lệch từ frame | Gợi ý |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| sequence_01 | cam01 | 120 / 2.4 | 69 / 2.0 | -0.4 | -0.00 | 2.8 | – | trong ngưỡng |
| sequence_01 | cam03 | 80 / 15.8 | 69 / 13.3 | -2.6 | -0.13 | 13.2 | 8–19 | nghi calibration |
| sequence_01 | cam05 | 100 / 2.4 | 60 / 2.2 | -0.3 | 0.00 | 2.7 | – | trong ngưỡng |
| sequence_02 | cam01 | 100 / 1.7 | 70 / 2.3 | 0.6 | 0.06 | 2.1 | – | trong ngưỡng |
| sequence_02 | cam03 | 60 / 1.6 | 71 / 3.1 | 1.5 | 0.11 | 2.1 | – | trong ngưỡng |
| sequence_02 | cam05 | 80 / 2.1 | 60 / 2.5 | 0.4 | 0.03 | 2.5 | – | trong ngưỡng |
| sequence_03 | cam01 | 120 / 2.2 | 69 / 1.7 | -0.5 | -0.04 | 2.8 | – | trong ngưỡng |
| sequence_03 | cam03 | 80 / 2.1 | 69 / 2.2 | 0.2 | 0.04 | 2.2 | – | trong ngưỡng |
| sequence_03 | cam05 | 100 / 2.1 | 61 / 9.6 | 7.5 | 1.98 | 1.3 | – | nghi đồng bộ |
| sequence_04 | cam01 | 120 / 2.6 | 76 / 2.1 | -0.5 | -0.08 | 4.1 | – | trong ngưỡng |
| sequence_04 | cam03 | 60 / 1.8 | 76 / 2.9 | 1.1 | 0.09 | 2.3 | – | trong ngưỡng |
| sequence_04 | cam05 | 80 / 3.1 | 63 / 2.3 | -0.8 | -0.12 | 4.0 | – | trong ngưỡng |

## Nhánh C · CUSUM và hồi quy theo camera

CUSUM calib: μ0 = 2.4 px (trung vị mọi frame mọi camera), k = 4.36 px, h = 17.5 px. CUSUM đồng bộ: μ0 = 0, k = 2.5 px, h = 10.0 px. Theil–Sen tính trên trung vị px của từng track trong cửa sổ lỗi (không có cửa sổ thì cả sequence).

| Sequence | Camera | CUSUM calib: frame bắt đầu–kết thúc | CUSUM đồng bộ: frame bắt đầu–kết thúc | Cửa sổ hồi quy | Track | Dốc Theil–Sen (px per m/s) | Chặn Theil–Sen (px) |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| sequence_01 | cam01 | – | – | 0–19 | 10 | -0.02 | 2.1 |
| sequence_01 | cam03 | 8–19 (báo ở 9) | – | 8–19 | 8 | -0.06 | 18.3 |
| sequence_01 | cam05 | – | – | 0–19 | 9 | 0.01 | 2.8 |
| sequence_02 | cam01 | – | – | 0–19 | 9 | 0.03 | 1.7 |
| sequence_02 | cam03 | – | – | 0–19 | 7 | 0.09 | 1.6 |
| sequence_02 | cam05 | – | – | 0–19 | 8 | 0.05 | 2.1 |
| sequence_03 | cam01 | – | – | 0–19 | 10 | 0.01 | 1.8 |
| sequence_03 | cam03 | – | – | 0–19 | 8 | 0.05 | 1.9 |
| sequence_03 | cam05 | – | 0–14 (báo ở 0) | 0–14 | 9 | 3.06 | 0.4 |
| sequence_04 | cam01 | – | – | 0–19 | 10 | -0.11 | 3.1 |
| sequence_04 | cam03 | – | – | 0–19 | 7 | 0.03 | 2.3 |
| sequence_04 | cam05 | – | – | 0–19 | 8 | -0.07 | 3.4 |

Đọc: chặn lớn, dốc ≈ 0 → calibration; chặn ≈ 0, dốc > 0 → đồng bộ.

Gợi ý chỉ để chọn chỗ mở ảnh; kết luận ghi sau khi xác nhận trên CVAT và có dòng trong `audit_log.csv`.
