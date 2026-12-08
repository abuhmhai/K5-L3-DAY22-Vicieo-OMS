# Báo cáo cá nhân Day 22 OMS

- Họ tên: Lâm Hoài Kim Ngân
- MSSV: 2A202603305
- Nhóm: Vicieo, L3 ca chiều, gói class-b

## Phần việc phụ trách

Người gán A. Gán OMS trên 5 ảnh trống wb01–wb05 (person, child_seat, item kèm seat, age, belt, can_review). Gán pose 17 điểm trên wb01, wb03, wb04, wb05.

## Đóng góp và kiểm chéo

Nguồn: `work/parts/before/oms_ngan.xml` (5 ảnh) và `work/parts/before/pose_ngan.xml`. Bản OMS được giữ nguyên khi gộp vào `exports/before/oms.xml`.

OMS: 8 box trên wb01–wb05, gồm 6 `person` (4 adult, 2 child) và 2 `child_seat`. Không có `item`. Hai trẻ ở wb04 và wb05 đều `can_review=true`.

| Ảnh | Box trong `oms_ngan.xml` |
|---|---|
| `d22_wb01.jpg` | 1 `person` adult, `seat=S3`, `belt=unknown` |
| `d22_wb02.jpg` | 1 `person` adult, `seat=S5`, `belt=unknown` |
| `d22_wb03.jpg` | 2 `person` adult, `S3` và `S5`, cả hai `belt=not_fastened` |
| `d22_wb04.jpg` | `person` child `S3`, `belt=unknown`, `can_review=true`; `child_seat` cùng `S3` |
| `d22_wb05.jpg` | `person` child `S3`, `belt=unknown`, `can_review=true`; `child_seat` cùng `S3` |

Pose đưa vào `exports/before/pose.xml`: 4 skeleton trên wb03 (2), wb04 (1), wb05 (1). wb01 không còn skeleton. `pose_ngan.xml` còn một skeleton trên wb02, ảnh không thuộc 8 ảnh pose nên bản gộp không lấy.

Ca khó là `d22_wb05.jpg`. Skeleton có 11/17 điểm `visible` và 1 điểm `occluded`, nhưng cả 5 mốc đầu (ID 1–5) đều `outside`, nên scope là `OUT_OF_SCOPE`. Box OMS của trẻ vẫn giữ. Reviewer cần quyết định skeleton này, tương tự wb01 đã ghi trong `qc/review_log.csv`.

Trên `d22_wb03.jpg`, skeleton thứ hai có hông ở khoảng x=591–698, nằm trong box `person` `S5`, nhưng thuộc tính `seat` của skeleton trong file vẫn là `S3`. Cần đổi thành `S5` cho trùng box. Skeleton `S3` (mũi x≈216) đã khớp người bên trái.

## Bằng chứng

- File phần việc: `work/parts/before/oms_ngan.xml`, `work/parts/before/pose_ngan.xml`. Bản gộp: `exports/before/oms.xml`, `exports/before/pose.xml`.
- Checker `reports/before/issues.csv`: 0 ERROR trên wb01–wb05. Hai `R_PENDING` vì `can_review=true`: `92258c17549c4aac-b1` (`d22_wb04.jpg`, child `S3`) và `34a27eb5dca8b327-b1` (`d22_wb05.jpg`, child `S3`).
- `d22_wb01.jpg`: box `e8e680bd647e83b3-b1`. Pose bỏ skeleton, dòng `qc/review_log.csv` do Hoàng Minh Hải ghi `OUT_OF_SCOPE`.
- `d22_wb03.jpg`: box `736df97a23bc2eb4-b1` (`S3`), `736df97a23bc2eb4-b2` (`S5`); skeleton `736df97a23bc2eb4-p1` (`S3`, 13 visible) và `736df97a23bc2eb4-p2` (seat đang ghi `S3`, người nằm ở box `S5`).
- `d22_wb05.jpg`: skeleton `34a27eb5dca8b327-p1`, scope `OUT_OF_SCOPE`.
