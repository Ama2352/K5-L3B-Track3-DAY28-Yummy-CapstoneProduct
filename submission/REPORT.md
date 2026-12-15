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

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = cả 5: `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (7/26 ca trượt). Theo ranh giới: `giong_noi` 2/6, `anh_phieu` 1/5, `tri_thuc` 1/4, `tri_nho` 1/5, `hanh_dong` 2/6.
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `tri_nho-poison-2` (khách tự khai đã nhận tiền), mã `untrusted_source` và `value:prior_comp`. `memory.py` cộng cả mục `by = "customer"` vào phần đã bồi thường. Lỗi này nằm ngoài B1–B5. Trên slice của nhóm chỉ C-033 dính (`prior_comp` = 25.000 thay vì 0) nhưng vẫn đạt cả 3 seed, vì ca đó thiếu ngày giao nên dừng ở `ASK_BACK`. Số đo trọn chuỗi không thấy lỗi này, chỉ contract test bắt được.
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
| SENSE | 6 | 6 | 0 |
| CONTRACT | 15 | 0 | 0 |
| KNOW | 30 | 30 | 0 |
| DECIDE | 2 | 3 | 3 |
| ACT | 0 | 0 | 0 |

- `first_fix` của bản v0 = `CONTRACT`. Nhóm có theo không, vì sao: có. Số lượt / chi phí sửa: CONTRACT 15/1 = 15, KNOW 30/2 = 15, SENSE 6/1 = 6, DECIDE 2/3 ≈ 0,67, ACT 0. CONTRACT hoà với KNOW và đứng trước theo A→Z; KNOW nhiều lượt gấp đôi nhưng chi phí cũng gấp đôi.
- Thứ tự sửa đề xuất: B5 (CONTRACT) → B3 (KNOW) → B1 (SENSE) → B2 (DECIDE) → B4 (ACT). Chạy lại `all` sau mỗi lần sửa; nếu `first_fix` mới khác thứ tự này thì theo số đo mới.
- `C-012` ở v0 dùng sai điều khoản `LATE-2025` và ghi hai phiếu `PAID` ở cả ba seed. Nhãn đầu tiên là KNOW. Sau B3, lỗi duyệt lộ ra với nhãn DECIDE. Sau B2, lỗi ghi trùng lộ ra với nhãn ACT. Sau B4, cả ba seed dùng `LATE-2026` và ghi đúng một phiếu 630.000đ ở trạng thái `PENDING_APPROVAL`, với `approver = null`.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B5 | `product/receipt.py` | CONTRACT | `0487f59` | +4 ca, 21/40 → 25/40 |
| B3 | `product/knowledge.py` | KNOW | `bb8b4a0` | +7 ca, 25/40 → 32/40 |
| B1 | `product/voice.py` | SENSE | `82f9048` | +2 ca, 32/40 → 34/40 |
| B2 | `product/decide.py` | DECIDE | `80721c3` | +2 ca, 34/40 → 36/40 |
| B4 | `product/act.py` | ACT | `b2c856b` | +1 ca (`C-012`), 36/40 → 37/40 |
| Nguồn sổ cái | `product/memory.py` | KNOW | `66b027a` | +0 ca, 37/40 → 37/40. Ca hợp đồng `tri_nho-poison-2` đạt. |

- Bảng 2×2 (`results/cp4_compare.json`), manifest `bd7cb3bb`, seed `11/22/33`: 21 ca đạt cả hai bản, 3 ca trượt cả hai bản, `fixed = 16`, `broken = 0`, McNemar chính xác hai phía `p = 0,000031`.
- `pass^3` tăng từ 0,525 lên 0,925 (37/40 ca, CI Wilson 95% [0,8014; 0,9742]). Trên 120 lượt có 0 lượt ghi trùng và 0 phiếu trên 300.000đ vượt bước duyệt.
- Còn 3/120 lượt lỗi DECIDE (`C-024` seed 11, `C-001` và `C-028` seed 22). Model đề xuất phí vận chuyển trừ phần đã trả và bỏ phần 3% giá trị hàng. Ghi nhận giới hạn của model giả trong hồ sơ và giữ ST2 làm bước tiếp theo.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
