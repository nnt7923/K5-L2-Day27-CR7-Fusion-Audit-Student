# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): CR7
- Lớp / Level: L2
- Nhánh thực hiện: C
- Repo nhóm: `K5-L2-DAY27-CR7-FusionAudit`

## Thành viên

Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Vũ Văn Long | 2A202603312 | longvu16082k4@gmail.com | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố); máy CVAT seq01 |
|   2 | Trần Nguyễn Hữu Phúc | 2A202603303 | hhuuphucc@gmail.com | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp, chạy hold-out seq05); máy CVAT seq02 |
|   3 | Đỗ Trung Hiếu | 2A202603340 | kudokdh2308@gmail.com | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt, người duy nhất ghi nhật ký); máy CVAT seq03 |
|   4 | Nguyễn Đình Phú | 2A202603333 | nguyendinhphu200@gmail.com | P4 | Trưởng QC (`qc6.csv`, `decision.md`, kiểm mỗi nhận định có một con số); máy CVAT seq04 |
|   5 | Ngô Ngọc Trường | 2A202603329 | nntruong79230@gmail.com | P5 | Điều phối / trưởng nhóm (giữ giờ, git + tag `lock-d27`, `check_report.md`, 5 slide, `group_report.md`); máy CVAT seq05 |

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

Mỗi thành viên chạy CVAT offline trên máy mình (`http://localhost:8080`, bản ≥ 2.84) và chỉ tạo task cho sequence được giao. Khi cần xem cờ của sequence nào, người xem sang máy của chủ sequence đó (hoặc chủ máy chia sẻ màn hình), rồi báo P3 ghi một dòng vào `audit_log.csv` với `reviewer` là bí danh người xem.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 4 (0,36 m/s, l × w × h = 4,35 × 1,80 × 1,46 m). Frame 0: ô Top/Side thấy điểm LiDAR phủ đúng 4 cạnh cuboid, điểm ra ngoài box xa nhất 0,03 m; khung chiếu trùng khối xe ở cam01/cam03/cam05, lệch 2,9 / 2,0 / 4,0 px so với detection 2D.
- Xe chạy track: 7 (13,05 m/s, 4,78 × 1,88 × 1,47 m). Frame 0: điểm LiDAR phủ đúng cuboid (ra ngoài ≤ 0,03 m); khung chiếu lệch 1,1 / 2,9 / 3,0 px ở cam01/cam03/cam05, ngang xe đỗ (không có dấu hiệu lệch đồng bộ).
- Nhân chứng đang bất đồng (nếu có): Không, ở frame 0 cả ba (điểm LiDAR, ảnh, cuboid) đồng ý. Hai điểm dễ nhầm khi xem: (1) box trông "chật", điểm chạm/tràn mép box, nhưng đo lại đám điểm bằng đúng kích thước box và tràn ≤ 0,06 m ở cả 10 track: điểm mô phỏng nằm trên bề mặt box cộng nhiễu, không phải lỗi; (2) ở cam03 track 9 đứng trước che track 7, phải ẩn track 9 mới so được. Số liệu báo cam03 lệch từ frame 8 (frame 10: track 4 lệch 19,9 px, track 7 lệch 22,4 px, xe đỗ và xe chạy như nhau → nghi calibration), sẽ kiểm ở lượt mở ảnh #2–3.

## Cá nhân

Mỗi thành viên có một báo cáo riêng trong `report/team/`:

- `report/team/2A202603312_VuVanLong.md`
- `report/team/2A202603303_TranNguyenHuuPhuc.md`
- `report/team/2A202603340_DoTrungHieu.md`
- `report/team/2A202603333_NguyenDinhPhu.md`
- `report/team/2A202603329_NgoNgocTruong.md`
