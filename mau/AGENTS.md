## Skill của dự án

Đọc hướng dẫn ở thư mục đang làm trước khi chọn skill. Quy tắc và bản ghim riêng của dự án được ưu tiên hơn mặc định trong AI-Skill-List. Khi trùng tên, đối chiếu đường dẫn và phiên bản. Nếu không xác định được bản phù hợp, báo phần bị ảnh hưởng trước khi tiếp tục bước đó.

### Chọn theo yêu cầu

- Người dùng chỉ cần mô tả việc. Chọn bước đang làm, mở đúng `SKILL.md` và tệp cần thiết. Nếu chỉ hỏi, rà soát hoặc xin phương án thì giữ chế độ chỉ đọc. Với việc nhỏ, làm trực tiếp.
- Khi nhận worktree mới, sau đồng bộ hoặc khi nghi thiếu skill, kiểm tra tệp, phiên và công cụ riêng. Nếu đã cấu hình biến `AI_SKILL_LIST` trỏ đến bản clone tin cậy, chạy từ thư mục ứng dụng bằng `python3 -B "$AI_SKILL_LIST/scripts/skill-check.py" --project .` hoặc PowerShell `py -3 -B "$env:AI_SKILL_LIST/scripts/skill-check.py" --project .`. Thêm `--portable` khi cần tái sử dụng trên máy khác. Không có script thì kiểm tra trực tiếp. Chỉ kết luận cho bước đã thử.
- Khi dùng Superpowers cho việc nhiều bước, chốt thiết kế bằng `brainstorming`, lập kế hoạch bằng `writing-plans`. Khi được giao triển khai theo kế hoạch, tự làm bằng `executing-plans`. Chỉ dùng `subagent-driven-development` khi đã được phép giao việc. Không tự gọi `orca-loop`, kể cả khi thiếu công cụ khác.
- Khi sửa lỗi, dùng `systematic-debugging` và tái hiện trước. Khi viết code, áp dụng `ducanh-code-rule` và `ponytail`. Thay truy vấn thì thêm `sql-query-tuning`. Khi rà thay đổi và bàn giao, dùng `ponytail-review`, `security-audit` và `verification-before-completion` trong phạm vi liên quan.
- Khi đề xuất hay sửa UI, xem `impeccable`, `a2ui` và mẫu hiện có. Chỉ tích hợp A2UI cho UI do agent tạo lúc chạy. Với Android, kiểm tra trên thiết bị, dùng `android-profiler` khi phân tích Perfetto. Với web, dùng `webapp-testing` và `web-design-guidelines`.
- Bàn giao ngắn gọn bằng kết quả thực tế. Chỉ nêu skill đã áp dụng kèm quyết định hoặc phép thử, phần chưa kiểm chứng và cách thay thế nếu có. Thiếu mục tùy chọn không cản trở việc độc lập. Tôn trọng điều kiện gọi tay của từng skill.

### Bản dự án chọn

| Skill | Nguồn và bản yêu cầu | Phạm vi | Khi dùng |
|---|---|---|---|
| `ducanh-code-rule` | `cabibara60/AI-Skill-List`, cây `skills/ducanh-code-rule` tại `df70b4f95a03` | Dự án, lấy từ thư viện máy | Trước khi viết, sửa hoặc tách mã. Ưu tiên cách tổ chức module hiện có |
| `project-coding-workflow` | `cabibara60/AI-Skill-List`, cây `skills/project-coding-workflow` tại `50b78a336359` | Dự án | Khi lập kế hoạch và triển khai. Với lỗi, tái hiện trước rồi chạy lại đúng ca |
| `orca-loop` | `cabibara60/AI-Skill-List`, cây `skills/orca-loop` tại `df83772d12c4` | Máy có Orca, chỉ gọi tay | Khi người dùng gọi đích danh. Worker và reviewer tự kiểm tra tại worktree của mình |
| `graphify` | `Graphify-Labs/graphify`, skill và CLI `graphifyy 0.9.133` | Dùng chung | Khi có đồ thị của ứng dụng, tra trước lúc tìm rộng. Không tự tạo lại đồ thị hay cài hook |
| `agent-desktop` | `vercel-labs/agent-desktop` v1.4.1 | Máy có giao diện, kèm hướng dẫn đúng hệ điều hành | Khi người dùng yêu cầu thao tác ứng dụng. Kiểm tra quyền và giới hạn trước khi thao tác |
| `impeccable` | `pbakaus/impeccable`, `4.13.21` tại `baf94cc174f0`, engine `0.1.56` | Bản ghim trong `.agents/skills/impeccable/` | Khi thiết kế hoặc rà giao diện. Giữ quy ước giao diện của dự án |
| `setup-matt-pocock-skills` | `mattpocock/skills` tại `688f28b1fffc` | Thư viện, chỉ gọi tay | Chỉ khi người dùng yêu cầu thiết lập nơi lưu ticket, nhãn và thuật ngữ |

Kiểm tra những mục liên quan trong phiên mới. Phân biệt skill sẵn dùng, chỉ có trong thư viện và chưa cài. Ghi riêng bản lệch, phụ thuộc thiếu và bước chưa thử. Không tự cài, bật, đổi phiên bản, gửi dữ liệu hoặc chạy tác vụ có tác dụng phụ để kiểm tra.

Với bản tùy chỉnh, ghi thay đổi và cách kiểm chứng bên cạnh bản nguồn. Khi nâng cấp, đối chiếu phần sửa riêng trước khi đề xuất thay thế.
