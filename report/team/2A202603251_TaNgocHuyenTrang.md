# Báo cáo cá nhân Day 22 OMS

- Họ tên: Tạ Ngọc Huyền Trang
- MSSV: 2A202603251
- Nhóm: Vicieo, L3 ca chiều, gói class-b

## Phần việc phụ trách

Người gán độc lập D. Gán lại từ ảnh, không dùng prelabel và không xem XML của người khác: OMS trên wb08, wb11, wb13, wb15, wb17; pose trên wb08, wb13, wb20. Cùng reviewer kiểm câu 4 (tuổi) và câu 5 (belt) của phiếu QC 4.

## Đóng góp và kiểm chéo

Nguồn: `work/parts/second/oms_trang.xml` và `work/parts/second/pose_trang.xml`, gán lại từ ảnh. Đối chiếu với `exports/before`.

OMS: 14 box trên 5 ảnh (8 `person`, 5 `child_seat`, 1 `item`). Cả 8 person trùng bản before về lớp, seat, age, belt và `can_review`: 4 adult và 4 child, mọi trẻ `can_review=true`, mọi belt là `not_fastened`. wb11 khớp gần như nguyên box (IoU 0,97).

| Ảnh | Khác bản before | Reviewer chốt trong `exports/after` |
|---|---|---|
| `d22_wb08.jpg` | Person child S3 IoU 0,79. Child_seat S3 và person adult S5 tắt `occluded`, before bật | Lấy box trung bình cho trẻ S3. Giữ `occluded=1` |
| `d22_wb11.jpg` | Không khác thuộc tính; IoU 0,97 | Giữ bản before |
| `d22_wb13.jpg` | Person child S3 IoU 0,84. Child_seat S3 tắt `occluded` | Lấy box trung bình cho trẻ S3. Giữ `occluded=1` |
| `d22_wb15.jpg` | Person adult S3 tắt `occluded`; IoU child S5 là 0,91 | Giữ `occluded=1` |
| `d22_wb17.jpg` | Child_seat S3 tắt `occluded`; IoU trẻ S3 là 0,93 | Giữ `occluded=1` |

Pose: 4 skeleton. wb20 seat S5 trùng lượt 1, cùng trạng thái từng điểm. wb08 skeleton S3 cũng trùng. Hai chỗ lệch:

- wb08, người S5: mốc đầu 1–4 lệch 50–94 px; điểm 5 Trang để `visible`, lượt 1 để `occluded`. Điểm 16 của Trang ở y=660, ngoài khung cao 640, nên `outside` đúng. Điểm 17 y≈640 vẫn trong khung. Reviewer giữ đầu theo lượt 1, lấy `outside` cho điểm 16 và giữ `occluded` cho điểm 17.
- wb13, bé S3: Trang để ID 1–3 là `outside` dù tọa độ nằm trong khung, nên scope thành `OUT_OF_SCOPE` (11 điểm visible, không còn mốc đầu). Các cặp ID 6–17 đặt theo bên cơ thể, khớp điểm đối diện của lượt 1. Reviewer giữ skeleton của Hạnh, `IN_SCOPE`, seat S3.

Phần kiểm giúp nhóm: bốn trẻ Trang gán (wb08, wb13, wb15, wb17) cùng age, belt và `can_review` với bản chính. Reviewer xác nhận các dòng `R_PENDING` này trong `qc/review_log.csv`.

Ca khó đã giải quyết là pose wb13. Gán ID theo bên trái/phải cơ thể làm đảo cạnh ảnh, và cờ `outside` trên điểm còn trong khung làm mất scope. Bản chốt dùng ID theo ảnh: ID chẵn là bên phải ảnh.

## Bằng chứng

- File: `work/parts/second/oms_trang.xml`, `work/parts/second/pose_trang.xml`. Bản chốt: `exports/after/oms.xml`, `exports/after/pose.xml`.
- `qc/review_log.csv`: wb08 và wb13 (IoU box trẻ), dòng occluded wb08/wb13/wb15/wb17, hai dòng pose wb13 và wb08. Reviewer Hoàng Minh Hải, trạng thái `fixed`.
- Mã bản before liên quan: `845c2db7baf30990-b1` (wb08 trẻ S3), `b3c031e8f6ed0651-b3` (wb13 trẻ S3), `845c2db7baf30990-p1` (wb08 pose S5), `b3c031e8f6ed0651-p1` (wb13 pose S3).
