# Bảng đúng/sai của bộ kiểm tra · Day 27 · nhóm CR7

Ngưỡng: `ket-qua/thresholds.yaml`. Đã mở 14/30 lượt theo `ket-qua/ke-hoach-mo-anh.md` (seq01: 4, seq02: 1, seq03: 7, seq04: 2), chi tiết trong `audit_log.csv`. Precision tổng 8/8.

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03 frame 8–19, 1,10°; CVAT frame 5 track 4 khớp (< 1 px), frame 10 xe đỗ track 4 và xe chạy track 7 cùng dời trái ~20 px |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 frame 0–9, chạy − đỗ 9,7 px; CVAT frame 3: xe chạy track 7 vượt trước thân xe 13,5 px, xe đỗ track 3 lệch 2,7 px |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | track 5, l = 9,50 m; CVAT cam01 frame 10: hộp dài vượt hẳn thân xe |
| size_drift | 01 | 1 | 1 | 1 | 0 | 1/1 | track 3, +25 % từ frame 10; CVAT cam01 frame 12: hộp 202 px so với thân xe 179 px |
| size_drift (yaw_flip) | 03 | 1 | 1 | 1 | 0 | 1/1 | track 2 frame 6–9; CVAT cam03 frame 7: mũi tên hướng ngược 180° so với frame 5 và 10, xe đỗ |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | track 4 và 6, 84 m/s ở frame 11→12; CVAT cam03 frame 12: hai xe đỗ đổi ID chéo, kéo tới frame 19 |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | track 90 frame 4–11; CVAT cam05 frame 6: hộp trên mặt đường trống, không có điểm LiDAR |
| point_drop (nhánh B) | 01–04 | 0 | – | – | – | – | luật mới; thử cấy lỗi trên bản sao seq02 ngoài repo: box dời 3,5 m → cờ frame 12–14 (31 %) |
| floating (nhánh B) | 01–04 | 0 | – | – | – | – | luật mới; thử cấy lỗi: đáy box +0,5 m → cờ frame 5–8 (+0,51 m) |
| (tất cả) | 02 | 0 | 0 | – | – | – | sequence sạch; kiểm ngẫu nhiên CVAT cam01 frame 10 track 7 (13,1 m/s): khớp, trung vị 2,3 px |

Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó:

seq02 không có cờ nào ở cả ngưỡng mặc định lẫn ngưỡng nhóm. Kiểm ngưỡng có quá lỏng không: trung vị độ lệch theo frame của 3 camera seq02 tối đa 4,4 px (< 8,7 px của 0,5°); chênh chạy − đỗ tối đa 4,5 px (< `moving_px` 5,0); size_cv tối đa 0; yaw jump 0°; tốc độ tức thời max 13,6 m/s; mọi box ≥ 336 điểm. Thử siết `moving_px` xuống 3,0 vẫn 0 cờ ở seq02 và không thêm cờ sai ở seq01/04, nên seq02 sạch không phải do ngưỡng lỏng. Vì seq02 và các camera sạch, nhóm đổi `moving_px` 6,0 → 5,0 (giữa max sạch 4,5 và frame lỗi yếu nhất ≈ 6 px của 03/cam05) và `moving_speed_ms` 1,0 → 3,0 (xe đỗ nhanh nhất 0,75 m/s, xe chạy chậm nhất 6,77 m/s).

Phân biệt đồng bộ và calibration (số trung vị px từ `ket-qua/park_vs_move.md`, chi tiết theo track tính bằng cùng hàm độ lệch của `fusion_checks_l2.py`):

- **01/cam03, calibration từ frame 8:** xe đỗ track 2, 4, 6 lệch 1,1–1,6 px ở frame 0–7 rồi 16,2–18,9 px ở frame 8–19; xe chạy track 7 (13,1 m/s) 2,8 → 21,7 px, track 9 (6,8 m/s) 3,2 → 20,6 px. Toàn camera: xe đỗ 15,8 px, xe chạy 13,3 px (chênh −2,6 px), dốc −0,13 px per m/s, chặn 13,2 px. Đỗ và chạy lệch như nhau, có bước nhảy rồi giữ → calibration (≈ 1,1°).
- **03/cam05, đồng bộ frame 0–9:** xe đỗ track 1, 3, 4, 5, 6 lệch 1,5–4,0 px; xe chạy track 7 (11,5 m/s) 10,9 px, track 9 (11,0 m/s) 7,5 px. Toàn camera: xe đỗ 2,1 px, xe chạy 9,6 px (chênh 7,5 px), dốc 1,98 px per m/s, chặn 1,3 px. Xe đỗ khớp, xe chạy lệch tăng theo tốc độ → đồng bộ. Từ frame 10 track 7 còn 5,0 px, track 9 còn 4,1 px.

## Nhánh C · CUSUM, hồi quy, recall

Bảng đầy đủ: phần "Nhánh C" trong `ket-qua/park_vs_move.md`.

- **CUSUM frame bắt đầu.** Calib (μ0 = 2,4 px, k = 4,36 px, h = 17,5 px): 01/cam03 bắt đầu frame 8, báo động ở frame 9, kéo tới 19; 11 camera còn lại không báo. Đồng bộ (μ0 = 0, k = 2,5 px, h = 10 px): 03/cam05 bắt đầu frame 0, CUSUM ngược cho frame kết thúc 14, rộng hơn cờ `moving_only` (0–9) vì chênh chạy − đỗ ở frame 10–14 còn 2–6 px, dưới `moving_px` nhưng trên mức sạch. Lượt mở ảnh #8 (CVAT cam05 frame 12, track 7): xe chạy còn lệch 4,4 px cùng chiều chạy (IoU 0,81), dưới `moving_px` 5,0 → nhóm giữ đoạn lỗi đồng bộ là frame 0–9; frame 10–14 ghi là dư nhẹ, CUSUM coi là cận trên.
- **Hồi quy px ~ tốc độ (Theil–Sen trên trung vị từng track trong cửa sổ lỗi).** 01/cam03: dốc −0,06 px per m/s, chặn 18,3 px → calibration. 03/cam05: dốc 3,06 px per m/s, chặn 0,4 px → đồng bộ. 10 camera sạch: |dốc| ≤ 0,11, chặn 1,6–3,4 px. OLS trên mọi dòng cho cùng kết luận (01/cam03 chặn 13,2; 03/cam05 dốc 1,98).
- **Recall** = 7/7 lỗi (mẫu số = 7 lỗi nhóm xác nhận bằng mắt: calib 01/cam03, size drift 01/track 3, đồng bộ 03/cam05, yaw lật 03/track 2, đổi ID 03/track 4↔6 tính là 1 lỗi, box quá dài 04/track 5, box ma 04/track 90). 14 lượt mở ảnh, 3 lượt đối chứng (01/cam03 frame 5, 02/track 7, 03/track 3) không thấy lỗi ngoài cờ; đoạn 03/cam05 frame 10–14 còn 4,4 px, dưới ngưỡng, không tính là lỗi. Đây là ước lượng: mẫu số chỉ gồm lỗi nhóm đã nhìn, không có nhãn chuẩn nên không đo được lỗi ở chỗ chưa mở. Precision tổng 8/8 cờ.
