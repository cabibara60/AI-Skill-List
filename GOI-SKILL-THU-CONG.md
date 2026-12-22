# Hướng dẫn gọi skill thủ công

[Danh mục và cách cài](README.md) · [Orca Loop](#orca-loop) · [Matt Pocock](#matt-pocock) · [Gọi theo bước](#gọi-theo-bước) · [UI và frontend](#ui-và-frontend) · [The Replica](#the-replica) · [Skill tự kích hoạt](#skill-tự-kích-hoạt)

Dán **một ví dụ** vào ô chat sau khi cài skill. Thay tên tệp, đường dẫn hoặc số ticket bằng dữ liệu của dự án. Nếu ví dụ nằm trong bảng, sao chép nội dung trong ô cuối.

- Trong [Codex CLI hoặc IDE](https://developers.openai.com/codex/skills/), gõ `$` để chọn skill hoặc mở `/skills` để kiểm tra tên. Ví dụ `$retro`.
- Trong [Claude Code](https://code.claude.com/docs/en/skills), skill cài trực tiếp thường có dạng `/tên-skill`. Plugin có thể thêm tên gói, như `/replica-skill:replica-test`. Dùng tên hiện trong menu của agent.
- **Cần gọi trực tiếp** khi quy tắc của skill yêu cầu hoặc agent tôn trọng `disable-model-invocation: true`. **Gọi theo bước** khi muốn chọn đúng thao tác hay đối tượng. **Tự kích hoạt** nghĩa là agent có thể chọn theo yêu cầu nếu đã cài và cho phép. Khả năng tự chọn tùy agent và cấu hình.

Các ví dụ bên dưới dùng Codex. Lệnh `npx`, `git` và các CLI trong [README](README.md) chạy ở terminal.

## Orca Loop

[`orca-loop`](skills/orca-loop/SKILL.md) chỉ chạy khi được yêu cầu trực tiếp trong Orca. Dùng `$orca-loop task <yêu cầu>` cho một việc cần worker triển khai, kiểm thử và review. `task` là mặc định, không tự commit hay push. Claude Code có thể dùng `/orca-loop task …` khi đã cài skill.

```text
$orca-loop task Giao worker sửa lỗi bộ lọc ngày mất giá trị khi tải lại trang. Chạy test hồi quy và báo kết quả review.
```

Dùng `$orca-loop batch <danh sách ticket>` khi muốn xử lý một lô ticket GitHub hoặc Linear theo thứ tự phụ thuộc. Chế độ này tạo commit riêng theo ticket và có bước báo cáo lên hệ thống quản lý công việc.

```text
$orca-loop batch #41 #42 Kiểm tra phụ thuộc rồi xử lý lần lượt hai ticket.
```

Chọn `--profile self`, `--profile codex` hoặc `--profile antigravity` nếu cần chỉ định cách review. `--commit` yêu cầu commit trong chế độ `task`. `--ship` cho phép push và mở PR. Chỉ thêm khi muốn thực hiện các thao tác đó.

## Matt Pocock

Các skill dưới đây có `disable-model-invocation: true` trong `SKILL.md` của [bộ Matt Pocock](https://github.com/mattpocock/skills/blob/main/.claude-plugin/plugin.json). Chỉ gọi mục đã cài. Trong Claude Code, khi cài trực tiếp, hai ví dụ tương ứng là `/setup-matt-pocock-skills` và `/retro`.

### Thiết lập và chốt yêu cầu

| Khi cần | Ví dụ gọi tay |
|---|---|
| Chọn đúng skill của bộ này | `$ask-matt Tôi đã có đặc tả nhưng chưa chia việc. Nên dùng skill nào tiếp theo?` |
| [Thiết lập một lần cho dự án](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md), gồm nơi lưu ticket, nhãn, glossary và quyết định kiến trúc | `$setup-matt-pocock-skills` |
| Hỏi sâu về một ý tưởng. `grill-me` gọi `grilling` | `$grill-me Hỏi tôi từng điểm còn mơ hồ trong kế hoạch đặt lịch định kỳ.` |
| Phỏng vấn và ghi lại thuật ngữ, quyết định. Cần `grilling` và `domain-modeling` | `$grill-with-docs Cùng tôi chốt khái niệm ca trực và quy tắc đổi ca.` |
| Lấy ý kiến từ người khác | `$to-questionnaire Soạn bảng câu hỏi cho kế toán về quy tắc làm tròn tiền hoàn.` |
| Lập bản đồ các quyết định cho việc kéo dài nhiều phiên | `$wayfinder Lập kế hoạch chuyển dữ liệu khách hàng sang hệ thống mới. Dùng subagent cho các bước tra cứu.` |
| [Ghi đặc tả](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) từ nội dung đã thống nhất | `$to-spec Viết đặc tả đổi ca từ các quyết định vừa chốt và đăng vào nơi quản lý công việc đã cấu hình.` |
| Chia đặc tả thành ticket có quan hệ phụ thuộc | `$to-tickets Chia đặc tả #41 thành các ticket có thể kiểm thử độc lập.` |

Kiểm tra nơi lưu trước khi gọi `wayfinder`, `to-spec` hoặc `to-tickets`. Các skill này có thể tạo mục trên hệ thống dùng chung hoặc ghi tệp cục bộ tùy cấu hình. Nếu chỉ muốn bản nháp trong chat, hãy yêu cầu tóm tắt mà chưa gọi bước đăng.

### Triển khai và tổng kết

| Khi cần | Ví dụ gọi tay |
|---|---|
| Phân loại issue hoặc PR, có thể cập nhật nhãn và bình luận | `$triage Phân loại issue #42 và xác định thông tin còn thiếu.` |
| Làm một ticket, kiểm thử, commit trên nhánh hiện tại và review | `$implement Triển khai ticket #42. Cho phép commit và dùng subagent để review theo quy trình.` |
| Giao các ticket của cả đặc tả cho subagent, hợp nhất trên nhánh tích hợp. Có thể mở PR và đóng ticket | `$implement-spec Dùng subagent triển khai đặc tả #41 theo các ticket liên quan.` |
| Xem cơ hội cải thiện kiến trúc qua báo cáo HTML | `$improve-codebase-architecture Dùng subagent khảo sát phần đặt lịch và đề xuất cách đơn giản hóa các module.` |
| Học qua ví dụ trong dự án | `$teach Hướng dẫn tôi cách viết test cho quy tắc đổi ca.` |
| Yêu cầu giải thích lại câu trả lời vừa rồi bằng tiếng Anh đơn giản | `$wait-what` |
| Bàn giao bối cảnh sang phiên mới | `$handoff Phiên kế tiếp sẽ kiểm chứng luồng đổi ca trên điện thoại.` |
| [Nhìn lại phiên làm việc](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) và đề xuất cải tiến hướng dẫn hoặc kiểm tra tự động | `$retro Nhìn lại phiên này và đề xuất cách phát hiện lỗi ngày tháng sớm hơn.` |

## Gọi theo bước

Những skill này có thể được agent chọn theo ngữ cảnh. Gọi đích danh để kiểm soát thao tác, đường dẫn hoặc phạm vi. Với worker và subagent, hãy nói rõ việc muốn giao trong yêu cầu hiện tại.

### Thực hiện kế hoạch

| Khi cần | Ví dụ gọi tay |
|---|---|
| Agent chính tự thực hiện [kế hoạch đã duyệt](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md) | `$executing-plans Tự triển khai kế hoạch đã chốt, kiểm thử từng bước. Không giao việc cho agent khác.` |
| [Giao từng việc độc lập](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md) và review từng kết quả | `$subagent-driven-development Giao từng việc trong kế hoạch cho subagent và review sau mỗi việc.` |
| [Review theo chuẩn dự án và đặc tả](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) bằng hai subagent | `$code-review Dùng hai subagent review thay đổi từ origin/main theo quy chuẩn dự án và đặc tả #41.` |

### Nén tệp và biên tập văn bản

[`caveman-compress`](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman-compress/SKILL.md) cần đường dẫn tệp. Lệnh gửi nội dung cho nhà cung cấp mô hình đã cấu hình, ghi đè tệp và giữ bản sao lưu bên ngoài dự án. Chỉ dùng với tệp được phép gửi. Trong Claude Code, dùng `/caveman-compress ./TODO.md`.

```text
$caveman-compress ./TODO.md
```

Để biên tập văn phong mà vẫn giữ dữ kiện, dùng [Humanizer](https://github.com/blader/humanizer).

```text
$humanizer Viết lại phần giới thiệu trong README.md cho tự nhiên, giữ nguyên tên lệnh và số liệu. Cho tôi xem bản nháp.
```

### Graphify

Khi đã có `graphify-out/graph.json`, agent có thể tra đồ thị sẵn có. Dùng [Graphify](https://github.com/Graphify-Labs/graphify) để chủ động tạo hoặc cập nhật. Chạy từ thư mục ứng dụng cần phân tích, nhất là trong monorepo.

| Khi cần | Ví dụ gọi tay |
|---|---|
| Tạo đồ thị cho thư mục hiện tại, tương ứng `/graphify .` trong Claude Code | `$graphify .` |
| Cập nhật phần thay đổi trong thư mục đã phân tích | `$graphify ./docs --update` |
| Tra quan hệ giữa hai thành phần | `$graphify path "OrderService" "PaymentGateway"` |

### Agent Memory

Cần kết nối [Agent Memory qua MCP](README.md#agent-memory-dịch-vụ-mcp-và-skills). [`memory-discipline`](https://github.com/rohitg00/agentmemory/blob/main/plugin/skills/memory-discipline/SKILL.md) là hướng dẫn nền có `user-invocable: false`. Chọn thao tác cụ thể bên dưới.

| Khi cần | Ví dụ gọi tay |
|---|---|
| Đọc lại quyết định | `$recall Quy tắc phân trang danh sách đơn hàng của dự án này` |
| Lưu quyết định đã thống nhất | `$remember Dự án này dùng con trỏ cho danh sách đơn hàng, sắp theo ngày tạo và ID.` |
| [Quên một ghi chú](https://github.com/rohitg00/agentmemory/blob/main/plugin/skills/forget/SKILL.md). Kiểm tra đúng kho và xác nhận từng ID trước khi xóa | `$forget Tìm ghi chú cũ về phân trang theo số trang. Cho tôi xem ID và phạm vi trước khi xóa.` |

## UI và frontend

[Chọn và cài từng skill](README.md#ui-và-frontend). Các skill này có thể tự kích hoạt theo yêu cầu. Nếu muốn xác định rõ màn hình hoặc chỉ chạy một bước, dùng một trong các ví dụ sau.

| Khi cần | Ví dụ gọi tay |
|---|---|
| [A2UI](https://github.com/a2ui-project/a2ui/blob/main/skills/a2ui/SKILL.md) cho giao diện do agent tạo khi ứng dụng đang chạy | `$a2ui Thiết kế thẻ chọn giờ hẹn do agent gửi về, hiển thị bằng component có sẵn của ứng dụng.` |
| [Impeccable](https://github.com/pbakaus/impeccable#how-it-works) thiết lập ngữ cảnh sản phẩm một lần mỗi dự án, ghi `PRODUCT.md` | `$impeccable init` |
| Kiểm tra luồng web trên trình duyệt | `$webapp-testing Thử đặt lịch bằng dữ liệu thử nghiệm. Chụp và kiểm tra ảnh desktop, tablet, mobile.` |
| Rà giao diện và khả năng tiếp cận | `$web-design-guidelines Chỉ review biểu mẫu đặt lịch, kiểm tra nhãn, thứ tự focus và độ tương phản.` |
| Nhận xét UX trước khi chỉnh sửa | `$impeccable critique Luồng thanh toán trên điện thoại` |
| Kiểm tra chất lượng kỹ thuật | `$impeccable audit Form đăng ký` |
| Tinh chỉnh trước khi phát hành | `$impeccable polish Trang cài đặt tài khoản` |
| [Unslop](https://github.com/heydamir/unslop#use) rà dấu hiệu giao diện rập khuôn | `$unslop Rà trang tổng quan doanh thu. Đề xuất cách làm nổi bật số liệu chính, đợi tôi duyệt rồi mới sửa.` |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) tra tính năng trình duyệt | `$modern-web-guidance Kiểm tra có thể dùng dialog gốc cho hộp xác nhận này không.` |
| [Anatomy](https://github.com/wheresryan22/anatomy) minh họa cơ chế bằng SVG tương tác | `$anatomy Vẽ đồng hồ đo áp suất đẳng cự, cho người đọc kéo thanh trượt để xem kim thay đổi.` |
| [Pixelcore](https://github.com/xikhar/pixelcore#how-to-use) tạo hình pixel art | `$pixelcore Vẽ màn hình kho vật phẩm 320×180 theo phong cách pixel art, nền tối, vật phẩm đã chọn có viền sáng.` |

Trong Claude Code có thể dùng `/impeccable init`, `/impeccable critique checkout`, `/unslop` hoặc `/anatomy`. Các từ `init`, `critique`, `audit` và `polish` là lệnh con của Impeccable. Với Pixelcore, tác giả hướng dẫn mô tả hình bằng lời. `$pixelcore` là cách chọn skill theo tên trong Codex.

### Cài Unslop trong Codex

Nếu Codex có `skill-installer`, có thể dùng [lệnh cài do tác giả hướng dẫn](https://github.com/heydamir/unslop#install) thay cho dòng Skills CLI trong README. Chỉ dùng khi chưa cài Unslop. Sau khi cài, dùng `$unslop` để rà màn hình.

```text
$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop
```

### The Replica

[Bộ 11 skill](https://github.com/Jakeschincariol/replica-skill#the-eleven) chia sẻ dữ liệu trong thư mục `replica/`. Chọn bước đã có đủ đầu vào, chẳng hạn ảnh chụp cho bước thiết kế hoặc bản chạy thử cho bước kiểm thử. Dùng tài liệu, ảnh và tài khoản bạn được phép sử dụng, tự tạo nội dung và nhận diện riêng.

Trong Claude Code, dùng `/replica-test` khi cài trực tiếp hoặc `/replica-skill:replica-test` khi cài plugin. Các ví dụ Codex giả định đã cài từng skill theo đúng tên.

| Khi cần | Ví dụ gọi tay |
|---|---|
| Khảo sát luồng và màn hình | `$replica-recon Lập bản đồ luồng đặt lịch từ bộ ảnh chụp đính kèm.` |
| Chọn kiến trúc | `$replica-architect Dựa vào bản khảo sát để đề xuất schema và API giữ chỗ.` |
| Thiết kế giao diện | `$replica-design Từ ảnh và bản khảo sát, lập bộ màu, cỡ chữ và trạng thái nút chọn giờ với bộ nhận diện riêng.` |
| Dựng màn hình | `$replica-build Dựng màn hình chọn giờ bằng dữ liệu mẫu, gồm trạng thái hết chỗ.` |
| Nối backend | `$replica-backend Kết nối API giữ chỗ với cơ sở dữ liệu thử nghiệm.` |
| Kiểm thử | `$replica-test Kiểm tra luồng đăng nhập và đặt lịch bằng tài khoản thử nghiệm.` |
| Đối chiếu mức độ hoàn thiện | `$replica-diff So với danh sách tính năng đã khảo sát, luồng đặt lịch còn thiếu gì?` |
| Tìm cơ hội cải tiến | `$replica-entrepreneur Tổng hợp các bất tiện khi đổi lịch từ đánh giá công khai.` |
| Xây dựng thương hiệu riêng | `$replica-brand Đề xuất tên và bảng màu riêng cho ứng dụng đặt lịch.` |
| Chuẩn bị nội dung ra mắt | `$replica-launch Soạn bản nháp trang giới thiệu và bảng giá.` |
| Kiểm tra trước khi triển khai | `$replica-deploy Chỉ kiểm tra điều kiện triển khai và báo các mục còn thiếu. Chưa đưa ứng dụng lên mạng.` |

## Skill tự kích hoạt

Với dự án mới, xem [thiết kế tổng thể trước khi dựng khung](skills/project-coding-workflow/SKILL.md#thiết-kế-tổng-thể-trước-khi-dựng-khung). Nếu `DESIGN.md` đã dành cho giao diện, giữ nguyên tệp đó và liên kết từ tài liệu kiến trúc. `PRODUCT.md` của Impeccable ghi bối cảnh sản phẩm.

Với các skill còn lại trong danh mục, có thể mô tả kết quả cần đạt. Các ví dụ dưới đây dùng `$` để chọn rõ một skill nếu cần. Mỗi dòng trong ô ví dụ là một yêu cầu riêng.

| Công việc | Ví dụ chỉ định trong Codex |
|---|---|
| Quy trình và quy tắc nội bộ | `$project-coding-workflow Khảo sát thay đổi địa chỉ giao hàng.`<br>`$ducanh-code-rule Tách phần kiểm tra địa chỉ để dùng chung.` |
| Chốt thiết kế backend trước khi viết code | `$project-coding-workflow Đề xuất thiết kế dịch vụ đặt lịch trong DESIGN.md hoặc tài liệu hiện có. Dẫn nguồn hợp đồng API, nêu quyền và cách xử lý hai yêu cầu trùng giờ. Chờ tôi duyệt trước khi dựng khung.` |
| Sửa bug nhỏ | `$project-coding-workflow Bộ lọc mất ngày khi tải lại. Xác nhận và tái hiện trước khi sửa. Nếu chưa tái hiện được, báo trở ngại và hỏi tôi dữ liệu còn thiếu. Sau khi sửa, chạy lại cùng ca và test liên quan.` |
| Truy vấn, quyền truy cập và commit | `$sql-query-tuning Tìm nguyên nhân truy vấn danh sách đơn hàng chậm.`<br>`$security-audit Kiểm tra phân quyền đọc đơn hàng.`<br>`$conventional-commits Soạn thông điệp commit cho diff hiện tại.` |
| Làm rõ ý tưởng và thử nghiệm | `$brainstorming Đề xuất cách nhắc lịch hẹn.`<br>`$grilling Hỏi tôi về ngoại lệ khi đổi lịch.`<br>`$domain-modeling Thống nhất thuật ngữ ca và lịch hẹn.`<br>`$prototype Dựng bản thử bộ chọn giờ để so sánh hai cách nhập.` |
| Tìm lỗi, viết test và kiểm chứng | `$systematic-debugging Tái hiện lỗi lệch ngày hẹn.`<br>`$test-driven-development Viết test thất bại trước khi sửa lỗi.`<br>`$verification-before-completion Chạy lại kiểm tra và báo kết quả thực tế.` |
| [Ponytail](https://github.com/DietrichGebert/ponytail#commands) cho mức độ tinh gọn, review diff, rà cả repo hoặc thống kê nợ kỹ thuật | `$ponytail full`<br>`$ponytail-review Kiểm tra diff hiện tại.`<br>`$ponytail-audit Rà toàn bộ repo.`<br>`$ponytail-debt Liệt kê các chú thích shortcut còn tồn đọng.` |
| Viết ngắn gọn | `$caveman Tóm tắt nguyên nhân trong hai dòng.`<br>`$caveman-commit Soạn thông điệp commit ngắn cho diff này.` |
| Tìm skill và vẽ sơ đồ | `$find-skills Tìm skill kiểm tra độ tương phản, chưa cài.`<br>`$archify Vẽ sơ đồ luồng đặt lịch từ code.` |
| Kiểm tra ứng dụng desktop và tài liệu | `$agent-desktop Xem nút Lưu có khả dụng không.`<br>`$agent-desktop-windows Kiểm tra cấu hình điều khiển desktop trên Windows.`<br>`$docx Đọc các nhận xét trong đặc tả đính kèm.` |

Context7, Chrome DevTools MCP và Playwright MCP là công cụ kết nối riêng. Trong danh mục này, ECC là nguồn mẫu tham khảo. Kiểm tra công cụ hoặc skill thực sự đã cài trước khi dùng một tên lệnh.
