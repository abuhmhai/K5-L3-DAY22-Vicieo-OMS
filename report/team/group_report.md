# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Ca chiều, gói `class-b`, ảnh `d22_wb01.jpg`–`d22_wb20.jpg`. Seat map `config/seat_maps/zoe_rear.json` (`zoe_rear_v1`), camera `sviro_zoe_rear`, giấy phép SVIRO `CC-BY-NC-SA-4.0`.

Ghế lấy theo chỗ hông đặt lên bệ ghế. Camera này không thấy hàng trước: S1 và S2 là `not_present`, gán hai mã đó là lỗi layout. S3 là ghế bên trái ảnh, S4 là chỗ giữa, S5 là ghế bên phải ảnh. S4 vẫn hợp lệ khi hông nằm giữa, kể cả khi chỗ giữa thường trống. Không suy mã ghế chỉ từ vị trí x.

## Câu hỏi guideline

Quy ước nhóm áp dụng khi gán. Phiếu `qc/qc_form.csv` đã trả lời 8 mục trên bản `exports/before`. Lượt gán độc lập của Trang nằm ở `work/parts/second/`.

1. Mọi `person`, kể cả trẻ, có một box. Búp bê không phải `person`. Bộ ảnh này là người render.
2. Mọi `child_seat` có box, kể cả ghế trống. `child_seat` và `person` cùng ghế là bình thường.
3. Seat chỉ dùng S3, S4, S5 trên camera này. Hai `person` cùng ghế thì đưa review. Người lớn bế trẻ là ngoại lệ hợp lệ: hai box, cùng ghế, trẻ để `age=child`, không xóa box.
4. `age=child` chỉ khi có căn cứ người nhỏ trên ghế trẻ hoặc ghế sơ sinh, rồi bật `can_review`. Không đoán tuổi bằng pixel. Cờ tắt sẽ ra `R_CHILD_REVIEW_FLAG`.
5. `belt=fastened` chỉ khi thấy dây chéo vai–hông. Thấy vùng đai mà không có dây: `not_fastened`. Thiếu bằng chứng: `unknown`. Dây bị che không thành fastened chỉ vì box có `occluded`.
6. `item` gắn ghế S1–S5, `floor` hoặc `other`. Không gán phần cố định của xe. Cạnh ngắn dưới 20 px thì đưa review, không dùng ngưỡng đó để bỏ người.
7. Box ôm phần nhìn thấy, không vẽ nốt phần khuất. `occluded` là cờ của shape.
8. Pose chỉ trên `w01`, `w03`, `w04`, `w05`, `w08`, `w09`, `w13`, `w20`. Mỗi người đủ scope có một skeleton 17 điểm, thuộc tính `seat` trùng box của người đó. ID chẵn 2–16 là bên phải ảnh, ID lẻ 3–17 là bên trái ảnh, mũi là ID 1. Điểm `outside` dùng cờ `outside=1`, không đặt tọa độ giả rồi để visible. Scope cần ít nhất 6/17 điểm visible và một mốc đầu (ID 1–5) visible hoặc occluded. Dưới ngưỡng đó là `UNCERTAIN_SCOPE`: người phụ trách quyết, không xóa box OMS.

## Before/after và ca khó

Bản before là `exports/before/oms.xml` và `exports/before/pose.xml`, gộp từ `work/parts/before/oms_ngan.xml`, `oms_hanh.xml`, `oms_tuan.xml`, `pose_ngan.xml`, `pose_hanh.xml`.

OMS before: 40 box, 20 `person` (12 adult, 8 child) trên 16/20 ảnh, 15 `child_seat`, 5 `item`. Ghế chỉ S3 (25 box) và S5 (15 box). `reports/before/summary.json`: 0 ERROR, 8 REVIEW, cả 8 đều là `R_PENDING` vì `can_review=true` trên trẻ. Reviewer đã duyệt cả 8: mỗi trẻ ngồi trong `child_seat` cùng ghế (wb04, wb05, wb08, wb13, wb17, wb18 ở S3; wb15, wb20 ở S5), nên `age=child` có căn cứ và giữ `can_review=true`. Ghi 8 dòng `confirmed` trong `qc/review_log.csv`.

Prelabel wb11–wb20 đã sửa, ghi trong `qc/review_log.csv` (Tuấn): túi đổi thành `item` ở wb12, wb16, wb19; thêm trẻ ở wb13; thêm `child_seat` ở wb15; wb11 bỏ `seat=S1`; wb14 bỏ person trùng ghế S3.

Pose before: 8 skeleton trên 6 ảnh. wb01 và wb05 không còn skeleton vì ngoài scope.

