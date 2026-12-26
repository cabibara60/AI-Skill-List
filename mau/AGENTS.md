## Skill của dự án

Đọc hướng dẫn ở thư mục đang làm trước khi chọn skill. Quy tắc và bản ghim riêng của dự án được ưu tiên hơn mặc định trong AI-Skill-List. Khi trùng tên, đối chiếu đường dẫn và phiên bản. Nếu không xác định được bản phù hợp, báo phần bị ảnh hưởng trước khi tiếp tục bước đó.

| Skill | Nguồn và bản yêu cầu | Phạm vi | Khi dùng |
|---|---|---|---|
| `ducanh-code-rule` | `cabibara60/AI-Skill-List`, cây `skills/ducanh-code-rule` tại `df70b4f95a03` | Dự án, lấy từ thư viện máy | Trước khi viết, sửa hoặc tách mã. Ưu tiên cách tổ chức module hiện có |
| `project-coding-workflow` | `cabibara60/AI-Skill-List`, cây `skills/project-coding-workflow` tại `29a202599414` | Dự án | Khi lập kế hoạch và triển khai. Với lỗi, tái hiện trước rồi chạy lại đúng ca |
| `graphify` | `Graphify-Labs/graphify`, skill và CLI `graphifyy 0.9.133` | Dùng chung | Khi có đồ thị của ứng dụng, tra trước lúc tìm rộng. Không tự tạo lại đồ thị hay cài hook |
| `agent-desktop` | `vercel-labs/agent-desktop` v1.4.1 | Máy có giao diện, kèm hướng dẫn đúng hệ điều hành | Khi người dùng yêu cầu thao tác ứng dụng. Kiểm tra quyền và giới hạn trước khi thao tác |
| `impeccable` | `pbakaus/impeccable`, `4.13.21` tại `baf94cc174f0`, engine `0.1.56` | Bản ghim trong `.agents/skills/impeccable/` | Khi thiết kế hoặc rà giao diện. Giữ quy ước giao diện của dự án |
| `setup-matt-pocock-skills` | `mattpocock/skills` tại `688f28b1fffc` | Thư viện, chỉ gọi tay | Chỉ khi người dùng yêu cầu thiết lập nơi lưu ticket, nhãn và thuật ngữ |

Kiểm tra những mục liên quan trong phiên mới. Phân biệt skill sẵn dùng, chỉ có trong thư viện và chưa cài. Ghi riêng bản lệch, phụ thuộc thiếu và bước chưa thử. Không tự cài, bật, đổi phiên bản, gửi dữ liệu hoặc chạy tác vụ có tác dụng phụ để kiểm tra.

Với bản tùy chỉnh, ghi thay đổi và cách kiểm chứng bên cạnh bản nguồn. Khi nâng cấp, đối chiếu phần sửa riêng trước khi đề xuất thay thế.
