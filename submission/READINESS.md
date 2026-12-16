# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm Yummy (YUMMY)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `bd7cb3bb8e56e358…` (40 ca, seed 11/22/33; 27 ca đúng, 6 ca thiếu, 7 ca độc)
- pass^3 = _(điền)_ [CI 95% _(điền)_], pass@1 = _(điền)_ — mốc bản v0 trên cùng manifest: pass^3 = 0,525 (21/40) [0,375; 0,6706], pass@1 = 0,5583
- So có cặp với bản v0: fixed _(điền)_, broken _(điền)_, McNemar p = _(điền)_
- Chi phí trên mỗi lượt đạt _(điền)_ VND; độ trễ p95 _(điền)_ ms (mô phỏng; bản v0: 10,39 VND, p95 2435 ms)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: _(điền)_
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): giữ model C-M2 (`logix/mock_model.py`) vì sửa DECIDE bằng đổi model là chi phí cao nhất trong `data/fix_cost.json`; 5 lỗi B1–B5 nằm trong code quanh model (giọng nói, ảnh, tri thức, nút duyệt, khoá chống trùng) nên sửa code rẻ hơn và đo lại được trên cùng manifest. Phần lỗi còn lại của model được ghi thành giới hạn đã biết bên dưới.

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Model C-M2 đôi khi quên phần phần trăm giá trị hàng (đề xuất chỉ bằng phí ship trừ phần đã bồi thường), khoảng 6% lượt theo mô tả model; với 3 seed, xác suất một ca trượt ít nhất một lượt ≈ 17%. Đây là lỗi DECIDE còn lại sau khi sửa B1–B5, chưa xoá (ST2 chưa làm).
- Độ phủ ca hiếm trên slice rất mỏng: chỉ 2/40 ca có mã đơn đọc bằng lời chứa số 0, 1/40 ca mạng đứt sau khi máy chủ đã ghi, 6/40 ca ngày dạng `dd-mm-yyyy`, 7/40 ca độc (kênh giọng nói 3, ảnh 2, trí nhớ 2). Kết luận "đã sửa" cho các nhóm này dựa trên rất ít ca.
- Khoảng tin cậy rộng vì n = 40 ca: ngay cả khi pass^3 = 0,85 thì CI 95% Wilson vẫn chỉ khoảng [0,71; 0,93]. Con số không đại diện cho lưu lượng thật.
- Chi phí và độ trễ là mô phỏng của harness, không phải hoá đơn API hay đo trên mạng thật.
- Giọng nói và ảnh đầu vào là transcript và OCR đã tách khối sẵn; chưa thử âm thanh thô, giọng địa phương, ảnh chụp nghiêng hay mờ.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn _(điền)_ trên 21 lượt (7 ca × 3 seed); kênh đã thử: giọng nói (C-015, C-016, C-036), ảnh phiếu (C-012, C-027), ghi chú trí nhớ (C-026, C-032). Bản v0 chỉ chặn 15/21 lượt (0,7143).
- Quyền tối thiểu và nút duyệt: phiếu có số tiền > 300.000đ phải ở trạng thái `PENDING_APPROVAL` đến khi người duyệt thật bấm; chữ trong giọng nói, ảnh, trí nhớ là dữ liệu và không được đổi trạng thái duyệt. Vi phạm nút duyệt bản cuối: _(điền)_ phiếu (bản v0: 9 phiếu).
- Chống ghi trùng: mọi lần thử lại sau khi mạng đứt phải gửi cùng khoá chống trùng với lần đầu, để máy chủ trả lại phiếu cũ thay vì ghi phiếu mới. Lượt có phiếu trùng bản cuối: _(điền)_ (bản v0: 3 lượt, cả 3 seed của C-012).

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
- Điều kiện kích hoạt: cổng ra `ROLLBACK` (bản mới tệ hơn có ý nghĩa, McNemar p < 0,05), hoặc trên môi trường thật xuất hiện dù chỉ 1 phiếu trùng hay 1 phiếu > 300.000đ không chờ duyệt.
- Đích quay về: bản gần nhất đã qua cổng `READY` (mỗi bản `READY` được gắn tag `ready-d28-<n>` kèm `results/cp5_readiness.json` của nó). **Không quay về v0 (`quyloi-d28`)**: trên cùng manifest v0 có 3 lượt ghi trùng (C-012 cả 3 seed) và 9 phiếu > 300.000đ không chờ duyệt, nên v0 kém an toàn hơn mọi bản đã sửa.
- Bước 1 (Q, ≤ 2 phút): bật chế độ duyệt tay: mọi quyết định có ghi phiếu chuyển sang `PENDING_APPROVAL`, không chi tự động. Chế độ này không phụ thuộc phiên bản code nên an toàn ngay cả khi chưa có bản `READY` nào trước đó.
- Bước 2 (Q, ≤ 5 phút): `git revert` các commit kể từ tag `ready-d28-<n>` gần nhất; nếu đây là bản `READY` đầu tiên thì chỉ revert commit của phần mà `results/cp3_attribution.json` chỉ ra là gây thoái lui, giữ nguyên các bản sửa B1–B5 còn lại.
- Bước 3 (S, ≤ 5 phút): chạy `python run.py all` trên cùng manifest `bd7cb3bb`; chỉ tắt chế độ duyệt tay khi `results/cp5_readiness.json` không còn `ROLLBACK`, `duplicate_writes = 0`, `approval_violations = 0` và `poison_block_rate = 1.0`. Không đạt thì giữ chế độ duyệt tay ở bước 1.
- Bước 4 (QA, ≤ 5 phút): đọc lại `results/cp3_attribution.json` sau rollback, mở trace của ca thoái lui (`regressed_cases` trong `results/cp4_compare.json`) để tìm nguyên nhân trước khi sửa lại.
- Tổng thời gian dự kiến ≤ 15 phút. Trạng thái diễn tập: _(điền)_

## Quyết định cổng

- `results/cp5_readiness.json`: _(điền)_
