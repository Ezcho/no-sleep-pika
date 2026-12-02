Source: https://no-sleep-pika.online/guide/vi/why-ai-forgets-long-chats/
Language: vi

AI GUIDE · 2026-12-02

# “Tôi đã nói rồi mà”: vì sao AI bỏ sót yêu cầu trước đó?

Lịch sử còn lưu không bảo đảm mọi chi tiết sẽ được dùng trong câu trả lời tiếp theo. Hãy chốt mục tiêu hiện tại và mang theo ghi chú bàn giao khi mở chat mới.

## Lịch sử còn đó, sao yêu cầu bị bỏ sót?

Bạn yêu cầu đề xuất một trang nhưng nhận được năm trang. Trước hết hãy nhắc lại: “Giữ đối tượng đọc đã thống nhất, rút còn một trang và không thêm mục mới.” Sau đó kiểm tra kết quả.

Độ dài chưa chắc là nguyên nhân. Chỉ dẫn mâu thuẫn, mục tiêu mơ hồ, thiếu tệp hoặc lỗi của mô hình cũng có thể xảy ra. Không có số lượt nhắn cố định buộc mọi người phải mở chat mới.

Giúp dễ tìm các quyết định hiện tại. Đây là minh họa ý tưởng, không phải tính năng ứng dụng.

## Ba thứ trông giống trí nhớ

Lịch sử là bản ghi bạn có thể mở. Ngữ cảnh hiện tại là thông tin được đưa cho mô hình để tạo câu trả lời này. Bộ nhớ lưu riêng hoặc ghi chú dự án là cơ chế khác, tùy sản phẩm. Tệp tồn tại không có nghĩa AI đã đọc nó.

## Thêm chữ chưa chắc giải quyết được

Anthropic xem ngữ cảnh là tài nguyên hữu hạn và đề cập đến tóm tắt, ghi chú có cấu trúc, truy xuất thông tin liên quan. Tóm tắt có thể bỏ mất chi tiết; đầu vào dài có thể khiến thông tin quan trọng khó được sử dụng. Không có nghĩa mọi cuộc trò chuyện dài đều thất bại hay các sản phẩm xử lý lịch sử giống nhau.

[Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

## Tiếp tục hay mở chat mới?

Cứ tiếp tục nếu mục tiêu không đổi và sửa ngắn gọn là đủ. Cân nhắc chat mới khi mục tiêu đổi nhiều hoặc quyết định cũ lẫn với mới. Mở lại không tự giải quyết: hãy gửi quyết định mới nhất, tệp thật hoặc liên kết truy cập được, bỏ ý tưởng đã loại.

## Mẫu bàn giao có thể sao chép

Đây là mẫu đề xuất của bài viết, không phải lệnh của sản phẩm. Ghi trạng thái hiện tại, đánh dấu điều chưa biết và bỏ thông tin bí mật. Gắn “hoàn thành” với tệp hoặc kết quả kiểm tra để phân biệt kế hoạch với việc đã làm.

```
Mục tiêu:
Quyết định mới nhất:
Điều kiện không được thay đổi:
Việc đã hoàn thành và bằng chứng:
Việc còn lại / bước tiếp theo:
Tệp hoặc liên kết truy cập được:
Điều chưa biết / chưa kiểm tra:
Trước khi bắt đầu: nhắc lại mục tiêu, giới hạn và chỉ ra tài liệu không truy cập được.
```

## Kiểm tra bằng một kết quả nhỏ

Yêu cầu trợ lý mới nhắc lại mục tiêu, giới hạn, bước tiếp theo và tài liệu không truy cập được. Tóm tắt nghe hợp lý không chứng minh đã đọc tệp. Hãy yêu cầu kiểm tra tài liệu và xem một kết quả nhỏ có đáp ứng điều kiện như một trang hay không.

Nguồn và phạm vi

Bài độc lập của no-sleep-pika. Nguồn Anthropic hỗ trợ phần giải thích ngữ cảnh; ví dụ và mẫu là đề xuất của chúng tôi. Cách hoạt động tùy sản phẩm. Đây không phải khuyến nghị của nhà cung cấp AI và pika không khôi phục trí nhớ mô hình.

- [Anthropic · Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

[AI nói “Xong rồi”. Sao vẫn không chạy? →](https://no-sleep-pika.online/guide/vi/ai-says-done-but-not-working/)

Hướng dẫn độc lập từ nhà phát triển no-sleep-pika.

[Hai AI cùng sửa tệp? Hãy tách thư mục làm việc. →](https://no-sleep-pika.online/guide/vi/parallel-ai-agents-git-worktree/)[Markdown](https://no-sleep-pika.online/guide/vi/why-ai-forgets-long-chats/index.md)
