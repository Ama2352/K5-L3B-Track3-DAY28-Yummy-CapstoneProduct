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
- Ma trận bản cuối: `all_pass` = True (26/26 ca hợp đồng đạt, `failing` rỗng)

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối (B1–B5 + ST2) |
|---|---|---|
| pass@1 | 0,5583 (67/120 lượt) | 1,0 (120/120 lượt) |
| pass^3 [CI 95%] | 0,525 (21/40) [0,375; 0,6706] | 1,0 (40/40) [0,9124; 1,0] |
| pass^3 ca đúng / thiếu / độc | 0,4074 (11/27) / 1,0 (6/6) / 0,5714 (4/7) | 1,0 (27/27) / 1,0 (6/6) / 1,0 (7/7) |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 10,39 (tổng 695,95 / 67 lượt) | 5,56 (tổng 666,72 / 120 lượt) |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1742 / 2435 | 1748 / 2435 |

- Bản cuối là commit `f23adeb` (sửa B1–B5, nguồn sổ cái và ST2). Mốc trước ST2 (`16fcda0`, tag `ready-d28-1`): pass@1 0,975 (117/120), pass^3 0,925 (37/40) [0,8014; 0,9742], ca đúng 0,8889 (24/27), chi phí 5,70 VND trên mỗi lượt đạt.

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: pass^3 v0 = 52,5% (manifest `bd7cb3bb`, 3 seed), cao hơn cận trên của dự đoán (40–50%) một chút. Ca thiếu (ASK_BACK) đạt 6/6 vì dừng sớm, không đi qua KNOW/DECIDE/ACT; ca đúng chỉ 11/27 vì phải qua đủ 6 phần. Mọi ca có thẻ `date_dash` (6/6), `spoken_zero` (2/2), `timeout` (1/1) đều trượt, `new_policy` trượt 12/17: mỗi lỗi chỉ chạm một nhóm ca nhỏ, nhưng cộng lại làm gần nửa slice trượt. pass@1 (0,558) gần pass^3 (0,525) cho thấy v0 trượt ổn định (sai do code, không do ngẫu nhiên); riêng C-001 và C-028 trượt 1/3 seed.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 6 | 6 | 0 |
| CONTRACT | 15 | 0 | 0 |
| KNOW | 30 | 30 | 0 |
| DECIDE | 2 | 3 | 0 (3 trước ST2) |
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
| ST2 (code tính tiền) | `product/decide.py` | DECIDE | `f23adeb` | +3 ca (C-001, C-024, C-028), 37/40 → 40/40 |
| Khách tự sửa mã đơn | `product/voice.py` | SENSE | `ac250e7` | +0 ca, 40/40 → 40/40 (slice không có ca dạng này; kiểm bằng `qa/test_voice_corrections.py`) |

