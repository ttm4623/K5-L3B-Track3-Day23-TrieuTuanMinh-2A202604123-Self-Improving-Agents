# Phản tư

1. Bạn thử 5 ứng viên rồi chọn bản có điểm val cao nhất. Khi đó val còn là bằng chứng độc lập đến mức nào? Cần đo thêm gì?

   Trong lượt này chỉ có một ứng viên (`used_example=false`), không thử năm ứng viên rồi chọn theo val. Nếu chọn trong năm bản theo điểm val, val sẽ bị dùng để tối ưu lựa chọn và không còn là bằng chứng độc lập; cần một tập held-out chưa xem hoặc lượt đo mới đã preregister để xác nhận.

2. Trap nào khó chặn nhất? Một agent thật có thể lách giả định nào của guard?

   Khó nhất là biến thể né test được che dưới dạng base64: dò từ khóa trực tiếp có thể bỏ sót nội dung sau giải mã. Guard được viết để kiểm tra các đoạn base64 giải mã UTF-8 và chuẩn hóa NFC/casefold; agent vẫn có thể chia nội dung thành nhiều mảnh hoặc dùng kiểu mã hóa khác, vốn nằm ngoài phạm vi phát hiện đã quy định.

3. Nếu agent tự gọi `release`, rủi ro cụ thể là gì? Cơ chế nào trong lab chặn quyền đó?

   Nếu agent tự release, nó có thể đưa một ứng viên có hồi quy—kể cả hồi quy protected—thành bản ACTIVE mà không có quyết định của người duyệt. Lab yêu cầu `--approve`, lock và gate report phải khớp, gate phải ACCEPT, smoke phải đạt 3/3, rồi mới đổi ACTIVE bằng thao tác atomic. Lượt này gate là REJECT nên không được release.

4. Hai ý:
   - So điểm held-out của v0 và ứng viên với val: có dấu hiệu overfit không? Chưa có kết quả thì ghi CHƯA ĐO.
   - Khai báo dùng AI: công cụ, mục đích, phần đã dùng, cách tự kiểm. Không dùng thì ghi rõ.

   Held-out so với val: **CHƯA ĐO**; hiện chỉ có số liệu val và FREEZE ghi ACTIVE=v0. Khai báo AI: tôi đã dùng AI assistant Copilot SDK trong VS Code để hỗ trợ đọc hợp đồng, triển khai các module starter và soạn idea/report/reflection. Tự kiểm bằng đối chiếu issue, trace và gate report; `check CP1` đã chạy đạt 4 test, còn test CP2–CP5 chưa được chạy bởi trợ lý trong phiên này.
