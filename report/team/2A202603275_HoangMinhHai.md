# Báo cáo cá nhân Day 22 OMS

- Họ tên: Hoàng Minh Hải
- MSSV: 2A202603275
- Nhóm: Vicieo, L3 ca chiều, gói class-b

## Phần việc phụ trách

Trưởng nhóm và reviewer (người E). Tạo task CVAT chính `class-b-Vicieo-OMS` (20 ảnh wb01–wb20, 4 job, đã nạp `work_noisy.xml`) và `class-b-Vicieo-Pose` (8 ảnh wb01, wb03, wb04, wb05, wb08, wb09, wb13, wb20, 2 job). Dẫn calibration 4 ảnh c01–c04, gộp XML bản before, đối chiếu hai lượt gán độc lập, điền phiếu QC 4 và review log, xuất bản after, viết báo cáo nhóm, gắn tag nộp bài.

## Đóng góp và kiểm chéo

Đã gộp phần OMS của Ngân, Hạnh và Tuấn thành `exports/before/oms.xml` (20 ảnh, 40 box) và phần pose của Ngân, Hạnh thành `exports/before/pose.xml` (8 ảnh, 9 skeleton). Chạy normalize và check ra `work/before/` và `reports/before/`: 0 ERROR, 8 `R_PENDING`. Điền 8 mục `qc/qc_form.csv` và 9 dòng `qc/review_log.csv`.

Chưa nhận XML gán độc lập của Trang, nên chưa có bất đồng hai lượt để chốt. `exports/after/` chưa có.

Ca đã chốt: `d22_wb01.jpg`. Pose của Ngân chỉ có 5/17 điểm visible và cả năm mốc đầu đều `outside`. Loại skeleton vì `OUT_OF_SCOPE`, giữ box OMS `e8e680bd647e83b3-b1` person adult S3, `belt=unknown`.

Quyết định đề xuất **Hold**, cùng căn cứ ở mục QC của `report/team/group_report.md`. Hai ca còn mở trước khi xuất bản after: skeleton `34a27eb5dca8b327-p1` trên wb05 là `OUT_OF_SCOPE`; skeleton `736df97a23bc2eb4-p2` trên wb03 đang ghi seat S3 trong khi box người là S5.

## Bằng chứng

- Export: `exports/before/oms.xml`, `exports/before/pose.xml`. Checker: `reports/before/summary.json`, `reports/before/issues.csv`.
- Phiếu `qc/qc_form.csv`, người kiểm Hoàng Minh Hải. Review log `qc/review_log.csv`, dòng `d22_wb01.jpg`.
- Mã đã xử lý: `e8e680bd647e83b3-b1` (wb01, giữ box, bỏ pose). Mã còn mở: `34a27eb5dca8b327-p1` (wb05), `736df97a23bc2eb4-p2` (wb03).
- Báo cáo nhóm, mục Before/after và mục QC.
