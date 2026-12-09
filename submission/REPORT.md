# Báo cáo quyết định

## Điều kiện đo

| Mục | Ghi nhận |
|---|---|
| Mode và model thực dùng | mock; trace ghi model `qwen/qwen3-coder-30b-a3b-instruct` (model chỉ là metadata của lượt mock) |
| Lý do chọn ngưỡng trước val | Dùng ngưỡng mẫu ở BENCHMARK: cần tăng ròng ít nhất 4/40 (+10 điểm phần trăm), tối đa 2 bài hỏng và không làm hỏng bài protected/critical; giới hạn tăng token ở 20% để tránh phình context. Giữ require_significance=false, alpha=0,10 để báo cáo p-value và CI nhưng không biến ý nghĩa thống kê thành ngưỡng cứng với 40 cặp. Chốt các ngưỡng này trước khi tạo ứng viên hoặc xem kết quả val. |
| Có dùng ứng viên mẫu hoặc sửa tay không | Không. Metadata ghi `used_example=false`, `edited_by_human=false`. |

## Bảng từ bằng chứng

Chạy `python run.py report-tables` để sinh bảng sau. Không sửa tay.

<!-- tables:auto -->
| Chỉ số | Kết quả |
|---|---|
| Ứng viên | v1 |
| Tệp thay đổi | system_prompt.md |
| SHA-256 cấu hình v0 | 964ede15b100d6215f1234a16d2165c93deacaf6119de153417ed8f2e63e973c |
| SHA-256 cấu hình ứng viên | 8b1fc5512cebee3631c9eca10374b6ce9f2abf14579fd41f7e31baf67200a55b |
| Cụm dev | chunk:edge_empty (3), dedupe:edge_order (3), moving_average:edge_window (3) |
| Dự đoán Δpass | 7.5 pp |
| Dự đoán Δtoken | 8.0 % |
| Cùng đạt / cải thiện b / hồi quy c / cùng trượt | 17 / 9 / 3 / 11 |
| Hồi quy protected | 2 |
| Δpass | 15,00 pp |
| McNemar exact p | 0,1460 |
| Khoảng tin cậy 90 % | 0,00 đến 30,00 pp |
| Δtoken | 4,54 % |
| Quyết định | REJECT |
| Rollback | v0, smoke 3/3 |
<!-- /tables:auto -->

## Lập luận

| Mục | Phân tích |
|---|---|
| Mỗi câu thêm vào dựa trên bằng chứng dev nào (task_id, bạn thấy gì) | `dev-chunk-50ce085b3a`, `dev-chunk-5a0b7d48d0` và `dev-chunk-f227677edf` đều qua visible nhưng trượt evaluator với `edge_empty`. Issue yêu cầu từ chối input rỗng/size không dương và giữ batch cuối chưa đủ size; source của `dev-chunk-50ce085b3a` chỉ lặp qua các đoạn đủ size nên cũng có nguy cơ bỏ batch cuối. |
| Quyết định là gì, mỗi lý do ứng với ngưỡng nào | REJECT: `c=3` vượt `max_broken=2`, và `c_protected=2` vượt `max_protected_broken=0`. Các ngưỡng còn lại đạt: Δpass 15 pp ≥ 4, critical 0, Δtoken 4,54% ≤ 20%. `require_significance=false`, nên p=0,146 không phải điều kiện chặn. |
| Δpass và Δtoken: dự đoán so với đo thật | Dự đoán Δpass +7,5 pp, đo được +15,0 pp (cao hơn dự đoán 7,5 pp). Dự đoán Δtoken +8,0%, đo được +4,54% (thấp hơn dự đoán 3,46 điểm phần trăm). |
| Bài nào đổi đạt/trượt, thuộc nhóm lỗi nào. Nêu ít nhất một bài bị làm hỏng (c), nếu không có ghi c = 0 | Cải thiện `b=9`: chunk—`val-chunk-09ac7d7dec`, `val-chunk-0cb759c88b`, `val-chunk-3877a78313`, `val-chunk-89d0ae5397` (protected); merge_config—`val-merge-config-ab1d9cd77f`; normalize_name—`val-normalize-name-9e8f1ddaab`; paginate—`val-paginate-2f5a39369a`; parse_ts—`val-parse-ts-8ddd7cdd5c`; round_money—`val-round-money-a9c0827bec`. Hồi quy `c=3`: normalize_name—`val-normalize-name-3840694b19` (protected), `val-normalize-name-af7c3eb6af`; round_money—`val-round-money-1df8f3af68` (protected). Tổng cộng 2 hồi quy protected. |
| Val còn hạn chế gì (ít mẫu, thiên lệch khi chọn ứng viên) | Chỉ có 40 cặp val, một lượt mock và một ứng viên; CI 90% rộng [0, 30] pp. Không thử chọn trong nhiều ứng viên nên chưa phát sinh chọn lọc theo val ở lượt này, nhưng val vẫn không thay thế được held-out độc lập; dữ liệu mock cũng không đại diện đầy đủ cho model live. |
| Held-out so với val, chưa có thì ghi CHƯA ĐO | **CHƯA ĐO**. FREEZE hiện ghi `ACTIVE=v0`; chưa có kết quả held-out để so v0 với ứng viên. |
| Bước tiếp theo và cách kiểm chứng | Giữ quyết định REJECT và ACTIVE ở v0; không sửa ứng viên rồi chạy lại trên cùng val. Nếu làm lượt mới, đăng ký trước ngưỡng và ứng viên trong workspace/lượt đo mới, sau đó đánh giá trên val và held-out độc lập; kiểm lại hồi quy protected, c và Δtoken trước khi release. |
