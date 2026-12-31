# Chọn và gọi skill trong chat

Bạn có thể nói thẳng việc cần làm, chẳng hạn “Bộ lọc mất ngày khi tải lại trang. Tìm nguyên nhân giúp tôi, khoan sửa code.” Nếu agent nhận đúng skill và cho phép tự chọn, bạn không cần nhớ tên.

Muốn chỉ định một skill, chọn một ví dụ rồi thay tên tệp, màn hình hoặc số ticket. Gõ `$` hoặc mở `/skills` trong [Codex CLI và IDE](https://developers.openai.com/codex/skills/). Trong [Claude Code](https://code.claude.com/docs/en/skills), dùng `/tên-skill` hoặc tên kèm plugin trong menu. Nếu không thấy tên, kiểm tra [phạm vi cài](README.md) và [nguồn](DANH-MUC.md) trước khi cài thêm.

| Bạn muốn làm gì? | Bắt đầu ở đâu? |
|---|---|
| Sửa câu chữ, đọc Word, lấy bảng từ PDF | [Văn bản và tệp](#văn-bản-và-tệp) |
| Bàn ý tưởng, tìm lỗi, sửa code hay soạn commit | [Làm việc với code](#làm-việc-với-code) |
| Chọn ai thực hiện kế hoạch | [Gọi theo bước](#gọi-theo-bước) hoặc [giao worker Orca](#orca-loop) |
| Chốt yêu cầu, tạo ticket, bàn giao phiên | [Matt Pocock](#matt-pocock) |
| Tìm nơi xử lý một chức năng hoặc quyết định cũ | [Graphify](#graphify) hoặc [Agent Memory](#agent-memory) |
| So sánh hai gói phát hành của DA-NAS | [REA](#rea-cho-da-nas) |
| Rà màn hình, thử luồng, vẽ hình | [UI và frontend](#ui-và-frontend) hoặc [The Replica](#the-replica) |
| Tìm skill, tra API hoặc thao tác trên máy | [Công cụ khác](#công-cụ-khác) |

Các ví dụ dùng Codex khi phiên hiện tại đã nhận đúng skill. Gửi từng yêu cầu trong chat. Lệnh `git`, `npx` và các lệnh cài trong [danh mục](DANH-MUC.md) chạy ở terminal.

## Khi chưa biết tên skill

- “Soát bộ skill của ứng dụng này, cả tệp còn thiếu nếu clone sang máy khác. Chưa cài gì.” Đối chiếu [theo công việc](KIEM-TRA.md#chọn-theo-công-việc), tệp, phiên hiện tại và công cụ. Nêu riêng thiếu bắt buộc và tùy chọn.
- “Đề xuất hai phương án sửa giao diện APK. Chưa viết code.” Dùng hướng dẫn thiết kế và quy ước Android. Dừng ở phương án.
- “Tự triển khai theo kế hoạch đã duyệt. Chạy lại ca lỗi rồi báo bằng chứng.” Kiểm tra nhánh tự triển khai trong [bộ kế hoạch](KIEM-TRA.md#kế-hoạch-và-phụ-thuộc).

Gọi theo đường dẫn hay tên bộ không cấp quyền cài đặt, giao việc, commit, push hay kích hoạt skill chỉ gọi tay.

## Gọi từ thư viện

Nếu tên không có trong menu, [kiểm tra thư viện và phạm vi](DONG-BO.md#kiểm-tra-trong-dự-án) trước. Khi agent có quyền đọc thư viện, chỉ rõ đường dẫn đến bản đã chọn trong chat. Ví dụ dưới đây dùng vị trí mẫu của Linux. Trên macOS hoặc Windows, thay bằng [đường dẫn trên máy đó](DONG-BO.md#chuẩn-bị-thư-viện). Không đưa đường dẫn riêng vào tài liệu dự án.

```text
Đọc ~/.local/share/ai-skill-list/catalog/skills/ducanh-code-rule/SKILL.md và dùng quy tắc đó để rà phần thay đổi hiện tại. Ưu tiên quy ước của dự án. Chỉ nhận xét, chưa sửa hoặc cài gì.
```

Đọc tài liệu theo đường dẫn chỉ áp dụng cho yêu cầu đó. Các lệnh `$tên-skill` hay `/tên-skill` cần agent đã nhận skill. Nếu phải dùng thường xuyên trong một dự án, [bật riêng mục đó](DONG-BO.md#bật-một-skill-cho-một-dự-án). Nếu thiếu bản yêu cầu, nêu phần thiếu và bước chưa kiểm chứng. Tôn trọng giới hạn gọi tay kể cả khi skill có trong menu.

## Văn bản và tệp

Muốn sửa câu chữ, chọn [Humanizer](https://github.com/blader/humanizer). Nếu chỉ cần xem đề xuất, nói rõ muốn nhận bản nháp.

```text
$humanizer Viết lại phần giới thiệu trong README.md cho tự nhiên, giữ nguyên tên lệnh và số liệu. Cho tôi xem bản nháp.
```

| Bạn cần | Ví dụ |
|---|---|
| Đọc nhận xét trong Word | `$docx Tóm tắt các nhận xét chưa xử lý trong đặc tả. Ghi rõ từng nhận xét nằm ở mục nào.` |
| Lấy bảng từ PDF | `$pdf Trích bảng chi phí ở trang 4 và giữ nguyên đơn vị tiền.` |
| Câu trả lời ngắn | `$caveman Tóm tắt nguyên nhân lỗi trong hai dòng.` |
| Thông điệp commit ngắn | `$caveman-commit Viết một dòng cho phần vừa sửa, chưa commit.` |

[`caveman-compress`](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman-compress/SKILL.md) gửi nội dung tệp đến nhà cung cấp mô hình đã cấu hình, ghi đè bản gốc và giữ bản sao ngoài dự án. Chỉ dùng với tệp được phép gửi và sửa. Trong Claude Code, dùng `/caveman-compress ./TODO.md`.

```text
$caveman-compress ./TODO.md
```

## Làm việc với code

Hỏi về lỗi thì nói rõ muốn tìm nguyên nhân hay sửa luôn. Khi [rà đặc tả](skills/project-coding-workflow/SKILL.md#phạm-vi-và-bằng-chứng), yêu cầu dẫn từng ô Excel hoặc mục Word. Gửi bản gốc để agent phân biệt nội dung còn hiệu lực với phần đã gạch bỏ, kể cả nhận xét, Track Changes và chú giải màu.

| Bạn cần | Ví dụ |
|---|---|
| So sánh hướng làm | `$brainstorming Khách hay quên lịch. Có cách nào nhắc mà không gửi quá nhiều thông báo?` |
| Làm rõ ngoại lệ | `$grilling Hỏi tôi từng câu về việc đổi lịch sát giờ.` |
| Thống nhất thuật ngữ | `$domain-modeling Trong dự án này, ca trực và lịch hẹn khác nhau thế nào?` |
| Thử ý tưởng | `$prototype Dựng bản thử để so sánh hai cách chọn giờ.` |
| Tìm lỗi | `$systematic-debugging Vì sao tải lại trang thì ngày đã chọn biến mất? Chỉ chẩn đoán trước.` |
| Sửa lỗi, kể cả lỗi nhỏ | `$project-coding-workflow Tái hiện lỗi mất ngày rồi sửa và chạy lại cùng ca. Nếu chưa tái hiện được, báo tôi cần thêm dữ liệu gì.` |
| Viết test trước | `$test-driven-development Viết test cho ca trùng giờ. Cho tôi xem test thất bại trước khi sửa.` |
| Tách phần dùng chung | `$ducanh-code-rule Hai màn hình đang kiểm tra giờ hẹn giống nhau. Tách phần đó theo cách dự án đang dùng.` |
| Tìm truy vấn chậm | `$sql-query-tuning Xem danh sách lịch hẹn đang gọi bao nhiêu truy vấn và có cần thêm chỉ mục không.` |
| Tìm nguyên nhân giật hình trên Android | `$android-profiler Ứng dụng bị giật khi cuộn danh sách lịch hẹn. Phân tích bản ghi Perfetto cuon-lich.perfetto-trace. Trong các khung hình bị trễ, luồng chính đang dùng CPU hay phải chờ? Chưa sửa code.` |
| Rà thay đổi về quyền | `$security-audit Đối chiếu quy tắc xem lịch với phần kiểm tra quyền vừa sửa.` |
| Kiểm chứng | `$verification-before-completion Chạy lại các test liên quan và ghi rõ ca nào chưa chạy được.` |
| Soạn commit | `$conventional-commits Viết thông điệp cho phần đã stage. Chưa tạo commit.` |

Với dự án mới, chốt [thiết kế tổng thể](skills/project-coding-workflow/SKILL.md#thiết-kế-tổng-thể-trước-khi-dựng-khung) trước khi dựng khung. Nếu `DESIGN.md` đã mô tả giao diện, liên kết đến nó từ tài liệu kiến trúc và giữ nguyên nội dung.

```text
$project-coding-workflow Đề xuất thiết kế dịch vụ đặt lịch trong tài liệu hiện có. Nêu cách xử lý khi hai người chọn cùng giờ. Chờ tôi duyệt trước khi viết code.
```

Với [Ponytail](https://github.com/DietrichGebert/ponytail#commands), dùng `$ponytail full` để chọn mức áp dụng. Gọi `$ponytail-review Kiểm tra diff hiện tại.` cho thay đổi vừa làm, `$ponytail-audit Rà toàn bộ repo.` khi cần xem rộng hơn, hoặc `$ponytail-debt Liệt kê các chú thích shortcut còn tồn đọng.`

## Gọi theo bước

Nếu muốn tự làm để học, chỉ cần nhắn “Hướng dẫn tôi từng bước. Đợi tôi làm xong rồi mới tiếp.” Khi giao việc, nói rõ ai sẽ triển khai và ai sẽ kiểm tra.

| Cách làm | Ví dụ |
|---|---|
| [Lập kế hoạch](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md) | `$writing-plans Lập kế hoạch theo thiết kế đã duyệt, kèm cách kiểm tra từng bước. Chưa triển khai.` |
| [Agent chính triển khai](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md) | `$executing-plans Tự làm từng bước trong kế hoạch đã duyệt và kiểm thử sau mỗi bước. Không giao phần triển khai cho agent khác.` |
| [Chia việc cho subagent](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md) | `$subagent-driven-development Giao từng việc độc lập trong kế hoạch cho subagent và review sau mỗi việc.` |
| [Chỉ review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) | `$code-review Dùng hai subagent so phần thay đổi từ origin/main với quy chuẩn dự án và đặc tả #41.` |

## Orca Loop

[`orca-loop`](skills/orca-loop/SKILL.md) chỉ chạy khi bạn gọi trực tiếp trong Orca. Một việc dùng `task`. Theo mặc định, worker triển khai, sau đó agent điều phối kiểm tra kết quả và review. Chế độ này không tự commit hay push. Trong Claude Code, có thể gọi `/orca-loop task …` nếu đã cài.

```text
$orca-loop task Giao worker sửa lỗi bộ lọc ngày mất giá trị khi tải lại trang. Chạy test hồi quy và báo kết quả review.
```

Một lô ticket GitHub hoặc Linear dùng `batch`. Orca xử lý theo thứ tự phụ thuộc, tạo commit riêng cho từng ticket và đăng báo cáo lên hệ thống quản lý công việc. Mặc định các nhánh nối tiếp nhau, chưa push.

```text
$orca-loop batch #41 #42 Kiểm tra phụ thuộc rồi xử lý lần lượt hai ticket.
```

`--profile self` để agent điều phối tự lập kế hoạch và review. Chọn `--profile codex` hoặc `--profile antigravity` nếu muốn tách vai trò. Trong `task`, thêm `--commit` để tạo commit. Chỉ dùng `--ship` khi muốn push và mở PR. Với `batch --ship`, mỗi ticket dùng nhánh riêng từ `origin/main`.

## Matt Pocock

Các skill trong hai bảng đầu của [bộ Matt Pocock](https://github.com/mattpocock/skills/blob/main/.claude-plugin/plugin.json) có `disable-model-invocation: true`. Với agent hỗ trợ cờ này, bạn cần gọi đích danh. Trong Claude Code, ví dụ `/setup-matt-pocock-skills` hoặc `/retro` khi cài trực tiếp. Có tên trong `AGENTS.md` chưa phải yêu cầu chạy thiết lập. Nếu chỉ muốn xem trước, chỉ định [tệp trong thư viện](DONG-BO.md#chuẩn-bị-thư-viện) và yêu cầu liệt kê tệp dự kiến sửa.

### Từ ý tưởng đến ticket

Kiểm tra trước dự án lưu ticket ở đâu. `wayfinder`, `to-spec` và `to-tickets` có thể ghi tệp hoặc đăng lên hệ thống dùng chung. Nếu chỉ muốn xem bản nháp, nhắn “Tóm tắt các quyết định ở đây, chưa tạo ticket.”

| Bạn cần | Ví dụ |
|---|---|
| Chọn bước tiếp theo | `$ask-matt Tôi đã có đặc tả nhưng chưa chia việc. Nên dùng skill nào tiếp theo?` |
| [Thiết lập dự án](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md) lần đầu | `$setup-matt-pocock-skills` |
| Hỏi sâu bằng `grilling` | `$grill-me Hỏi tôi lần lượt những điểm còn mơ hồ trong kế hoạch đặt lịch định kỳ.` |
| Ghi thuật ngữ và quyết định, cần `grilling` và `domain-modeling` | `$grill-with-docs Cùng tôi chốt khái niệm ca trực và ghi lại quy tắc đổi ca.` |
| Hỏi người khác | `$to-questionnaire Soạn câu hỏi cho kế toán về cách làm tròn tiền hoàn.` |
| Lập kế hoạch qua nhiều phiên | `$wayfinder Lập bản đồ các quyết định khi chuyển dữ liệu sang hệ thống mới. Dùng subagent để tra cứu.` |
| [Đăng đặc tả](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) | `$to-spec Viết đặc tả đổi ca từ những điểm vừa chốt và đăng vào nơi dự án lưu ticket.` |
| Chia việc | `$to-tickets Chia đặc tả #41 thành các ticket có thể kiểm thử riêng. Ghi rõ việc nào phải làm trước.` |

### Triển khai và bàn giao

| Bạn cần | Ví dụ |
|---|---|
| Phân loại issue hoặc PR, có thể thay nhãn và bình luận | `$triage Phân loại issue #42 và xác định thông tin còn thiếu.` |
| Làm một ticket và commit trên nhánh hiện tại | `$implement Triển khai ticket #42, chạy test, commit và dùng subagent để review.` |
| Làm cả đặc tả trên nhánh tích hợp, có thể tạo PR và đóng ticket | `$implement-spec Dùng subagent triển khai các ticket của đặc tả #41.` |
| Xem đề xuất kiến trúc bằng HTML | `$improve-codebase-architecture Dùng subagent xem phần đặt lịch. Có thể đơn giản hóa module nào?` |
| Học qua ví dụ | `$teach Hướng dẫn tôi viết test cho quy tắc đổi ca.` |
| Nghe lại bằng tiếng Anh đơn giản | `$wait-what` |
| Chuyển sang phiên mới | `$handoff Ghi lại phần đã xong để phiên sau kiểm tra luồng đổi ca trên điện thoại.` |
| [Nhìn lại phiên làm việc](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) | `$retro Lần sau làm sao phát hiện lỗi ngày tháng sớm hơn?` |

Những skill khác trong manifest có thể được chọn theo ngữ cảnh. Đã có ví dụ cho `grilling`, `domain-modeling`, `prototype` và `code-review` ở trên.

| Bạn cần | Ví dụ |
|---|---|
| Chẩn đoán lỗi khó lặp lại | `$diagnosing-bugs Tìm nguyên nhân khiến lịch tải chậm từ bản phát hành trước.` |
| Viết test theo từng thay đổi | `$tdd Bắt đầu với trường hợp hai người đặt cùng giờ.` |
| Chọn cách chia module | `$codebase-design Nên đặt quy tắc giữ chỗ ở đâu để cả web và ứng dụng dùng chung?` |
| Tra nguồn và lưu kết quả | `$research Tra tài liệu gốc về múi giờ và lưu kết quả vào tệp Markdown trong dự án.` |
| Soạn nội dung PR | `$pr Viết phần mô tả từ diff và kết quả test, chưa mở PR.` |
| Hướng dẫn thao tác cần người thực hiện | `$wizard Tạo hướng dẫn Bash tương tác cho các bước tôi phải tự làm khi chuyển môi trường.` |
| Viết hướng dẫn cho agent | `$writing-for-agents Rút gọn phần chạy test trong AGENTS.md, giữ nguyên lệnh.` |

## Graphify

Đã có `graphify-out/graph.json` thì hỏi thẳng “Từ lúc chọn giờ đến khi lưu lịch, dữ liệu đi qua những bước nào?” Để tạo hoặc cập nhật đồ thị, mở đúng thư mục ứng dụng, nhất là khi một repo chứa nhiều ứng dụng. Xem [cách chọn đồ thị](DANH-MUC.md#graphify).

| Khi cần | Ví dụ gọi tay |
|---|---|
| Tạo đồ thị cho thư mục hiện tại, tương ứng `/graphify .` trong Claude Code | `$graphify .` |
| Cập nhật phần thay đổi trong thư mục đã phân tích | `$graphify ./docs --update` |
| Tra quan hệ giữa hai thành phần | `$graphify path "OrderService" "PaymentGateway"` |

## Agent Memory

Kiểm tra [kết nối MCP](DANH-MUC.md#agent-memory) và đúng dự án trước khi đọc hoặc lưu. [`memory-discipline`](https://github.com/rohitg00/agentmemory/blob/main/plugin/skills/memory-discipline/SKILL.md) là hướng dẫn nền có `user-invocable: false`. Gọi từng thao tác dưới đây.

| Bạn cần | Ví dụ |
|---|---|
| Tìm lại quyết định | `$recall Lần trước nhóm đã chốt cách phân trang danh sách đơn hàng thế nào?` |
| Lưu quyết định | `$remember Danh sách đơn hàng dùng con trỏ, sắp theo ngày tạo và ID.` |
| [Quên một ghi chú](https://github.com/rohitg00/agentmemory/blob/main/plugin/skills/forget/SKILL.md) | `$forget Tìm ghi chú cũ về phân trang theo số trang. Cho tôi xem kho lưu và chờ tôi xác nhận từng ID trước khi xóa.` |

## UI và frontend

Nếu chưa biết tên skill, thử nhắn “Trên điện thoại, bàn phím che nút Đặt lịch. Kiểm tra giúp tôi và đề xuất cách sửa.” Khi muốn làm một bước cụ thể, chọn ví dụ bên dưới. [Nguồn và cách cài](DANH-MUC.md#ui-và-frontend).

| Khi cần | Ví dụ gọi tay |
|---|---|
| [A2UI](https://github.com/a2ui-project/a2ui/blob/main/skills/a2ui/SKILL.md) cho giao diện do agent tạo khi ứng dụng đang chạy | `$a2ui Thiết kế thẻ chọn giờ hẹn do agent gửi về, hiển thị bằng component có sẵn của ứng dụng.` |
| [Impeccable](https://github.com/pbakaus/impeccable#how-it-works) thiết lập ngữ cảnh sản phẩm một lần mỗi dự án, ghi `PRODUCT.md` | `$impeccable init` |
| Thử luồng trên trình duyệt | `$webapp-testing Dùng dữ liệu mẫu để đặt lịch. Chụp và xem lại màn hình trên máy tính, máy tính bảng và điện thoại.` |
| Rà giao diện và khả năng tiếp cận | `$web-design-guidelines Chỉ review biểu mẫu đặt lịch, kiểm tra nhãn, thứ tự focus và độ tương phản.` |
| Nhận xét UX trước khi chỉnh sửa | `$impeccable critique Luồng thanh toán trên điện thoại` |
| Kiểm tra chất lượng kỹ thuật | `$impeccable audit Biểu mẫu đăng ký` |
| Tinh chỉnh trước khi phát hành | `$impeccable polish Trang cài đặt tài khoản` |
| [Unslop](https://github.com/heydamir/unslop#use) rà dấu hiệu giao diện rập khuôn | `$unslop Trang doanh thu có chỗ nào khó đọc? Đề xuất cách làm nổi bật số liệu chính và chờ tôi duyệt.` |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) tra tính năng trình duyệt | `$modern-web-guidance Hộp xác nhận này dùng được phần tử dialog có sẵn của trình duyệt không?` |
| [Anatomy](https://github.com/wheresryan22/anatomy) minh họa cơ chế bằng SVG tương tác | `$anatomy Vẽ đồng hồ đo áp suất đẳng cự, cho người đọc kéo thanh trượt để xem kim thay đổi.` |
| [Pixelcore](https://github.com/xikhar/pixelcore#how-to-use) tạo hình pixel art | `$pixelcore Vẽ màn hình kho vật phẩm 320×180 theo phong cách pixel art, nền tối, vật phẩm đã chọn có viền sáng.` |

`init`, `critique`, `audit` và `polish` là lệnh con của Impeccable. Trong Claude Code, thử `/impeccable init`, `/impeccable critique checkout`, `/unslop` hoặc `/anatomy`. Với Pixelcore, tác giả hướng dẫn mô tả hình bằng lời. Dùng `$pixelcore` khi Codex đã nhận tên đó.

### Cài Unslop trong Codex

Đây là yêu cầu **cài** skill. Nếu chưa có Unslop và Codex có `skill-installer`, kiểm tra thư mục đích trước khi dùng [cách cài của tác giả](https://github.com/heydamir/unslop#install). Nếu chỉ dùng cho một dự án, ưu tiên [bật từ thư viện](DONG-BO.md#bật-một-skill-cho-một-dự-án). Kiểm tra phạm vi của trình cài bên dưới vì nó có thể thêm skill cho cả người dùng. Khi đã có skill, dùng `$unslop` để rà màn hình.

```text
$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop
```

### The Replica

[Bộ 11 skill](https://github.com/Jakeschincariol/replica-skill#the-eleven) dùng chung dữ liệu trong `replica/`. Nếu đã có bản chạy thử và muốn kiểm tra luồng, chọn ngay `replica-test`. Chỉ dùng tài liệu, hình ảnh và tài khoản bạn được phép sử dụng. Tạo nội dung và nhận diện riêng cho sản phẩm.

Trong Claude Code, dùng `/replica-test` khi cài trực tiếp hoặc `/replica-skill:replica-test` khi cài plugin. Trong Codex, chọn đúng bước đã cài.

| Khi cần | Ví dụ gọi tay |
|---|---|
| Khảo sát luồng và màn hình | `$replica-recon Lập bản đồ luồng đặt lịch từ bộ ảnh chụp đính kèm.` |
| Chọn kiến trúc | `$replica-architect Dựa vào bản khảo sát để đề xuất schema và API giữ chỗ.` |
| Thiết kế giao diện | `$replica-design Dựa vào ảnh và bản khảo sát, đề xuất màu, cỡ chữ và các trạng thái của nút chọn giờ theo nhận diện riêng.` |
| Dựng màn hình | `$replica-build Dựng màn hình chọn giờ bằng dữ liệu mẫu, gồm trạng thái hết chỗ.` |
| Nối backend | `$replica-backend Kết nối API giữ chỗ với cơ sở dữ liệu thử nghiệm.` |
| Kiểm thử | `$replica-test Kiểm tra luồng đăng nhập và đặt lịch bằng tài khoản thử nghiệm.` |
| Đối chiếu mức độ hoàn thiện | `$replica-diff So với danh sách tính năng đã khảo sát, luồng đặt lịch còn thiếu gì?` |
| Tìm cơ hội cải tiến | `$replica-entrepreneur Tổng hợp các bất tiện khi đổi lịch từ các đánh giá công khai.` |
| Xây dựng thương hiệu riêng | `$replica-brand Đề xuất tên và bảng màu riêng cho ứng dụng đặt lịch.` |
| Chuẩn bị nội dung ra mắt | `$replica-launch Soạn bản nháp trang giới thiệu và bảng giá.` |
| Kiểm tra trước khi triển khai | `$replica-deploy Chỉ kiểm tra điều kiện triển khai và báo các mục còn thiếu. Chưa đưa ứng dụng lên mạng.` |

## REA cho DA-NAS

Chỉ gọi đích danh trong `DucAnh28/DA-NAS` sau khi [kiểm tra bản cục bộ](DONG-BO.md#rea-cho-da-nas). Ví dụ khi bản mới tải xuống lớn hơn dự kiến, chỉ rõ hai gói thử do nhóm tạo.

> `$reverse-engineer-anything` So sánh danh sách tệp và kích thước trong hai gói DA-NAS mình vừa cung cấp. Tệp nào mới hoặc tăng nhiều nhất? Chỉ đọc hai gói trên máy, không chạy nội dung bên trong, không tải lên mạng hay cài thêm gì.

Nếu chỉ cần tìm nơi xử lý trong mã nguồn, đọc code như thường lệ. Thiếu CLI hoặc kết nối MCP thì báo rõ phần chưa làm được.

## Công cụ khác

| Bạn cần | Ví dụ |
|---|---|
| Tìm skill | `$find-skills Có skill nào kiểm tra độ tương phản không? Chỉ tìm, chưa cài.` |
| Vẽ sơ đồ | `$archify Vẽ sơ đồ luồng đặt lịch từ code hiện có.` |
| Xem ứng dụng | `$agent-desktop Kiểm tra xem nút Lưu có bấm được không. Đừng bấm thử.` |
| Kiểm tra môi trường | `$agent-desktop-windows Xem ứng dụng đã có đủ quyền trên Windows chưa.` hoặc `$agent-desktop-linux Kiểm tra kết nối AT-SPI trên máy Linux này.` |

[Context7, Chrome DevTools MCP và Playwright MCP](DANH-MUC.md#context7-và-trình-duyệt) cần kết nối riêng. Gọi bằng lời, chẳng hạn “Dùng Context7 tra cấu hình CORS theo phiên bản Spring Boot của dự án” hoặc “Dùng Playwright thử đặt lịch, rồi xem yêu cầu nào lỗi trong Chrome DevTools.” ECC là nguồn tham khảo. Chỉ gọi tên skill có trong menu của agent.
