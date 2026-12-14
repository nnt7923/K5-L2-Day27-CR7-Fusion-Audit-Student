# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: CR7 · Lớp L2 · Repo `K5-L2-DAY27-CR7-FusionAudit`
- Nhánh thực hiện: C (thêm 2 luật `point_drop`, `floating` trong `scripts/fusion_checks_l2.py`; CUSUM và hồi quy Theil–Sen trong `scripts/park_vs_move.py`)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Bảng xe đỗ / xe chạy theo camera (trung vị px, độ dốc theo tốc độ, frame bắt đầu lệch): xem `ket-qua/park_vs_move.md`, tạo bằng `scripts/park_vs_move.py`
- Quỹ lượt mở ảnh đã dùng: `20 / 30` lượt (seq01: 4, seq02: 1, seq03: 7, seq04: 2, seq05: 6) (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27` (chạy một lần, ngưỡng đã khóa, 3 cờ):

- **cam01 lệch calibration từ frame 12** (`calib_step` 12–19, 0,75°): xe đỗ track 4 lệch 1,5 → 14,0 px, xe chạy track 9 (11,3 m/s) 1,5 → 11,6 px; CUSUM bắt đầu frame 12; Theil–Sen chặn 13,0 px, dốc −0,12 px per m/s → calibration (`SNS`). cam03, cam05 ≤ 4 px.
- **Đổi ID chéo track 3 (xe đỗ) ↔ track 8 (xe chạy) từ frame 15** (`implied_speed` 14→15, 95 và 91 m/s) → `LBL`.
- Không thấy dấu hiệu khác dưới ngưỡng: size_cv ≤ 0,009, yaw jump 0°, mọi box ≥ 332 điểm LiDAR, chênh chạy − đỗ cam03 0,3 px, cam05 −0,1 px. Số liệu: `ket-qua/track_health_05.csv`, `ket-qua/park_vs_move_05.md`.
- Xác nhận bằng mắt (6 lượt, #15–20 trong `audit_log.csv`): cam01 frame 10 xe đỗ track 4 khớp; frame 14 xe đỗ track 4 dời trái ~15 px, xe chạy track 7 dời trái ~12 px cùng hướng → calibration; cam03 frame 14 track 4 khớp → lỗi chỉ ở cam01. Frame 15: hộp ID 3 nằm trên xe ở làn đường (xe chạy), hộp ID 8 nằm trong hàng xe đỗ → đổi ID chéo. Precision hold-out 3/3 cờ; recall 2/2 lỗi nhóm xác nhận (ước lượng, không có nhãn chuẩn).

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

| Sequence | Đơn vị | Quyết định | Con số chính | Điều kiện mở lại |
| --- | --- | --- | --- | --- |
| 01 | cam03 từ frame 8 | Rework `SNS` | xe đỗ 1,1 → 18,9 px, xe chạy 2,8 → 21,7 px, ≈ 1,1° | Hiệu chỉnh extrinsic cam03, `calib_step` = 0 cờ |
| 01 | track 3 từ frame 10 | Rework `LBL` | dài 4,35 → 5,44 m (+25 %) | Trả kích thước, `size_drift` = 0 cờ |
| 02 | cả sequence | Release | 0 cờ / 8 luật, mọi camera ≤ 3,1 px | — |
| 03 | cam05 frame 0–9 | Rework `SNS` | xe đỗ 2,1 px, xe chạy 9,6 px, dốc 1,98 px per m/s | Đồng bộ lại dấu thời gian cam05, `moving_only` = 0 cờ; kiểm thêm frame 10–14 |
| 03 | track 2 frame 6–9 | Rework `LBL` | yaw lật 180° | Trả yaw, `yaw_flip` = 0 cờ |
| 03 | track 4 ↔ 6 từ frame 12 | Rework `LBL` | nhảy 84 m/s, đổi ID chéo | Hoán ID, `implied_speed` = 0 cờ |
| 04 | track 5 cả sequence | Rework `LBL` | l = 9,50 m (xe con 3–6 m) | Gán lại kích thước, `size_plausible` = 0 cờ |
| 04 | track 90 frame 4–11 | Rework `MDL` | 0 điểm LiDAR (track thật ≥ 336) | Xóa box ma, `no_support` = 0 cờ |
| 05 | cam01 từ frame 12 | Rework `SNS` | xe đỗ 2,2 → 15,1 px, xe chạy → 11,5 px, ≈ 0,75° | Hiệu chỉnh extrinsic cam01, `calib_step` = 0 cờ |
| 05 | track 3 ↔ 8 từ frame 15 | Rework `LBL` | nhảy 95 / 91 m/s, đổi ID xe đỗ ↔ xe chạy | Hoán ID, `implied_speed` = 0 cờ |

Các camera và đoạn không nêu ở trên: Release (độ lệch ≤ 4,4 px, chênh chạy − đỗ ≤ 4,5 px).

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
- **Dùng AI (khai báo):** nhóm dùng Claude (Anthropic) để (1) viết `scripts/park_vs_move.py` (bảng xe đỗ / xe chạy, CUSUM, Theil–Sen) và 2 luật `point_drop`, `floating`; nhóm kiểm lại bằng dữ liệu giả có cấy lỗi đặt ngoài repo (calib cấy ở cam03 frame 8, đồng bộ 0,2 s, box dời 3,5 m, đáy box +0,5 m) và đối chiếu số với `fusion_checks_l2.py`; (2) đề xuất ngưỡng từ phân bố `track_health_0N.csv`, Trưởng guideline duyệt; (3) **6 lượt mở ảnh seq05 (#15–20)**: AI xem hình chiếu cuboid dựng lại theo `calib_log.json` trên ảnh camera của gói mô phỏng (không phải dữ liệu VinFast), mỗi dòng `audit_log.csv` có ghi chú. Nhóm biết việc này trái `RULES.md` ("không đưa ảnh vào AI") và chấp nhận bị trừ điểm; 14 lượt seq01–04 do thành viên tự xem trên CVAT.
