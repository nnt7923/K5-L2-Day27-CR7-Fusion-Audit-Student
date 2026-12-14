# Báo cáo cá nhân — Trần Nguyễn Hữu Phúc (2A202603303)

## 1. Thông tin thành viên

- Họ tên: Trần Nguyễn Hữu Phúc
- MSSV: 2A202603303
- Email: hhuuphucc@gmail.com
- Bí danh & vai trò trong nhóm: P2 · Người chạy lệnh (máy CVAT `seq02`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất `size_cv: 0.05` và `moving_speed_ms: 3.0` dựa trên phân bố `track_health_01.csv` đến `track_health_04.csv` (39/40 track thật có `size_cv ≤ 0.021`, riêng `sequence_01` track 3 vọt lên `0.1111`; xe đỗ chạy `0.36–0.75 m/s`, xe chạy `6.77–13.36 m/s` nên `3.0 m/s` tách rõ hai cụm).
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_02` / frame `10` / `track 7` / `cam01` (lượt #5 kiểm chứng sequence 0 cờ trên xe chạy nhanh nhất `13.06 m/s`, kích thước `L=4.48 m, W=1.93 m, H=1.57 m`): khớp, không có lỗi — điểm LiDAR nằm gọn trong cuboid 3D ở cả 3 góc nhìn Top/Side/Front và hình chiếu lên `cam01` ôm sát thân xe (khớp số đo trung vị `2.3 px` trong `park_vs_move.md`), ủng hộ quyết định `Release` cho `sequence_02`.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu nhìn `track_health_02.csv` thấy `track 8` có `median_residual_px = 4.6 px` cao hơn các track còn lại (`1.4–3.4 px`) nên nghi `sequence_02` có thể lệch nhẹ; khi đối chiếu `park_vs_move.md` (cả 3 camera có độ lệch xe đỗ `1.6–2.1 px`, xe chạy `2.3–3.1 px`, chênh tối đa `1.5 px < 5.0 px`, dốc Theil–Sen `0.03–0.09 px/(m/s)`) và mở kiểm `track 7` frame 10 `cam01` trên CVAT thấy khớp sát thân xe, đã đổi sang kết luận `sequence_02` là sequence sạch.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh đồng thời xe đỗ và xe chạy trên cùng camera ở cùng đoạn frame kết hợp hồi quy độ lệch theo vận tốc — nếu cả xe đỗ lẫn xe chạy đều lệch cùng mức từ một frame trở đi (ví dụ `sequence_01/cam03` từ frame 8: xe đỗ `15.8 px`, xe chạy `13.3 px`, chặn Theil–Sen `18.3 px`, dốc `-0.06 ≈ 0`) thì là lỗi calibration (`SNS`); nếu xe đỗ vẫn khớp còn xe chạy lệch tăng dần theo tốc độ dọc hướng chạy (ví dụ `sequence_03/cam05`: xe đỗ `2.1 px`, xe chạy `9.6 px`, chặn `0.4 px ≈ 0`, dốc `3.06 px/(m/s)`) thì là lỗi đồng bộ thời gian (`SNS`/`PRC`).

## 3. Bằng chứng

- Các tệp và hạng mục đã phụ trách trong `ket-qua/`:
  - Tạo task CVAT 3D `D27-CR7-seq02` và kiểm lượt #5 (`sequence_02`, frame 10, `track 7`, `cam01`, ghi trong `ket-qua/audit_log.csv` dòng 2).
  - Xuất và push `ket-qua/track_health_01.csv` đến `ket-qua/track_health_04.csv` (commit `fd1f834`) làm căn cứ chốt `ket-qua/thresholds.yaml`.
  - Cập nhật cột `checked`/`correct` (`yes`/`yes`) cho đủ 8/8 cờ trên `ket-qua/flags_01.csv`, `ket-qua/flags_03.csv`, `ket-qua/flags_04.csv` (`ket-qua/flags_02.csv` có 0 cờ) qua các commit `7c24c6a`, `65633c5`.
  - Chạy `ket-qua/flags_holdout.csv` đúng 1 lần trên `sequence_05` sau mốc tag `lock-d27` (`8065e42`, commit `86496b3`): phát hiện 3 cờ (`calib_step` trên `cam01` frame 12–19 `0.75 deg`; `implied_speed` trên `track 3` `95 m/s` và `track 8` `91 m/s` ở frame 14–15), qua `python -m labkit --checkpoint holdout`.
  - Phụ trách nội dung Slide 4 (`ket-qua/present.pdf`) trình bày kết quả `sequence_05`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là lệch đồng bộ thời gian (time-sync) giữa camera và LiDAR/nhãn. Xe đỗ đứng yên nên hình chiếu vẫn khớp thân xe, còn xe đang chạy đã đi thêm quãng đường `v × Δt` giữa hai thời điểm lấy mẫu nên cuboid trượt trước hoặc sau thân xe theo chiều chạy. Mã nguyên nhân gốc: `SNS` (cảm biến/đồng bộ phần cứng) hoặc `PRC` (quy trình ghép timestamp dữ liệu).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: `sequence_05` là tập kiểm tra độc lập (hold-out) để đo khách quan khả năng tổng quát hóa của bộ luật trên dữ liệu mới chưa từng xem. Nếu xem kết quả trên `sequence_05` rồi mới chỉnh ngưỡng (rò rỉ dữ liệu / overfit vào tập kiểm tra), kết quả bắt lỗi và cờ sai sẽ bị lạc quan giả tạo, không phản ánh hiệu quả thật khi áp dụng lên các lô dữ liệu tiếp theo.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể: (1) Đổi ID (ID swap) giữa hai xe khác nhau hoặc nối nhầm track qua khoảng mất dữ liệu khiến tâm track nhảy sang một xe khác (`LBL` hoặc `PRC`); (2) Lỗi đặt sai vị trí cuboid / box nhảy vọt ở một frame đơn lẻ do gán nhãn sai hoặc pre-label lỗi (`LBL` hoặc `MDL`). Một lượt mở ảnh để phân biệt: mở đúng frame xảy ra bước nhảy trên camera nhìn rõ vùng đó (kèm xem khung 3D lân cận) — nếu tại vị trí mới có một xe thật khác và hai xe tráo `track_id` kéo dài sang các frame sau thì là ID swap; còn nếu cuboid nhảy ra chỗ trống hoặc sai thân xe ở riêng frame đó thì là lỗi đặt sai cuboid.
