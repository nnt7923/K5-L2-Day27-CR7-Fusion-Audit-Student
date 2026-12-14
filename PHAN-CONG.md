# Phân công nhóm CR7 · Day 27 · Kiểm định hợp nhất Camera–LiDAR

Lớp L2 · Repo nộp: `K5-L2-DAY27-CR7-FusionAudit` (public) · Trưởng nhóm: Ngô Ngọc Trường

## 1. Vai trò

| Bí danh | Họ tên | MSSV | Vai | Máy CVAT (offline) | Tệp chịu trách nhiệm |
| --- | --- | --- | --- | --- | --- |
| P1 | Vũ Văn Long | 2A202603312 | Trưởng guideline | seq01 | `ket-qua/thresholds.yaml`, mục T1 trong `TEAM.md` |
| P2 | Trần Nguyễn Hữu Phúc | 2A202603303 | Người chạy lệnh | seq02 | `ket-qua/track_health_01..04.csv`, `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv` |
| P3 | Đỗ Trung Hiếu | 2A202603340 | Trưởng nhật ký | seq03 | `ket-qua/audit_log.csv` (người duy nhất ghi) |
| P4 | Nguyễn Đình Phú | 2A202603333 | Trưởng QC | seq04 | `ket-qua/qc6.csv`, `ket-qua/decision.md` |
| P5 | Ngô Ngọc Trường | 2A202603329 | Điều phối / trưởng nhóm | seq05 (hold-out) | `ket-qua/check_report.md`, `ket-qua/present.pdf`, `report/team/group_report.md`, git + tag `lock-d27` |

Mỗi người tự viết báo cáo cá nhân đã tạo sẵn trong `report/team/<MSSV>_<HoTen>.md`.

## 2. Việc chung của cả 5 người

**Trước buổi (khi còn mạng):**

- [ ] Clone fork nhóm bằng URL HTTPS (Trường gửi).
- [ ] `python -m pip install -r requirements.txt`
- [ ] `python check_setup.py --cvat-url http://localhost:8080`: CVAT phải từ **v2.84.0** trở lên.
- [ ] Nếu CVAT cũ: `bash scripts/upgrade_cvat.sh <thư-mục-cvat>` (cần internet để pull Docker image; Windows dùng Git Bash/WSL).
- [ ] Gửi email cho Trường để điền `TEAM.md`.

**Trong buổi:**

- [ ] Giải nén `day27_practice.zip` vào `data/` (không commit `data/`, zip, ảnh, mật khẩu).
- [ ] Tạo task CVAT **chỉ cho sequence của mình** (thay `0N` và tài khoản CVAT trên máy mình):

  ```sh
  python scripts/build_cvat_task.py --seq data/sequence_0N --out ../d27-cvat/seq0N.zip
  python scripts/push_cvat_labels.py create --seq data/sequence_0N --zip ../d27-cvat/seq0N.zip --group CR7 --host http://localhost:8080 --user <tai-khoan>
  ```

- [ ] Hoàn thành báo cáo cá nhân (mục 2–3 và **3 câu Exit ticket**) trước phút 135.
- [ ] Sau buổi: **tự nộp URL fork lên LMS** bằng tài khoản cá nhân trước hạn GMT+7.

## 3. Quy trình CVAT offline và quỹ 30 lượt mở ảnh

1. Mỗi máy chỉ giữ một sequence. Cần xem cờ ở seq nào thì sang máy chủ seq đó (hoặc chủ máy chia sẻ màn hình).
2. Trước khi mở, hỏi Hiếu còn quỹ không: tổng ≤ 30, ≤ 10 lượt/sequence, ≤ 3 lượt/track.
3. Xem xong báo Hiếu: `seq, frame, track_id, cam, reviewer (P1..P5), reason, finding`. Hiếu ghi một dòng vào `audit_log.csv`.
4. Báo Phúc để điền `checked=yes`, `correct=yes|no` vào dòng cờ tương ứng.
5. Báo Phú họ lỗi vừa xác nhận (calib / đồng bộ / size drift / yaw lật / ID swap / ghost).
6. Máy ai hỏng CVAT: chuyển sequence đó sang máy khác còn chạy, ghi lại vào `TEAM.md`.

Lượt xem frame 0 của seq01 ở T1 là lượt làm quen, **không** tính vào quỹ.

