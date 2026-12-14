# Báo cáo cá nhân — Ngô Ngọc Trường (2A202603329)

## 1. Thông tin thành viên

- Họ tên: Ngô Ngọc Trường
- MSSV: 2A202603329
- Email: nntruong79230@gmail.com
- Bí danh & vai trò trong nhóm: P5 · Điều phối / trưởng nhóm

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: `moving_px: 5.0` (mặc định 6,0). Ở 10 camera sạch, chênh xe chạy − xe đỗ theo frame tối đa 4,5 px (p95 2,3 px, n = 200 frame); ở `sequence_03/cam05` chênh 6–14 px trong frame 0–9, frame yếu nhất ≈ 6 px, sát ngưỡng mặc định. 5,0 nằm giữa hai nhóm; thử siết 3,0 không sinh cờ sai ở seq 01, 02, 04.
- Một cờ đã xem (seq / frame / track / camera, đúng hay sai, vì sao): `sequence_05` / frame 14 / track 4 (xe đỗ) và track 7 (xe chạy 7,9 m/s) / `cam01`, cờ `calib_step` 12–19 **đúng**: so với frame 10 (hộp khớp), ở frame 14 cả xe đỗ và xe chạy cùng dời sang trái, khoảng 15 px và 12 px, cùng hướng → calibration, không phải đồng bộ. Lượt này (#16–17) do AI xem thay trên hình chiếu cuboid dựng lại theo `calib_log.json`, đã khai báo trong `audit_log.csv` và `group_report.md`.
- Một lần đổi ý khi thấy số liệu mới: CUSUM đồng bộ trên `sequence_03/cam05` báo lỗi kéo từ frame 0 tới frame 14, rộng hơn cờ `moving_only` (0–9), nên tôi định ghi đoạn lỗi là 0–14. Sau lượt #8 (frame 12, track 7, cam05) xe chạy chỉ còn lệch 4,4 px, dưới `moving_px` 5,0, nhóm giữ đoạn lỗi 0–9 và ghi 10–14 là phần dư cần kiểm thêm trong điều kiện Rework.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: so xe đỗ với xe chạy trên cùng camera, cùng frame. Calibration: cả hai lệch như nhau và có bước nhảy rồi giữ (seq05/cam01 từ frame 12: xe đỗ track 4 2,2 → 15,1 px, xe chạy track 7 → 11,5 px; Theil–Sen chặn 13,0 px, dốc −0,12). Đồng bộ: xe đỗ khớp, xe chạy lệch tăng theo tốc độ (seq03/cam05: xe đỗ 2,1 px, xe chạy 9,6 px, dốc 3,06 px per m/s, chặn 0,4 px).

## 3. Bằng chứng

- Phân vai và điều phối: bảng vai trong `TEAM.md`, `PHAN-CONG.md`, kế hoạch 14 + 6 lượt mở ảnh trong `ket-qua/ke-hoach-mo-anh.md` (dùng 21/30 lượt, không track nào quá 3).
- `ket-qua/check_report.md`: precision 8/8 cờ seq 01–04, recall 7/7 lỗi, phần sequence sạch seq02, bảng phân biệt calibration / đồng bộ có số px, phần nhánh C (CUSUM, Theil–Sen).
- Nhánh C: `scripts/park_vs_move.py` → `ket-qua/park_vs_move.md`, `ket-qua/park_vs_move_05.md`; 2 luật mới `point_drop`, `floating` trong `scripts/fusion_checks_l2.py`.
- Khóa ngưỡng: commit `8065e42` gắn tag `lock-d27` trước khi nhận `sequence_05`.
- Seq05: 6 dòng `audit_log.csv` (#15–20, reviewer P5), `checked/correct` cho 3 cờ `flags_holdout.csv`, `ket-qua/track_health_05.csv`.
- `report/team/group_report.md` (mục 2–5) và `ket-qua/present.pdf`.
- Dùng AI: script nhánh C, đề xuất ngưỡng từ phân bố và 6 lượt xem ảnh seq05 có AI (Claude) hỗ trợ; tôi kiểm lại script bằng dữ liệu giả cấy lỗi và đối chiếu số với `fusion_checks_l2.py`. Chi tiết ở mục 5 `group_report.md`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lệch đồng bộ thời gian giữa ảnh camera và LiDAR/nhãn. Nếu là calibration thì xe đỗ cũng phải lệch như xe chạy; ở đây xe đỗ khớp nên extrinsic vẫn đúng, chỉ vật đang chuyển động bị trễ, và độ lệch tăng theo tốc độ (seq03/cam05 nhóm đo dốc 3,06 px per m/s). Mã gốc `SNS` (đồng hồ cảm biến lệch) hoặc `PRC` (bước ghép timestamp sai).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Seq05 là dữ liệu nhóm chưa thấy, dùng để đo ngưỡng có bắt được lỗi trên lô mới hay không. Nếu xem cờ seq05 rồi mới sửa ngưỡng thì ngưỡng đã được "chỉnh theo đáp án", số lỗi bắt được trên seq05 sẽ đẹp hơn thực tế và không còn nói gì về lô tiếp theo. Tag `lock-d27` chứng minh ngưỡng được chốt trước.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID: hai xe tráo `track_id`, tâm track nhảy sang xe kia (`LBL`); (2) cuboid một frame bị đặt sai chỗ rồi quay lại (`LBL`, hoặc `MDL` nếu do pre-label). Mở frame ngay sau bước nhảy trên camera nhìn rõ cả hai vị trí: nếu hộp ID đó nay ôm khít một xe khác và xe đó vẫn mang ID này ở các frame sau (như seq05 track 3 ↔ 8 từ frame 15) là đổi ID; nếu hộp nằm trên chỗ trống hoặc lệch khỏi xe chỉ ở một frame rồi trở lại là đặt sai cuboid.
