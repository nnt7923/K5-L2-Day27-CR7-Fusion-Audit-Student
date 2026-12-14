# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): CR7
- Lớp / Level: L2
- Nhánh thực hiện: A / B / C (chốt đầu buổi)
- Repo nhóm: `K5-L2-DAY27-CR7-FusionAudit`

## Thành viên

Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Vũ Văn Long | 2A202603312 | ... | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố); máy CVAT seq01 |
|   2 | Trần Nguyễn Hữu Phúc | 2A202603303 | ... | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp, chạy hold-out seq05); máy CVAT seq02 |
|   3 | Đỗ Trung Hiếu | 2A202603340 | ... | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt, người duy nhất ghi nhật ký); máy CVAT seq03 |
|   4 | Nguyễn Đình Phú | 2A202603333 | ... | P4 | Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số); máy CVAT seq04 |
|   5 | Ngô Ngọc Trường | 2A202603329 | ... | P5 | Điều phối / trưởng nhóm (giữ giờ, git + tag `lock-d27`, `check_report.md`, 5 slide, `group_report.md`); máy CVAT seq05 |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

Mỗi thành viên chạy CVAT offline trên máy mình (`http://localhost:8080`, bản ≥ 2.84) và chỉ tạo task cho sequence được giao. Khi cần xem cờ của sequence nào, người xem sang máy của chủ sequence đó (hoặc chủ máy chia sẻ màn hình), rồi báo P3 ghi một dòng vào `audit_log.csv` với `reviewer` là bí danh người xem.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: ...
- Xe chạy track: ...
- Nhân chứng đang bất đồng (nếu có): ...

## Cá nhân

Mỗi thành viên có một báo cáo riêng trong `report/team/`:

- `report/team/2A202603312_VuVanLong.md`
- `report/team/2A202603303_TranNguyenHuuPhuc.md`
- `report/team/2A202603340_DoTrungHieu.md`
- `report/team/2A202603333_NguyenDinhPhu.md`
- `report/team/2A202603329_NgoNgocTruong.md`
