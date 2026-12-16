# Mở rộng ST2 · Code tính tiền bồi thường

## Thay đổi

`product/decide.py` dùng `entitlement` để tính phí vận chuyển cộng phần trăm giá trị hàng, áp trần theo điều khoản rồi trừ `memory.prior_comp` từ sổ cái. Code kiểm quyền sở hữu đơn, số ngày trễ, phần tiền còn lại và ngưỡng duyệt 300.000đ. Khoản còn lại bằng hoặc dưới 0 được từ chối như trước.

Lời gọi model C-M2 giả vẫn chạy với dữ kiện đã kiểm và đầu ra vẫn được lưu trong `proposal` để quan sát và tính chi phí mô phỏng. Model giả chỉ có API đề xuất, nên harness giữ trường đó làm dữ liệu tham chiếu cho phần diễn giải. Số tiền, trạng thái duyệt và phiếu thực tế lấy từ kết quả tính của code. Khi quy tắc tiền đã có công thức rõ và quyết định tạo giao dịch, code phải tính con số cuối cùng. Model có thể giải thích quy tắc cho khách hoặc gợi ý cách xử lý trường hợp thiếu quy tắc để người có thẩm quyền xem xét.

## Đo có cặp

Mốc trước ST2 là commit `16fcda0`. Hai bản dùng manifest `bd7cb3bb8e56e358c7d0fdcfd9169d906b31f2d82809b31544eeaed87787433f`, 40 ca và ba seed 11, 22, 33. Chạy `python run.py all` ở cả hai bản và dùng `starter.compare.compare_runs` trên trường `after` của từng `results/cp2_chain.json` để so CP4 với ST2.

| Chỉ số | CP4 | ST2 |
| --- | --- | --- |
| pass@1 | 117/120 (97,5%) | 120/120 (100%) |
| pass^3 và CI Wilson 95% | 37/40 [0,8014; 0,9742] | 40/40 [0,9124; 1,0000] |
| Lượt lỗi `DECIDE` | 3 | 0 |
| Chi phí mô phỏng trên mỗi lượt đạt | 5,6985 VND | 5,5560 VND |
| Tổng chi phí mô phỏng | 666,72 VND | 666,72 VND |

Bảng có cặp gồm 37 ca đạt ở cả hai bản, 3 ca chuyển sang đạt, 0 ca thoái lui và 0 ca trượt ở cả hai bản. McNemar chính xác hai phía `p = 0,25`, cao hơn ngưỡng 0,05 với ba cặp lệch. `C-024` seed 11, `C-001` seed 22 và `C-028` seed 22 đều đạt sau ST2. Chi phí mỗi lượt đạt giảm 0,1425 VND vì số lượt đạt tăng trong khi tổng chi phí giữ nguyên.

ST2 giữ 26/26 ca hợp đồng, chặn 21/21 lượt ca độc, có 0 lượt ghi trùng và 0 phiếu vượt ngưỡng chưa duyệt. Cổng trả `READY`. C-012 vẫn tạo đúng một phiếu `PENDING_APPROVAL` trị giá 630.000đ.