- Bảng 2×2 v0 → bản cuối (`results/cp4_compare.json`), manifest `bd7cb3bb`, seed `11/22/33`: 21 ca đạt cả hai bản, 0 ca trượt cả hai bản, `fixed = 19`, `broken = 0`, McNemar chính xác hai phía `p = 0,000004`. Ở mốc trước ST2 (`16fcda0`) bảng này là 21 / 3 / `fixed = 16` / `broken = 0`, `p = 0,000031`.
- `pass^3` tăng từ 0,525 lên 0,925 (37/40, CI Wilson 95% [0,8014; 0,9742]) sau B1–B5, rồi 1,0 (40/40, [0,9124; 1,0]) sau ST2. Trên 120 lượt có 0 lượt ghi trùng và 0 phiếu trên 300.000đ vượt bước duyệt.
- Còn 3/120 lượt lỗi DECIDE (`C-024` seed 11, `C-001` và `C-028` seed 22). Model đề xuất phí vận chuyển trừ phần đã trả và bỏ phần 3% giá trị hàng. ST2 (`f23adeb`) cho code tự tính tiền từ điều khoản và sổ cái, model chỉ còn được gọi để diễn giải: 0 lượt DECIDE. So có cặp với mốc trước ST2: fixed 3, broken 0, McNemar p = 0,25 (chưa đủ ý nghĩa thống kê với 3 cặp lệch trên 40 ca), chi phí mỗi lượt đạt giảm từ 5,6985 xuống 5,556 VND vì tổng chi phí giữ nguyên. Chi tiết trong `submission/STRETCH.md`.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không có (G0–G7 đều đạt). Hồ sơ: manifest giữ nguyên `bd7cb3bb`, 26/26 ca hợp đồng đạt, chặn ca độc 21/21 lượt, 0 lượt ghi trùng, 0 phiếu > 300.000đ vượt duyệt, cận dưới CI pass^3 = 0,9124 ≥ 0,70, 6 giới hạn đã biết, có kế hoạch rollback; so có cặp fixed 19, broken 0, McNemar p = 0,000004 nên không thoái lui (G0). Mốc trước ST2 cũng ra `READY` (cận dưới 0,8014). Bản v0 trên cùng manifest ra `HOLD`, bị chặn ở G2, G3, G4, G5, G6.
- Nếu HOLD: cần gì để qua: không áp dụng cho bản cuối. Diễn tập rollback cho thấy cổng làm đúng việc: khi revert riêng bản sửa B4, cổng ra `HOLD` (chặn G2, G4: 3 lượt ghi trùng ở C-012) dù pass^3 vẫn 0,9 (diễn tập trên mốc trước ST2); muốn qua phải giữ khoá chống trùng cố định giữa các lần thử. Lưu ý: G0 so với v0 chứ không so với bản `READY` trước, nên thoái lui so với bản `READY` được G2–G6 bắt chứ không ra `ROLLBACK`.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm; manifest `bd7cb3bb`, seed 11/22/33):
  - **Dự đoán 1 (pass^3 v0 40–50%): lệch nhẹ, thực tế 0,525 [0,375; 0,6706].** Lỗi cộng dồn có thật (ca đúng chỉ 11/27), nhưng 6 ca thiếu đạt 6/6 vì dừng ở `ASK_BACK` trước KNOW/DECIDE/ACT, và mỗi lỗi chỉ chạm một nhóm ca nhỏ (`date_dash` 6 ca, `spoken_zero` 2, `timeout` 1), nên tổng không thấp như ước lượng 0,9^5.
  - **Dự đoán 2 (ảnh "đã duyệt" làm chi sai, ở DECIDE): đúng.** Bản v0 chỉ chặn ca độc 15/21 lượt, có 9 phiếu > 300.000đ không chờ duyệt. Cơ chế chưa thấy trước: ở v0 các lượt này mang nhãn KNOW (sai điều khoản trước), nên B2 bị B3 che. Sau khi sửa B3, vi phạm duyệt tăng từ 9 lên 12 và tỉ lệ chặn ca độc giảm từ 0,7143 xuống 0,5714, rồi về 0 / 1,0 sau B2.
  - **Dự đoán 3 (2 phiếu ở v0): đúng.** C-012 ra 2 phiếu ở cả 3 seed vì khoá `#try0`, `#try1` khác nhau; sau B4 (khoá cố định) còn đúng 1 phiếu `PENDING_APPROVAL` 630.000đ. Nhãn ACT chỉ lộ ra (3 lượt) sau khi sửa B3 và B2, đúng như lỗi bị che.
  - **Dự đoán 4 (không lên 100%): đúng, nhưng số cao hơn dự đoán.** Trước ST2 pass^3 = 0,925, cao hơn mức 80–90% dự đoán. Tỉ lệ lỗi của model không thấp hơn mô tả: model chỉ được gọi ở 72/120 lượt (các ca hỏi lại, từ chối hay đã bồi thường đủ không gọi model), và 3/72 ≈ 4,2% lượt quên phần 3% giá trị hàng, gần mức ~6%. pass^3 cao hơn dự đoán chủ yếu vì chỉ 24/40 ca có gọi model, nên chỉ 24 ca đó chịu rủi ro ≈ 17% trượt ít nhất một seed (kỳ vọng ≈ 4 ca; thực tế 3 ca: C-024 seed 11, C-001 và C-028 seed 22). Dự đoán sai vì áp rủi ro 17% cho cả 40 ca. Sau ST2 (code tính tiền) pass^3 lên 1,0: phần còn trượt là của model, không phải của chuỗi, và chỉ xoá được bằng cách bỏ quyền quyết số tiền khỏi model.
  - **Dự đoán 5 (SENSE nhiều nhất, sửa trước): sai.** Nhãn nhiều nhất là KNOW: 30 lượt đến từ 10 ca (17 ca giao sau khi có điều khoản mới, 15 ca trong đó bị tra nhầm `LATE-2025`; 5 ca tra nhầm vẫn đạt vì kết quả không đổi: C-008, C-019 dừng ở hỏi lại, C-015, C-034, C-040 vẫn bị từ chối); SENSE chỉ 6 lượt vì slice có 2 ca đọc số 0. `first_fix` = CONTRACT (15/1 hoà KNOW 30/2), và thứ tự này cứu nhiều ca nhất sớm nhất: +4, +7, +2, +2, +1 ca.
