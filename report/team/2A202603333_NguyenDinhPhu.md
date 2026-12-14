# Báo cáo cá nhân — Nguyễn Đình Phú (2A202603333)

## 1. Thông tin thành viên

- Họ tên: Nguyễn Đình Phú
- MSSV: 2A202603333
- Email: nguyendinhphu200@gmail.com
- Bí danh & vai trò trong nhóm: P4 · Trưởng QC

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: `size_cv: 0.05` (39/40 track ≤ 0,021, chỉ 01/track 3 là 0,111) và `no_support_frames: 3` (mọi track thật ≥ 336 điểm, chỉ 04/track 90 có 0 điểm suốt 8 frame). Cả hai nằm giữa hai cụm, không sát trung vị.
- Một cờ đã xem trên CVAT (task 42, máy seq04): seq04 / frame 6 / track 90 / cam05, cờ `no_support`, đúng: hộp nằm trên mặt đường trống, không có xe, các view Top/Side/Front không có điểm LiDAR trong hộp, 0 điểm suốt frame 4–11. Cờ thứ hai: seq04 / frame 10 / track 5 / cam01, `size_plausible`, đúng: cuboid 9,5 m dài vượt thân xe. Hai lượt này đã báo Hiếu để ghi `audit_log.csv`.
- Một lần đổi ý khi thấy số liệu mới: ban đầu thấy cuboid track 5 (l = 9,50 m) nằm gọn trong hình xe ở cam01 nên nghĩ có thể chấp nhận. Sau khi so với `detections_2d.json`: 9 track còn lại lệch ≤ 4 px, riêng track 5 cuboid 155 × 67 px so với detection 175 × 103 px (cam03: 289 × 98 so với 328 × 154). Tôi đổi sang kết luận cuboid sai cỡ, Rework.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so xe đỗ với xe chạy cùng camera. Xe đỗ lệch bằng xe chạy và có bước nhảy từ một frame là calibration (01/cam03: đỗ 15,8 px, chạy 13,3 px). Xe đỗ khớp, xe chạy lệch tăng theo tốc độ là đồng bộ (03/cam05: đỗ 2,1 px, chạy 9,6 px). Seq04 cả ba camera đỗ 1,8–3,1 px, chạy 2,1–2,9 px, nên không có dấu hiệu nào.

## 3. Bằng chứng

- `ket-qua/qc6.csv` (3 dòng sequence_04: cam01, cam03 Rework `LBL` cho track 5; cam05 Rework `MDL` cho track 90 và track 5), `ket-qua/decision.md` (Rework theo track, Release cho calibration/đồng bộ). Slide 5 trong `present.pdf` chưa làm.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR: xe đỗ không dịch chuyển nên khớp, xe chạy di chuyển giữa hai thời điểm đo nên lệch, và lệch tăng theo tốc độ. Mã `SNS` (hoặc `PRC` nếu do quy trình xử lý dấu thời gian). Calibration xoay thì xe đỗ cũng lệch.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Seq05 là tập kiểm tra. Nếu chỉnh ngưỡng sau khi thấy kết quả của nó thì ngưỡng bị khớp theo dữ liệu đó và số cờ đúng/sai không còn phản ánh bộ kiểm tra trên dữ liệu mới. Tag `lock-d27` chứng minh ngưỡng có trước.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (a) Hai track đổi ID cho nhau, tâm nhảy giữa hai xe (như 03/track 4 và 6); (b) box nhảy do lỗi gán nhãn hoặc lệch đồng bộ. Mở ảnh hai frame liền nhau (11 và 12) của cùng track: nếu hộp chuyển từ xe này sang xe kia thì là đổi ID, nếu vẫn ôm cùng một xe thì là lỗi box.
