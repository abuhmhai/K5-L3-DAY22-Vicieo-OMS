# Báo cáo cá nhân Day 22 OMS

- **Họ tên**: Đặng Gia Tuấn
- **MSSV**: 2A202603067
- **Nhóm / Ca**: Nhóm Vicieo · Ca chiều (`class-b`)

## Phần việc phụ trách

- Tham gia bước Calibration chung của nhóm trên 4 ảnh `d22_c01.jpg`–`d22_c04.jpg` để thống nhất seat map (`S3`, `S4`, `S5`; loại trừ `S1`, `S2`), quy tắc gắn nhãn `child_seat` trống, `belt` và bật `can_review` cho `age=child`.
- Tạo task CVAT `Vicieo-OMS-tuan` cho 10 ảnh `w11`–`w20` (`d22_wb11.jpg`–`d22_wb20.jpg`), nạp cấu hình nhãn `config/cvat_oms_labels.json` và prelabel `data/prelabels/work_noisy.xml`.
- Rà soát, sửa toàn bộ lỗi prelabel và gán bổ sung đầy đủ nhãn OMS (`person`, `child_seat`, `item`) cùng các thuộc tính (`seat`, `age`, `belt`, `can_review`, `occluded`) cho 10 ảnh `d22_wb11.jpg`–`d22_wb20.jpg`, sau đó xuất `oms_tuan.zip` (`oms_tuan.xml`) và chạy checker cục bộ kiểm chứng.

## Đóng góp và kiểm chéo

### 1. So sánh các lớp và thuộc tính đã chỉnh sửa (`work_noisy.xml` → `oms_tuan.xml`)

Tổng thể trên 10 ảnh `w11`–`w20`: số lượng box tăng từ **19 box** (3 `ERROR`, 1 `REVIEW`) lên **24 box** (**0 `ERROR`**, 5 `REVIEW` loại `R_PENDING` do chủ động bật `can_review=true` cho tất cả ca trẻ em để reviewer xác nhận).

| Ảnh | Prelabel (`work_noisy.xml`) | Sau chỉnh sửa (`oms_tuan.xml`) |
|---|---|---|
| `d22_wb11.jpg` | 1 `person` gán nhầm `seat=S1` (`E_SEAT_LAYOUT`), `belt=unknown`; thiếu người ở `S5` | Sửa `S1` → `S3`, `belt=not_fastened`; thêm mới `person` ở `S5` (`adult`, `belt=not_fastened`) |
| `d22_wb12.jpg` | `S3` là `person` thiếu `belt` (`E_SCHEMA`); `S5` gán nhầm thùng hàng thành `person` (`belt=fastened`) | Bổ sung `belt=not_fastened` cho `person` `S3`; đổi box `S5` từ `person` → `item` |
| `d22_wb13.jpg` | Có `item` (`S5`) và `child_seat` (`S3`), **bỏ sót** `person` (trẻ sơ sinh) trong nôi tối | Giữ `item` (`S5`) và `child_seat` (`S3`); thêm mới `person` (`S3`, `age=child`, `belt=not_fastened`, `can_review=true`) |
| `d22_wb14.jpg` | 2 box `person` đè nhau trên cùng ghế `S3` (`R_DUP_SEAT`), `belt=unknown` | Xóa box trùng, giữ 1 box `person` `S3` (`adult`, `belt=not_fastened`) |
| `d22_wb15.jpg` | `S5` gán nhầm trẻ thành `age=adult`, **thiếu** `child_seat` ở `S5`; cả 2 `person` để `belt=unknown` | Đổi `person` `S5` sang `age=child`, bật `can_review=true`, thêm mới `child_seat` (`S5`), đặt `belt=not_fastened` cho `S3` và `S5` |
| `d22_wb16.jpg` | Balo đỏ trên `S3` bị gán nhầm thành `person` (`age=adult`, `belt=fastened`); giữ `child_seat` trống `S5` | Đổi box `S3` từ `person` → `item`; giữ `child_seat` trống `S5` |
| `d22_wb17.jpg` | Có 2 `child_seat` (`S3`, `S5`), **bỏ sót** `person` (trẻ em) ngồi trên ghế trẻ `S3` | Giữ 2 `child_seat`; thêm mới `person` (`S3`, `age=child`, `belt=not_fastened`, `can_review=true`) |
| `d22_wb18.jpg` | Có 2 `child_seat` (`S3`, `S5`), **bỏ sót** `person` (trẻ sơ sinh) nằm trong nôi `S3` | Giữ 2 `child_seat`; thêm mới `person` (`S3`, `age=child`, `belt=not_fastened`, `can_review=true`) |
| `d22_wb19.jpg` | Balo đỏ trên `S3` bị gán nhầm thành `person` (`belt=fastened`); `person` `S5` thiếu `belt` (`E_SCHEMA`) | Đổi box `S3` từ `person` → `item`; bổ sung `belt=not_fastened` cho `person` `S5` |
| `d22_wb20.jpg` | Có 2 `child_seat` (`S3` trống, `S5`), **bỏ sót** `person` (trẻ em) ngồi ở `S5` | Giữ 2 `child_seat`; thêm mới `person` (`S5`, `age=child`, `belt=not_fastened`, `can_review=true`) |

