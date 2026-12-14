# Quyết định bàn giao · Day 27 · nhóm CR7 (P4 · Trưởng QC)

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| sequence_02 | cam01, cam03, cam05 · toàn bộ | Release | `flags_02.csv` 0 cờ trên 8 luật; xe đỗ / xe chạy cam01 1,7 / 2,3 px, cam03 1,6 / 3,1 px, cam05 2,1 / 2,5 px, mọi số < 8,7 px (0,5°); chênh chạy − đỗ 0,6 / 1,5 / 0,4 px < `moving_px` 5,0; CVAT lượt #5 (frame 10, track 7, 13,06 m/s, cam01): cuboid ôm khít thân xe | Không |
| sequence_03 | cam05 · frame 0–9 | Rework (`SNS`) | Xe đỗ 2,1 px, xe chạy 9,6 px (chạy − đỗ 7,5 px, dốc 1,98 px per m/s, chặn 1,3 px); track 7 (11,5 m/s) lệch 10,9 px, cuboid vượt lên trước thân xe 13,5 px (IoU 0,70), xe đỗ cùng frame khớp (IoU 0,94); xe đỗ khớp, xe chạy lệch tăng theo tốc độ → đồng bộ, không phải calibration | Kiểm lại dấu thời gian cam05 so với LiDAR, đồng bộ lại; `moving_only` chạy lại 0 cờ; mở lại frame 10–14 (còn 4,4 px, CUSUM báo tới 14) trước khi cho Release đoạn đó |
| sequence_03 | track 2 · frame 6–9 | Rework (`LBL`) | Yaw −3,14 → 0,00 rad ở frame 6, trở lại ở frame 10 (nhảy 180°); xe đỗ, tâm dời ≤ 0,1 m nên không thể quay đầu; hình chiếu khớp thân xe 4,8 px | Trả yaw frame 6–9 về hướng frame 5 và 10; `yaw_flip` chạy lại 0 cờ |
| sequence_03 | track 4 và 6 · frame 11–19 | Rework (`LBL`) | Tâm nhảy 84 m/s ở frame 11→12 (x 23,0 ↔ 31,5 m) trong khi cả hai xe đỗ; sau frame 12 mỗi cuboid khớp xe của track kia (lệch 1,4 và 1,6 px) → đổi ID chéo | Hoán lại ID hai track từ frame 12 đến 19; `implied_speed` chạy lại 0 cờ |
| sequence_03 | cam01 · cam03 · calibration | Release | Xe đỗ / xe chạy cam01 2,2 / 1,7 px, cam03 2,1 / 2,2 px, đều < 8,7 px; xe đỗ cạnh cặp 4/6 trên cam01 lệch 7,6 px ngang, dưới 8,7 px (IoU 0,90) | Không (lỗi nhãn ở trên sửa trong dữ liệu nhãn, áp cho mọi camera) |
| sequence_04 | track 5 (hiện ở cam01, cam03, cam05) · frame 0–19 | Rework (`LBL`) | l = 9,50 m, 9 track thật còn lại l 4,25–4,79 m; chiếu cuboid frame 10 cam01 rộng 155 × cao 67 px so với 2D detection 175 × 103 px, trong khi 9 track còn lại lệch ≤ 4 px (cam03: 289 × 98 so với 328 × 154) | Gán lại cuboid track 5 về cỡ xe con; xem lại trên CVAT cam01 frame 10; `size_plausible` chạy lại 0 cờ |
| sequence_04 | cam05 · track 90 · frame 4–11 | Rework (`MDL`) | 0 điểm LiDAR trong box suốt 8 frame (track thật ≥ 336 điểm); tâm cố định (22,0; −9,0; −1,05) mọi frame; cam05 frame 6 vùng hộp là mặt đường, không có xe | Xóa box ma hoặc xác nhận lại trên CVAT cam05 frame 6; `no_support` chạy lại 0 cờ |
| sequence_04 | cam01, cam03, cam05 · calibration / đồng bộ | Release | Không có cờ `calib_step` hay `moving_only`; xe đỗ trung vị 2,6 / 1,8 / 3,1 px, xe chạy 2,1 / 2,9 / 2,3 px (cam01 / cam03 / cam05), mọi số < 8,7 px (0,5°); chênh chạy − đỗ −0,8 … +1,1 px < `moving_px` 5,0 | Không |

Mã nguyên nhân: `LBL` (người gán nhãn), `MDL` (mô hình tiền gán nhãn, box ma), `SNS`, `PRC`.

## Ghi chú về cách kiểm

- Máy CVAT của P4 đã nâng từ v2.81.0 lên v2.85.0; task `D27-CR7-seq04` (task 42, 11 track; track 90 hiện là mục 11 trong danh sách) đã tạo.
- **Đã mở trên CVAT (P4, máy seq04), 2 lượt:** (1) frame 10, track 5, cam01: cuboid 9,5 m kéo dài vượt hẳn thân xe, chiếm khoảng gấp đôi bề ngang xe; (2) frame 6, track 90, cam05: hộp nằm trên mặt đường trống cạnh xe, không có xe; các góc nhìn Top/Side/Front không có điểm LiDAR trong hộp. Cả hai cờ là đúng.
- Số px ở cột bằng chứng đo trước đó bằng `day27_geometry.py` so với `detections_2d.json`; CVAT xác nhận cùng kết luận.
- 2 lượt này cần P3 (Hiếu) ghi vào `audit_log.csv` (P4 không ghi file đó): `sequence_04, 10, 5, cam01, P4, size_plausible 0–19, hộp 9,5 m dài vượt thân xe` và `sequence_04, 6, 90, cam05, P4, no_support 4–11, hộp trên mặt đường trống`.
- Seq05 chưa thuộc phạm vi file này: chưa có `flags_holdout.csv`, nên quyết định seq05 để P2/P5 điền (mặc định Hold, `sync_signature=chua_kiem`).