| Ảnh | Việc reviewer chốt hoặc còn mở |
|---|---|
| `d22_wb01.jpg` | Đã chốt. 5/17 điểm visible, cả ID 1–5 `outside`, `OUT_OF_SCOPE`. Bỏ skeleton, giữ box `e8e680bd647e83b3-b1` person S3. Dòng review log, reviewer Hoàng Minh Hải. |
| `d22_wb05.jpg` | Đã chốt. Skeleton `34a27eb5dca8b327-p1` có 11 điểm visible nhưng ID 1–5 đều `outside`, nên `OUT_OF_SCOPE`. Bỏ skeleton, giữ box trẻ `34a27eb5dca8b327-b1` S3. Dòng review log, reviewer Hoàng Minh Hải. |
| `d22_wb03.jpg` | Đã chốt. `736df97a23bc2eb4-p1` seat S3 khớp người trái. `736df97a23bc2eb4-p2` có hông ở x≈591–698, trong box person S5 `736df97a23bc2eb4-b2`; đổi seat skeleton sang S5. Dòng review log, reviewer Hoàng Minh Hải. |
| `d22_wb13.jpg` | Đã chốt. Skeleton `b3c031e8f6ed0651-p1` seat S3, 8/17 visible, mốc đầu 1–3 occluded, `IN_SCOPE`, trùng box trẻ `b3c031e8f6ed0651-b3`. Dòng review log, Nguyễn Thị Hồng Hạnh. |


### Đối chiếu hai lượt và bản after

Trang gán độc lập OMS wb08, wb11, wb13, wb15, wb17 và pose wb08, wb13, wb20 (`work/parts/second/oms_trang.xml`, `pose_trang.xml`), chỉ mở XML lượt 1 sau khi cả hai đã export. Hai lượt khớp số box, lớp, seat, age, belt, `can_review` và seat skeleton. Reviewer chốt `exports/after/` từ bản before và các quyết định sau, ghi từng dòng trong `qc/review_log.csv`:

| Ảnh | Bất đồng | Quyết định |
|---|---|---|
| `d22_wb08.jpg` | Box trẻ S3, IoU 0,79 | Lấy box trung bình hai lượt |
| `d22_wb13.jpg` | Box trẻ S3, IoU 0,84 | Lấy box trung bình hai lượt |
| wb08, wb13, wb15, wb17 | 5 box lượt 1 bật `occluded`, Trang tắt | Giữ `occluded=1` |
| `d22_wb13.jpg` | Pose trẻ: Trang đảo trái/phải 7 cặp, mốc đầu `outside` dù trong khung | Giữ skeleton lượt 1 theo quy ước ID theo phía ảnh |
| `d22_wb08.jpg` | Pose S5 điểm 16 | `outside` (y=660, ngoài khung) |
| `d22_wb08.jpg` | Pose S5 mốc đầu 1–5 lệch 50–94 px | Reviewer xem ảnh, xác nhận lượt 1 (Hạnh) đúng; giữ lượt 1 |

Các cặp còn lại IoU 0,90–0,98; pose wb08 S3 và wb20 lệch trung bình 4–5 px. After: 40 box, 8 skeleton đều `IN_SCOPE`, `reports/after/summary.json` 0 ERROR, 8 REVIEW (`R_PENDING` trên 8 trẻ, đã duyệt). `reports/compare/compare.json` không đổi số lỗi giữa before và after.

## QC và quyết định bàn giao

Phiếu: `qc/qc_form.csv`. Review log: `qc/review_log.csv`. Checker: `reports/before/issues.csv`, `reports/after/issues.csv`, so sánh `reports/compare/compare.json`.

Tám mục phiếu đều trả lời có bằng chứng trên bản before và giữ nguyên trên bản after: đủ person và child_seat, không còn S1/S2 hay ghế trùng, 8 trẻ đều `can_review=true`, belt 16 `not_fastened` và 4 `unknown`, 5 item không dưới ngưỡng, 11/40 box `occluded=1`, XML đủ thuộc tính. Checker 0 `E_SEAT_LAYOUT`, 0 `R_DUP_SEAT`, 0 `R_CHILD_REVIEW_FLAG`, 0 `E_SCHEMA`.

Quyết định đề xuất: **Release**.

Căn cứ: bản `exports/after/` có 0 ERROR; 8 REVIEW đều là `R_PENDING` trên trẻ đã duyệt và giữ `can_review=true`. Hai lượt gán độc lập khớp lớp và thuộc tính trên cả 5 ảnh gán lại; các bất đồng về khung box, cờ `occluded` và pose đã chốt và ghi trong `qc/review_log.csv`, không còn dòng `open`. Phiếu QC 8 mục đều `yes` kèm bằng chứng. Ca pose chưa đủ scope (wb01, wb05) có nguyên nhân và bằng chứng. Gold của ca nằm ở Coach nên nhóm chưa tính được `n_bad/n`; nếu tỷ lệ lỗi box của Coach vượt 5% hoặc có thuộc tính dưới 98% thì quyết định chuyển theo rubric.

## Phân công và lệnh chạy lại

Phân công nằm ở [TEAM.md](../../TEAM.md). Ngân gán wb01–wb05, Hạnh gán wb06–wb10 và pose wb08, wb09, wb13, wb20, Tuấn sửa OMS wb11–wb20, Trang gán độc lập, Hải gộp XML, chạy checker và viết phiếu.

```text
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
```

Khi đã có `exports/after/`:

```text
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```
