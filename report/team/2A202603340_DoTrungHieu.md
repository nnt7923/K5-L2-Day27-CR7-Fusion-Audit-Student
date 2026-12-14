# Báo cáo cá nhân — Đỗ Trung Hiếu (2A202603340)

## 1. Thông tin thành viên

- Họ tên: Đỗ Trung Hiếu
- MSSV: 2A202603340
- Email: kudokdh2308@gmail.com
- Bí danh & vai trò trong nhóm: P3 · Trưởng nhật ký (người duy nhất ghi `ket-qua/audit_log.csv`, giữ quỹ 30 lượt mở ảnh); máy CVAT seq03 (task 34)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: không phụ trách ngưỡng (Long, P1, chốt `thresholds.yaml`). Phần tôi giữ là "ngưỡng" của quỹ mắt người: tổng ≤ 30, ≤ 10 lượt/sequence, ≤ 3 lượt/track. Kế hoạch seq01–04 dùng 14 lượt (seq01: 4, seq02: 1, seq03: 7, seq04: 2), giữ 16 lượt cho seq05. Mỗi luật có cờ đều được xem hết, vì luật nào cũng có dưới 3 cờ (8 cờ trên 7 luật ở seq01–04).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq03 / frame 3 / track 7 / cam05, cờ `moving_only` (frame 0–9). Số đo: xe chạy 11,5 m/s lệch 10,9 px, xe đỗ cùng camera chỉ lệch 1,7 px, chênh chạy − đỗ 9,7 px. Hình chiếu cuboid so với khung 2D lệch 13,5 px theo chiều ngang, xe đỗ track 3 cùng frame lệch 2,7 px. Kết luận: cờ **đúng**, lỗi đồng bộ (`SNS`/`PRC`). Lưu ý: 7 lượt seq03 lần đầu được xem bằng hình chiếu dựng lại, do AI (Claude) xem thay. Việc này trái `RULES.md` mục 10 ("không đưa ảnh vào"). Tôi chưa tự xem 7 frame này trên CVAT. Việc còn lại: mở lại trên CVAT task 34, sửa cột `finding` theo điều tự thấy, rồi cập nhật đoạn này.
- Một lần đổi ý khi thấy số liệu mới: ban đầu định ghi 3 lượt seq05 của Phú (P4) thành 3 dòng mới. Đối chiếu nhật ký thì thấy: lượt frame 10 cam01 trùng ảnh với dòng #15 đã ghi (cùng seq, frame, camera thì không tính thêm lượt). Track 4 ở seq05 cũng đã dùng đủ 3/3 lượt. Lượt frame 14→15 chưa rõ camera. Vì vậy tôi chỉ ghi lượt frame 12 / track 7 / cam01 là lượt mới (quỹ 20 → 21/30), hai lượt còn lại chờ Phú bổ sung track và camera.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so xe đỗ với xe chạy trên cùng camera, cùng frame.
  - **Calibration:** xe đỗ lệch như xe chạy, cùng hướng, bắt đầu từ một frame. 01/cam03 từ frame 8: xe đỗ track 4 lệch 1,1 → 18,9 px, xe chạy track 7 lệch 2,8 → 21,7 px. Theil–Sen có dốc −0,06 px per m/s, chặn 18,3 px.
  - **Đồng bộ:** xe đỗ khớp, xe chạy lệch tăng theo tốc độ. 03/cam05 frame 0–9: xe đỗ 2,1 px, xe chạy 9,6 px. Dốc 3,06 px per m/s, chặn 0,4 px.

## 3. Bằng chứng

- `ket-qua/audit_log.csv`: tôi là người ghi duy nhất, hiện có 21 lượt.

  | Sequence | Số lượt | Người xem |
  | --- | ---: | --- |
  | seq01 | 4 | P1 |
  | seq02 | 1 | P2 |
  | seq03 | 7 | P3 |
  | seq04 | 2 | P4 |
  | seq05 | 7 | 6 lượt P5, 1 lượt P4 |

  Không track nào quá 3 lượt, mọi dòng có đủ `reason` và `finding`.
- Commit ghi nhật ký:
  - `f848ddb`: 3 lượt seq02, seq04.
  - `477d831`: 7 lượt seq03.
  - `dfec383`: 4 lượt seq01.
  - `d67ec30`: 1 lượt seq05.
- Task CVAT `D27-CR7-seq03` (task 34, 10 track) trên máy seq03. Tôi nâng CVAT của máy từ 2.83.0 lên 2.85.0 để chiếu cuboid lên ảnh.
- Slide 2 trong `present.pdf` (một cờ đúng, một cờ sai):
  - Cờ đúng: 03/cam05 track 7, lệch 13,5 px (đồng bộ).
  - Đổi ID: 03/track 4 và 6, `implied_speed` 84 m/s nhưng thực chất là đổi ID chéo.
  - Trường hợp "số báo nhưng mắt chưa xác nhận": CUSUM báo đồng bộ tới frame 14, nhưng frame 12 chỉ còn lệch 4,4 px, dưới `moving_px` 5,0, nên giữ đoạn lỗi 0–9.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa camera và LiDAR. Xe đỗ đứng yên nên khớp, xe chạy đã đi một đoạn giữa hai thời điểm chụp nên lệch, và lệch tăng theo tốc độ. Nếu calibration sai thì xe đỗ cũng phải lệch. Mã `SNS`, hoặc `PRC` nếu do khâu xử lý dấu thời gian. Ví dụ trong lab: 03/cam05, xe đỗ 2,1 px, xe chạy 9,6 px, dốc 3,06 px per m/s.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Seq05 là tập kiểm tra độc lập. Nếu thấy kết quả seq05 rồi mới chỉnh ngưỡng thì ngưỡng đã khớp theo chính dữ liệu đó, và số cờ đúng/sai trên seq05 sẽ đẹp giả tạo, không cho biết bộ kiểm tra chạy thế nào trên lô mới. Tag `lock-d27` là bằng chứng ngưỡng có trước, sau đó chỉ chạy seq05 một lần.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời:
     - (a) Đổi ID: hai track tráo nhãn nên tâm "nhảy" giữa hai xe. Ví dụ 03/track 4 và 6 đều nhảy 84 m/s ở frame 11→12, đúng sang chỗ của nhau.
     - (b) Lỗi box của một track: tâm box bị đặt sai chỗ ở một frame (gán nhãn nhầm) dù vẫn là cùng một xe.
     - Một lượt để phân biệt: mở frame sau bước nhảy (03 / frame 12 / track 4 / cam03), so với vị trí xe ở frame trước. Nếu hộp ID 4 nay ôm khít một xe khác và track kia nằm ở chỗ cũ thì là đổi ID. Nếu hộp lệch khỏi mọi xe thì là lỗi box.