### 2. Một ca khó đã giải quyết (`d22_wb13.jpg`)

- **Tình huống**: Trong `d22_wb13.jpg`, phía sau kính hậu có vùng ánh sáng rất gắt trong khi nửa dưới cabin (đặc biệt khu vực nôi sơ sinh ở ghế `S3`) chìm trong bóng tối. Prelabel `work_noisy.xml` chỉ đánh dấu `child_seat` ở `S3` và `item` (thùng carton) ở `S5`, bỏ sót hoàn toàn trẻ sơ sinh đang nằm trong nôi ở `S3` — nếu chỉ nhìn lướt sẽ dễ nhầm là ghế trẻ em trống (giống `d22_c03.jpg` hoặc `d22_wb20.jpg` ở `S3`).
- **Cách xử lý**: Tăng độ tương phản khi soi vùng nôi `S3` để xác nhận sự hiện diện của trẻ (nhận diện đôi tất trắng và phần thân áo sáng nằm sâu trong nôi), vẽ bổ sung box `person` (`[141.98, 376.60, 339.82, 607.19]`) với `seat=S3`, `age=child`, `belt=not_fastened` (dây an toàn đỏ của xe bên `S3` vẫn treo dọc thành xe, không có dây chéo vai–hông qua người trẻ), đồng thời bật `can_review=true` để Reviewer kiểm tra chéo (và lưu ý cho thành viên phụ trách Pose 17 vì `w13` thuộc danh sách 8 ảnh cần gán Pose).

## Bằng chứng

- **Tệp xuất CVAT**: `oms_tuan.zip` (`oms_tuan.xml`).
- **Đối chiếu checker trước khi sửa** (`reports/noisy/issues.csv`): `19` box, `3 ERROR` (`E_SEAT_LAYOUT` trên `d22_wb11.jpg`, `E_SCHEMA` trên `d22_wb12.jpg` và `d22_wb19.jpg`), `1 REVIEW` (`R_DUP_SEAT` trên `d22_wb14.jpg`).
- **Đối chiếu checker sau khi sửa** (`reports/tuan_after/issues.csv` & `reports/tuan_compare/compare.json`): `24` box, `0 ERROR`, `5 REVIEW` (`R_PENDING` do `can_review=true` trên các box `age=child`):
  - `d22_wb13.jpg`: `b3c031e8f6ed0651-b3` (`person`, `seat=S3`, `age=child`, `can_review=true`)
  - `d22_wb15.jpg`: `1d68e48fb28ae4c4-b1` (`person`, `seat=S5`, `age=child`, `can_review=true`) và `1d68e48fb28ae4c4-b2` (`child_seat`, `seat=S5`)
  - `d22_wb17.jpg`: `6ff1d6acf6ed5832-b1` (`person`, `seat=S3`, `age=child`, `can_review=true`)
  - `d22_wb18.jpg`: `7056a4b8651142f5-b3` (`person`, `seat=S3`, `age=child`, `can_review=true`)
  - `d22_wb20.jpg`: `899305b791615060-b3` (`person`, `seat=S5`, `age=child`, `can_review=true`)
