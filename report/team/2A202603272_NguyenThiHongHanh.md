# Báo cáo cá nhân Day 22 OMS

- Họ tên: Nguyễn Thị Hồng Hạnh
- MSSV: 2A202603272
- Nhóm: Vicieo, L3 ca chiều, gói class-b

## Phần việc phụ trách

Người gán B. Gán OMS trên 5 ảnh trống wb06–wb10. Gán pose 17 điểm trên wb08, wb09, wb13, wb20; chốt mã ghế wb13 và wb20 với Tuấn để seat của skeleton trùng seat của box.

## Đóng góp và kiểm chéo

Nguồn: `work/parts/before/oms_hanh.xml` (5 ảnh) và `work/parts/before/pose_hanh.xml` (4 ảnh). Cả hai phần được giữ khi gộp vào `exports/before/`.

OMS: 8 box trên wb06–wb10, gồm 4 `child_seat`, 3 `person` (2 adult, 1 child) và 1 `item`. wb06, wb07 và wb10 không có người.

| Ảnh | Box trong `oms_hanh.xml` |
|---|---|
| `d22_wb06.jpg` | `child_seat` trống `S3`, `occluded=1` |
| `d22_wb07.jpg` | `child_seat` trống `S3`, `occluded=1` |
| `d22_wb08.jpg` | `person` child `S3`, `belt=not_fastened`, `can_review=true`; `person` adult `S5`, `belt=not_fastened`, `occluded=1`; `child_seat` `S3`, `occluded=1` |
| `d22_wb09.jpg` | `child_seat` trống `S3`, `occluded=1`; `person` adult `S5`, `belt=not_fastened`, `occluded=1`, box chạm mép phải ảnh (xbr=960) |
| `d22_wb10.jpg` | 1 `item` `S3` (khoảng 227×202 px), không có người |

Pose: 5 skeleton, tất cả `IN_SCOPE`, seat trùng box `person` của cùng ảnh. wb08 có hai skeleton (`S5` 14 điểm visible, `S3` 16 điểm visible). wb09 một skeleton `S5` (12 visible). wb13 và wb20 chốt seat với box OMS của Tuấn: wb13 là trẻ `S3`, wb20 là trẻ `S5`.

Ca khó là `d22_wb13.jpg`. Bé nằm trong ghế trẻ, skeleton chỉ có 8/17 điểm `visible`; mốc đầu 1–3 là `occluded`, ID 4 và 5 là `outside`. Vẫn đủ scope vì có mốc đầu và đủ 6 điểm visible. Seat skeleton là `S3`, trùng box `person` child `b3c031e8f6ed0651-b3`. Đã ghi ở `qc/review_log.csv`.

## Bằng chứng

- File phần việc: `work/parts/before/oms_hanh.xml`, `work/parts/before/pose_hanh.xml`. Bản gộp: `exports/before/oms.xml`, `exports/before/pose.xml`.
- Checker `reports/before/issues.csv`: 0 ERROR trên các ảnh của Hạnh. Một `R_PENDING` đúng cờ trẻ: `845c2db7baf30990-b1` (`d22_wb08.jpg`, child `S3`).
- OMS: `4764e3b7dcf40ef0-b1` (wb06), `88a2c15bb15e9de9-b1` (wb07), `845c2db7baf30990-b1`/`b2`/`b3` (wb08), `5adaf6423f2118eb-b1`/`b2` (wb09), `7e53676007ce5f70-b1` (wb10, item).
- Pose: `845c2db7baf30990-p1` (`S5`) và `845c2db7baf30990-p2` (`S3`) trên wb08; `5adaf6423f2118eb-p1` trên wb09; `b3c031e8f6ed0651-p1` trên wb13; `899305b791615060-p1` trên wb20.
- `qc/review_log.csv`, dòng `d22_wb13.jpg`: Hạnh bổ sung skeleton seat `S3`, 8/17 điểm visible, mốc đầu 1–3 occluded, `IN_SCOPE`.
