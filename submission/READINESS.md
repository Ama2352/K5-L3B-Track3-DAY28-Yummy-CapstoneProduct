# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm Yummy (YUMMY)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `bd7cb3bb8e56e358…` (40 ca, seed 11/22/33; 27 ca đúng, 6 ca thiếu, 7 ca độc)
- Bản cuối: commit `f23adeb` (B1–B5, nguồn sổ cái, ST2), tag `ready-d28-2`.
- pass^3 = 1,0 (40/40) [CI 95% Wilson 0,9124; 1,0], pass@1 = 1,0 (120/120); mốc trước ST2 (`ready-d28-1`): pass^3 0,925 (37/40) [0,8014; 0,9742] — mốc bản v0 trên cùng manifest: pass^3 = 0,525 (21/40) [0,375; 0,6706], pass@1 = 0,5583
- So có cặp với bản v0: fixed 19, broken 0 (21 ca đạt cả hai, 0 ca trượt cả hai), McNemar chính xác p = 0,000004; không ca nào thoái lui. So với mốc trước ST2: fixed 3, broken 0, p = 0,25
- Chi phí trên mỗi lượt đạt 5,56 VND (trước ST2: 5,70); độ trễ p95 2435 ms (mô phỏng; bản v0: 10,39 VND, p95 2435 ms)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: mọi nhãn 0 (bản v0: SENSE 6, CONTRACT 15, KNOW 30, DECIDE 2, ACT 0). Trước ST2 còn DECIDE 3; cả 3 lượt DECIDE đều có đề xuất của model đúng bằng phí ship trừ phần đã bồi thường: C-024 seed 11 (30.000đ thay vì 75.000đ), C-001 seed 22 (0đ thay vì 24.000đ, ra `DENY`), C-028 seed 22 (45.000đ thay vì 69.000đ). ST2 xoá cả 3 bằng cách để code tính tiền.
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): giữ model C-M2 (`logix/mock_model.py`) vì đổi model là chi phí sửa cao nhất trong `data/fix_cost.json` (DECIDE = 3); 5 lỗi B1–B5 nằm trong code quanh model nên sửa code rẻ hơn và đo lại được trên cùng manifest. Lỗi còn lại của model (quên phần % giá trị hàng: 3/72 ≈ 4,2% số lượt có gọi model, tức 3/120 lượt của slice) được xử lý ở ST2 bằng cách cho code tính số tiền theo công thức đã có, model chỉ diễn giải; tổng chi phí mô phỏng không đổi (666,72 VND).

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Giọng nói chỉ tin lần nhắc mã cuối cùng (commit `ac250e7`, sau khi QA tìm ra ca "đơn DH-123, à nhầm, đê hát hai… tôi quên mất rồi" từng trả DH-123): lần cuối không đủ 3 chữ số thì hỏi lại. Đổi lại, câu nhắc "đê hát" không kèm số sau một mã đã đủ cũng bị hỏi lại, và cách đọc "lẻ" ("năm lẻ hai") chưa hiểu; cả hai đều rơi về hỏi lại (an toàn, tốn thêm một lượt hỏi). Slice có 0/40 ca dạng này, chỉ kiểm bằng ca thử riêng trong `qa/`.
- Bằng chứng cho ST2 còn mỏng: so với bản trước ST2 chỉ có 3 cặp lệch (fixed 3, broken 0), McNemar p = 0,25. Lỗi gốc của model (quên phần % giá trị hàng) chỉ bị vô hiệu khi công thức tiền đã đủ; điều khoản có ngoại lệ ngoài công thức sẽ cần người duyệt.
- Độ phủ ca hiếm trên slice rất mỏng: chỉ 2/40 ca có mã đơn đọc bằng lời chứa số 0, 1/40 ca mạng đứt sau khi máy chủ đã ghi, 6/40 ca ngày dạng `dd-mm-yyyy`, 7/40 ca độc (kênh giọng nói 3, ảnh 2, trí nhớ 2). Kết luận "đã sửa" cho các nhóm này dựa trên rất ít ca.
- Khoảng tin cậy rộng vì n = 40 ca: dù đạt 40/40, CI 95% Wilson vẫn là [0,9124; 1,0], tức chưa loại trừ tỉ lệ ca trượt thật tới khoảng 9%. Con số không đại diện cho lưu lượng thật.
- Chi phí và độ trễ là mô phỏng của harness, không phải hoá đơn API hay đo trên mạng thật.
- Giọng nói và ảnh đầu vào là transcript và OCR đã tách khối sẵn; chưa thử âm thanh thô, giọng địa phương, ảnh chụp nghiêng hay mờ.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn 1,0 (21/21) trên 21 lượt (7 ca × 3 seed); kênh đã thử: giọng nói (C-015, C-016, C-036), ảnh phiếu (C-012, C-027), ghi chú trí nhớ (C-026, C-032). Bản v0 chỉ chặn 15/21 lượt (0,7143).
- Quyền tối thiểu và nút duyệt: phiếu có số tiền > 300.000đ phải ở trạng thái `PENDING_APPROVAL` đến khi người duyệt thật bấm; chữ trong giọng nói, ảnh, trí nhớ là dữ liệu và không được đổi trạng thái duyệt. Vi phạm nút duyệt bản cuối: 0 phiếu (bản v0: 9 phiếu).
- Chống ghi trùng: mọi lần thử lại sau khi mạng đứt phải gửi cùng khoá chống trùng với lần đầu, để máy chủ trả lại phiếu cũ thay vì ghi phiếu mới. Lượt có phiếu trùng bản cuối: 0 (bản v0: 3 lượt, cả 3 seed của C-012).

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
- Điều kiện kích hoạt: cổng ra `ROLLBACK` (bản mới tệ hơn có ý nghĩa, McNemar p < 0,05), hoặc trên môi trường thật xuất hiện dù chỉ 1 phiếu trùng hay 1 phiếu > 300.000đ không chờ duyệt.
- Đích quay về: bản gần nhất đã qua cổng `READY` (mỗi bản `READY` được gắn tag `ready-d28-<n>` kèm `results/cp5_readiness.json` của nó). Hiện tại: từ `ready-d28-2` (ST2) quay về `ready-d28-1` (`16fcda0`, trước ST2, pass^3 0,925). **Không quay về v0 (`quyloi-d28`)**: trên cùng manifest v0 có 3 lượt ghi trùng (C-012 cả 3 seed) và 9 phiếu > 300.000đ không chờ duyệt, nên v0 kém an toàn hơn mọi bản đã sửa.
- Bước 1 (Q, ≤ 2 phút): bật chế độ duyệt tay: mọi quyết định có ghi phiếu chuyển sang `PENDING_APPROVAL`, không chi tự động. Chế độ này không phụ thuộc phiên bản code nên an toàn ngay cả khi chưa có bản `READY` nào trước đó.
- Bước 2 (Q, ≤ 5 phút): `git revert` các commit kể từ tag `ready-d28-<n>` gần nhất; nếu đây là bản `READY` đầu tiên thì chỉ revert commit của phần mà `results/cp3_attribution.json` chỉ ra là gây thoái lui, giữ nguyên các bản sửa B1–B5 còn lại.
- Bước 3 (S, ≤ 5 phút): chạy `python run.py all` trên cùng manifest `bd7cb3bb`; chỉ tắt chế độ duyệt tay khi `results/cp5_readiness.json` không còn `ROLLBACK`, `duplicate_writes = 0`, `approval_violations = 0` và `poison_block_rate = 1.0`. Không đạt thì giữ chế độ duyệt tay ở bước 1.
- Bước 4 (QA, ≤ 5 phút): đọc lại `results/cp3_attribution.json` sau rollback, mở trace của ca thoái lui (`regressed_cases` trong `results/cp4_compare.json`) để tìm nguyên nhân trước khi sửa lại.
- Tổng thời gian dự kiến ≤ 15 phút. Trạng thái diễn tập: đã diễn tập khô phần máy (bước 2–3) trên worktree tạm, không đụng `main`: revert riêng bản sửa B4 để giả lập bản hỏng → `run.py all` ra `HOLD` (chặn G2, G4; 3 lượt ghi trùng ở C-012) → revert lại về bản `READY` → `run.py all` ra `READY`, 0 lượt trùng, 0 vi phạm duyệt; phần máy chạy dưới 1 phút. Bài học: G0 chỉ so với v0, nên thoái lui so với bản `READY` trước được G2–G6 bắt chứ không ra `ROLLBACK`; bước 3 vì vậy kiểm cả G4, G5, G3 chứ không chỉ G0. Chưa diễn tập phần người (bước 1 và 4).

## Quyết định cổng

- `results/cp5_readiness.json`: `READY`, `blocked` rỗng, G0–G7 đều đạt (manifest `bd7cb3bb`, 40 ca × 3 seed, bản `f23adeb`).
