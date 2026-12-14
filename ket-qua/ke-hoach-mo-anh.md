# Kế hoạch mở ảnh · nhóm CR7 · seq 01–04

Lập từ `flags_01..04.csv` và `park_vs_move.md` (ngưỡng trong `ket-qua/thresholds.yaml`). 8 cờ trên 6 luật gốc (2 luật mới nhánh B `point_drop`, `floating` không có cờ ở seq 01–04): luật nào cũng < 3 cờ, nên xem **tất cả** cờ.
Kế hoạch dùng **14 / 30 lượt** (seq01: 4, seq02: 1, seq03: 7, seq04: 2), giữ **16 lượt** cho seq05. Mỗi track tối đa 2 lượt.

Mỗi dòng mở xong: người xem báo Hiếu (P3) ghi `audit_log.csv` (`reason` = cột Lý do, `finding` = điều thật sự nhìn thấy + số px nếu có), rồi báo Phúc (P2) điền `checked/correct` vào dòng cờ.
Ưu tiên camera có hộp gần giữa ảnh (CVAT bỏ méo ống kính, mép ảnh lệch thêm).

| # | Máy (người) | seq | frame | track | cam | Cờ / luật | Lý do mở (`reason`) | Cần nhìn gì |
| --: | --- | --- | --: | --: | --- | --- | --- | --- |
| 1 | seq01 (Long) | sequence_01 | 5 | 4 | cam03 | calib_step | mốc trước bước nhảy: xe đỗ, frame 5 trung vị cam03 ~2 px | Hộp xe đỗ ôm khít thân xe |
| 2 | seq01 (Long) | sequence_01 | 10 | 4 | cam03 | calib_step 8–19 | xe đỗ sau frame 8: số đo 1,1 → 18,9 px | Hộp xe đỗ dời khỏi thân xe, ước lượng px và hướng dời |
| 3 | seq01 (Long) | sequence_01 | 10 | 7 | cam03 | calib_step 8–19 | xe chạy 13,1 m/s cùng frame: 2,8 → 21,7 px | Xe chạy dời **cùng hướng, cỡ tương đương** xe đỗ → calibration |
| 4 | seq01 (Long) | sequence_01 | 12 | 3 | cam01 | size_drift 10–19 | dài 4,35 m → 5,44 m (+25 %) từ frame 10 | Hộp dài vượt đuôi/đầu xe so với frame 9 |
| 5 | seq02 (Phúc) | sequence_02 | 10 | 7 | cam01 | — (seq sạch) | seq02 0 cờ; kiểm ngẫu nhiên xe chạy nhanh nhất 13,1 m/s | Hộp khớp → ủng hộ Release seq02 |
| 6 | seq03 (Hiếu) | sequence_03 | 3 | 3 | cam05 | moving_only 0–9 | xe đỗ cam05 frame 0–9 lệch 1,7 px | Xe đỗ khớp |
| 7 | seq03 (Hiếu) | sequence_03 | 3 | 7 | cam05 | moving_only 0–9 | xe chạy 11,5 m/s lệch 10,9 px; chênh chạy − đỗ 9,7 px | Hộp tụt sau/trước thân xe theo chiều chạy → đồng bộ |
| 8 | seq03 (Hiếu) | sequence_03 | 12 | 7 | cam05 | moving_only / CUSUM | luật báo 0–9 nhưng CUSUM đồng bộ báo tới frame 14; frame 12 track 7 còn ~5 px | Còn lệch theo chiều chạy không → chốt frame cuối lỗi đồng bộ (9 hay 14) |
| 9 | seq03 (Hiếu) | sequence_03 | 7 | 2 | cam03 | yaw_flip 6–9 | yaw −3,14 → 0,00 rad ở frame 6, trở lại ở frame 10 | Mũi tên hướng cuboid quay ngược 180° |
| 10 | seq03 (Hiếu) | sequence_03 | 12 | 4 | cam03 | implied_speed 11–12 | tâm nhảy (23,0; 5,4) → (31,5; 5,3) = 84 m/s, xe đỗ | Hai xe đỗ đổi ID với track 6 |
| 11 | seq03 (Hiếu) | sequence_03 | 12 | 6 | cam03 | implied_speed 11–12 | tâm nhảy (31,5; 5,3) → (23,1; 5,3) = 84 m/s, xe đỗ | Xác nhận đổi ID chéo với track 4, kéo dài tới frame 19 |
| 12 | seq03 (Hiếu) | sequence_03 | 12 | 3 | cam01 | — (đối chứng) | xe đỗ cạnh cặp 4/6 không có cờ | Hộp khớp (tùy chọn, bỏ nếu cần tiết kiệm) |
| 13 | seq04 (Phú) | sequence_04 | 10 | 5 | cam01 | size_plausible 0–19 | l = 9,50 m (xe con 3–6 m) cả 20 frame | Hộp dài gần gấp đôi thân xe |
| 14 | seq04 (Phú) | sequence_04 | 6 | 90 | cam05 | no_support 4–11 | 0 điểm LiDAR trong box suốt frame 4–11 (track thật ≥ 336 điểm) | Không có xe trong ảnh tại hộp → box ma |

Ghi chú số đo cho `check_report.md`: ở 03/cam05, track 8 và 10 lệch 20–80 px vì nằm gần mép ảnh / ra khỏi khung, không dùng làm bằng chứng đồng bộ.
