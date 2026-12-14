# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: CR7 · Lớp L2 · Repo `K5-L2-DAY27-CR7-FusionAudit`
- Nhánh thực hiện: C (thêm 2 luật `point_drop`, `floating` trong `scripts/fusion_checks_l2.py`; CUSUM và hồi quy Theil–Sen trong `scripts/park_vs_move.py`)
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Bảng xe đỗ / xe chạy theo camera (trung vị px, độ dốc theo tốc độ, frame bắt đầu lệch): xem `ket-qua/park_vs_move.md`, tạo bằng `scripts/park_vs_move.py`
- Quỹ lượt mở ảnh đã dùng: `... / 30` lượt (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

...

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

...

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
