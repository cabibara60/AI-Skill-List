# AI-Skill-List

**Chọn skill theo công việc, không cài cả danh mục.** Hướng dẫn này thay thế cách cài hàng loạt vào thư mục chung. Nếu máy đã cài theo cách cũ, [kiểm kê trước](#máy-đã-cài-theo-cách-cũ).

[Tra nguồn và lệnh cài](DANH-MUC.md) · [Chọn skill và xem ví dụ gọi trong chat](GOI-SKILL-THU-CONG.md)

## Chọn nơi cài

| Nhu cầu | Cách chọn |
|---|---|
| Hằng ngày (Daily) | Dùng chung ở `~/.agents/skills/` cho các agent hỗ trợ. Chọn `humanizer`, `docx`, `find-skills` theo việc thường làm. Chỉ thêm `pdf` khi cần xử lý PDF. |
| Theo môi trường (Platform) | Kiểm tra máy chạy Windows hay Linux, có giao diện và có dùng Orca không. Giữ công cụ đi kèm phù hợp. Xem [ngoại lệ của Orca Loop](DANH-MUC.md#orca-loop) trước khi di chuyển. |
| Viết code | Đọc quy ước, tệp khai báo phụ thuộc và mã nguồn của dự án. Chọn theo công nghệ và phần việc, cài vào `<dự án>/.agents/skills/` cho Codex. Dự án chỉ có API có thể bỏ qua nhóm giao diện. |
| Riêng từng bot | Để trong `skills/` của chính bot. Không đồng bộ sang thư mục chung hoặc dự án. |

## Máy mới

1. Xác định agent và những thư mục nó đọc. Kiểm tra skill có sẵn, kể cả bản đi kèm nền tảng.
2. Tra [danh mục](DANH-MUC.md), đọc `SKILL.md` và kiểm tra phụ thuộc. Chỉ cài mục còn thiếu đã được chọn. Với Skills CLI, chạy ở gốc dự án đích và bỏ `-g` cho skill dự án. `-g` là phạm vi người dùng.
3. [Kiểm tra lại](#kiểm-tra-lại) trong phiên mới. Clone hay `git pull` ở repo này không tự cài skill. Nếu có liên kết trỏ thẳng vào bản clone, cập nhật nguồn cũng thay đổi nội dung agent đọc.

## Máy đã cài theo cách cũ

1. **Kiểm kê trước khi ghi.** So sánh thư mục chung, từng agent, bot và dự án. Ghi tên trong `SKILL.md`, đường dẫn thật, liên kết (symlink hoặc junction), nguồn, phiên bản hoặc commit ghim, tệp khóa, chỉnh sửa riêng và nơi đang dùng.
2. Sao lưu các mục sắp đổi và tệp khóa ra ngoài mọi thư mục agent quét. Lưu cả đích liên kết và cách khôi phục đường dẫn cũ. Kiểm tra bản sao trước khi chuyển.
3. Giữ nguyên các bản đang dùng, phụ thuộc và tùy chỉnh. Chưa rõ nguồn, bản ghim hay ai đang dùng thì để nguyên và báo lại. Với skill code, đặt đúng bản cùng các tệp đi kèm vào từng dự án cần dùng. Kiểm tra agent đọc được bản đó mà không phụ thuộc vào thư mục sắp chuyển.
4. Chỉ chuyển phần dư đã xác nhận ra ngoài thư mục agent quét. Ghi lại nơi đi và nơi đến. Giữ nguyên đích của liên kết còn dùng. Không ghi đè bản tùy chỉnh hay dọn theo số lượng. Nếu mất skill, khôi phục tệp, liên kết và tệp khóa theo bản kiểm kê.

## Kiểm tra lại

Mở phiên mới trong và ngoài dự án. Kiểm tra đường dẫn của từng skill. Skill dự án chỉ nên hiện trong dự án đó. Thử một yêu cầu chỉ đọc và rà liên kết hỏng. Đối chiếu lại danh sách với kế hoạch. Nếu chạy lại với cùng nhu cầu, bỏ qua các mục đã đúng để tránh tạo bản trùng, đổi bản ghim hay di chuyển thêm. Báo mục đã giữ, đã đổi, còn thiếu và nơi khôi phục.
