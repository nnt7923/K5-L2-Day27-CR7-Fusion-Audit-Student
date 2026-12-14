# Quyết định bàn giao · Day 27 · sequence 04 (P4 · Trưởng QC)

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| sequence_02 | cam01, cam03, cam05 · toàn bộ | Release | `flags_02.csv` 0 cờ trên 8 luật; xe đỗ / xe chạy cam01 1,7 / 2,3 px, cam03 1,6 / 3,1 px, cam05 2,1 / 2,5 px, mọi số < 8,7 px (0,5°); chênh chạy − đỗ 0,6 / 1,5 / 0,4 px < `moving_px` 5,0; CVAT lượt #5 (frame 10, track 7, 13,06 m/s, cam01): cuboid ôm khít thân xe | Không |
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
