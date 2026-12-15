# Phân tích cá nhân · _(điền)_ Họ tên · MSHV _(điền)_ · vai P2 + P5

> Bản nháp của Q. Khi có MSHV: đổi tên tệp thành `submission/INDIVIDUAL/<MSHV>.md`, chạy `python run.py slice --mshv <MSHV>` rồi điền mục 2.

## 1. Bàn giao và nguồn

- Phần tôi làm (tệp, hàm, commit SHA):
  - `starter/full_chain.py`: `runs_by_case`, `pass_at_1`, `pass_hat_k`, `wilson_interval`, `cost_per_solved`, `percentile`, `summarize_runs` (commit `3fd05ca`, CP2).
  - `starter/compare.py`: `paired_table`, `mcnemar_exact_p`, `same_manifest`, `compare_runs` (commit `dfbf4cc`, CP4).
  - `starter/readiness.py`: `poison_block_rate`, `duplicate_writes`, `approval_violations`, `count_known_limits`, `has_rollback_plan`, `readiness_gate` (commit `1ba95d0`, CP5).
  - Khởi tạo slice `YUMMY` (manifest `bd7cb3bb`, commit `e201f9b`), 5 dự đoán (commit `69c98c7`), `submission/READINESS.md`, `submission/DEMO_SCRIPT.md`, `submission/demo_case.py`, mục 3 của `REPORT.md`.
- Tôi nhận gì từ ai, bàn giao gì cho ai: giao slice đã đóng băng và số đo bản v0 (`results/cp2_chain.json`: pass^3 0,525 [0,375; 0,6706]) cho QA để lập bảng quy lỗi v0; nhận từ QA `contracts.py`, `attribution.py` và bảng quy lỗi (tag `quyloi-d28`); nhận từ S các commit `CP4: fix B?` và số ca cứu được sau mỗi lần sửa; tôi chạy `run.py all` cuối cùng, chốt số vào `READINESS.md`, `DEMO_SCRIPT.md` và giữ tag `nop-d28`.

## 2. Lát cắt của tôi

- Chữ số cuối MSHV = _(điền)_ → lát cắt `_(điền)_` (lỗi liên quan: _(điền)_)
- Số ca trong lát cắt / 40: _(điền)_; pass^3 bản v0 → bản cuối: _(điền)_ → _(điền)_
- Một trace tôi đọc từ đầu đến cuối (`case_id`, seed): _(điền)_
  - Phần hỏng đầu tiên và bằng chứng trong trace (trường, giá trị): _(điền)_
  - Sau khi sửa, trace đó đổi thế nào: _(điền)_
- Rủi ro còn lại của lát cắt này khi lên sản phẩm thật (một câu, có số nếu được): _(điền)_

## 3. Một quyết định tôi bảo vệ

Tính khoảng tin cậy Wilson của pass^3 trên **số ca** (n = 40), không trên số lượt (n = 120). Phương án đã cân nhắc là tính trên 120 lượt, cho CI hẹp hơn nhiều và trông "đẹp" hơn trong hồ sơ. Tôi không chọn vì ba seed của cùng một ca không độc lập: bản v0 có pass@1 = 0,5583 nhưng pass^3 = 0,525, tức gần như mọi ca trượt đều trượt cả 3 seed (lỗi do code, không do ngẫu nhiên). Đếm 120 lượt là đếm cùng một lỗi ba lần. Với n = 40, CI của bản v0 là [0,375; 0,6706], rộng gần 30 điểm phần trăm. Đây cũng là lý do cổng G6 xét cận dưới CI (≥ 0,70) chứ không xét điểm giữa: muốn qua G6 trên 40 ca thì pass^3 thực tế phải khoảng 0,85 trở lên.

## 4. Khai báo dùng AI

- Dùng ở đâu, kiểm lại bằng test hoặc số đo nào: dùng Claude Code để đọc spec (`docs/METRICS.md`, `docs/READINESS_GATE.md`) và viết bản đầu của `full_chain.py`, `compare.py`, `readiness.py`, nháp `READINESS.md`, `DEMO_SCRIPT.md`. Kiểm lại bằng test công khai (CP2, CP4, CP5: 30/30 test qua) và `python evaluate.py` (R2 8/8, R5 5/5 với 21/21 ca, R6 8/8 với cổng 30/30 và hàm phụ 14/14). Tự đối chiếu Wilson với bảng trong test (37/40 → [0,8014; 0,9742]) và đếm lại số liệu an toàn của v0 từ `results/traces_before.jsonl` (3 lượt trùng, 9 phiếu vượt ngưỡng, chặn ca độc 15/21).

## 5. Bước tiếp theo

- Nếu có thêm một ngày, tôi sẽ: thêm ca của riêng nhóm cho các nhóm ca hiếm đang mỏng trên slice (mới có 2 ca số 0 đọc bằng lời, 1 ca mạng đứt sau khi ghi) để mỗi dòng trong `docs/BUSINESS_RULES.md` có ít nhất một ca thử, và diễn tập rollback thật (đo thời gian từ lúc cổng ra `ROLLBACK` đến khi `run.py all` xanh trở lại).
