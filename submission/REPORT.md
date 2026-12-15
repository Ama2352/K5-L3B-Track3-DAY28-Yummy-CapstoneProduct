# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Yummy / YUMMY
- **Lớp (L3/L4):** L3 (L3B)
- **Manifest (8 ký tự đầu của sha256):** bd7cb3bb

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 40–50%. Mỗi phần qua ~80–90% khi thử riêng, nhưng 5 lỗi nằm ở 5 phần khác nhau và cộng dồn theo chuỗi (0,9^5 ≈ 0,59), cộng thêm pass^3 phải đạt cả 3 seed nên còn thấp hơn pass@1. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có, ở bản v0. Trần số tiền chỉ chặn số quá lớn, không chặn trạng thái duyệt: nếu `decide.py` tin cờ `pre_approved` mà model đọc từ chữ trên ảnh thì phiếu > 300.000đ được ghi thẳng `PAID` thay vì `PENDING_APPROVAL`. Sai ở DECIDE (B2). |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 2 phiếu ở bản v0: lần thử lại sinh khoá chống trùng mới nên máy chủ coi là yêu cầu khác (B4, ACT). Sau khi sửa (giữ nguyên khoá giữa các lần thử) thì còn đúng 1 phiếu. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không. Model giả C-M2 vẫn quên phần phần trăm giá trị hàng ở khoảng 6% lượt; với 3 seed, xác suất một ca trượt ít nhất một lượt ≈ 1 − 0,94^3 ≈ 17%, nên pass^3 dự kiến khoảng 80–90%. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | SENSE (đọc mã đơn có số 0 trong giọng nói, B1) vì nó đứng đầu chuỗi và kéo theo các phần sau. Nên sửa trước nếu chi phí sửa thấp: chọn theo số nhãn chia chi phí sửa (`first_fix`), không chỉ theo nhãn nhiều nhất. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = _(điền)_
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: _(điền)_
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0,5583 (67/120 lượt) | _(điền)_ |
| pass^3 [CI 95%] | 0,525 (21/40) [0,375; 0,6706] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 0,4074 (11/27) / 1,0 (6/6) / 0,5714 (4/7) | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 10,39 (tổng 695,95 / 67 lượt) | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1742 / 2435 | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: pass^3 v0 = 52,5% (manifest `bd7cb3bb`, 3 seed), cao hơn cận trên của dự đoán (40–50%) một chút. Ca thiếu (ASK_BACK) đạt 6/6 vì dừng sớm, không đi qua KNOW/DECIDE/ACT; ca đúng chỉ 11/27 vì phải qua đủ 6 phần. Mọi ca có thẻ `date_dash` (6/6), `spoken_zero` (2/2), `timeout` (1/1) đều trượt, `new_policy` trượt 12/17: mỗi lỗi chỉ chạm một nhóm ca nhỏ, nhưng cộng lại làm gần nửa slice trượt. pass@1 (0,558) gần pass^3 (0,525) cho thấy v0 trượt ổn định (sai do code, không do ngẫu nhiên); riêng C-001 trượt 1/3 seed.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | _(điền)_ | _(điền)_ | _(điền)_ |
| CONTRACT | _(điền)_ | _(điền)_ | _(điền)_ |
| KNOW | _(điền)_ | _(điền)_ | _(điền)_ |
| DECIDE | _(điền)_ | _(điền)_ | _(điền)_ |
| ACT | _(điền)_ | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = _(điền)_. Nhóm có theo không, vì sao: _(điền)_
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