## 4. Việc từng người theo mốc

| Mốc | Long (P1) | Phúc (P2) | Hiếu (P3) | Phú (P4) | Trường (P5) |
| --- | --- | --- | --- | --- | --- |
| **T1 · 0–15′** | Tạo task seq01, xem frame 0, ghi mục T1 trong `TEAM.md` | Tạo task seq02 | Tạo task seq03, chép `templates/audit_log.csv` → `ket-qua/` | Tạo task seq04 | Điền email + chốt nhánh A/B/C trong `TEAM.md`, chạy `labkit --checkpoint team`, commit |
| **T2 · 15–40′** | Đọc 4 bảng sức khỏe, chốt 6 ngưỡng, mỗi dòng `# lý do:` có số; giữ `calib_deg: 0.5` | Chạy `labkit --health` seq01–04, gửi CSV cho Long | Chuẩn bị bảng theo dõi quỹ theo seq/track | Đọc bảng sức khỏe, đánh dấu track nghi size drift / yaw / tốc độ lạ | Chạy `labkit --checkpoint thresholds`, commit |
| **T3 · 40–80′** | Ghi lại điều chỉnh ngưỡng (sequence sạch, ngưỡng quá lỏng) | Chạy `fusion_checks_l2.py` seq01–04, điền `checked/correct` | Ghi `audit_log.csv`, giữ quỹ, đảm bảo mỗi luật xem ≥ 3 cờ | Gom cờ đã xác nhận theo họ lỗi, đo px xe đỗ / xe chạy | Chạy `scripts/park_vs_move.py` ra `ket-qua/park_vs_move.md` (gợi ý camera nghi calib/đồng bộ cho Hiếu chọn chỗ mở ảnh); viết `check_report.md` (precision đúng/đã xem + px xe đỗ / xe chạy) |
| **⛔ Phút 80** | Không sửa ngưỡng sau mốc này | — | Chốt số lượt đã dùng | — | `labkit --checkpoint flags` → commit → `git tag lock-d27` → push HEAD + tag |
| **T4 · 80–95′** | — | Chạy seq05 **đúng 1 lần** → `flags_holdout.csv`, `labkit --checkpoint holdout` | Phân phần quỹ còn lại cho seq05 | Ghi họ lỗi tìm thấy ở seq05 | Tạo task seq05 trên máy mình nếu cần mở ảnh |
| **T5 · 95–135′** | Viết báo cáo cá nhân; hỗ trợ slide 1 (ngưỡng) | Viết báo cáo cá nhân; hỗ trợ slide 4 (seq05) | Viết báo cáo cá nhân; hỗ trợ slide 2 (cờ đúng/sai) | Điền `qc6.csv`, `decision.md` (đơn vị nhỏ nhất, Hold/Rework có điều kiện); viết báo cáo cá nhân; slide 5 | `present.pdf` (5 slide), `group_report.md`, `labkit --checkpoint submit`, push |
| **T6 · 135–180′** | Trả lời câu hỏi về ngưỡng | Trả lời câu hỏi về seq05 | Trả lời câu hỏi về nhật ký | Trả lời câu hỏi về quyết định | Trình bày 6′, điều phối chất vấn 3′ |

## 5. 5 slide (`ket-qua/present.pdf`, không dán ảnh dữ liệu)

1. Ngưỡng và lý do: Long
2. Một cờ đúng, một cờ sai, kèm số: Hiếu
3. Calibration hay đồng bộ (px xe đỗ / xe chạy): Trường
4. Kết quả sequence 05: Phúc
5. Quyết định và điều kiện: Phú

## 6. Mã nguyên nhân (cho Phú)

| Lỗi | Mã |
| --- | --- |
| Calibration xoay (xe đỗ và xe chạy lệch như nhau, bước nhảy từ một frame) | `SNS` |
| Lệch đồng bộ (xe đỗ khớp, xe chạy lệch tăng theo tốc độ) | `SNS` hoặc `PRC` |
| Box ma (không có điểm LiDAR) | `LBL` hoặc `MDL` |
| Size drift, yaw lật, ID swap, lỗi cuboid khác | `LBL` |

Sequence chưa kiểm xong: `sync_signature=chua_kiem`, quyết định **Hold**, ghi `condition`.
