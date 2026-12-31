# Kiểm tra skill của một ứng dụng

Dùng khi mở worktree mới, sau khi đồng bộ hoặc trước khi giao việc cho máy khác. [Công cụ](scripts/skill-check.py) đọc [danh mục](catalog.json), [bộ skill](profiles/sets.json), tệp tại máy và cây Git cục bộ. Mặc định không tải, cài, kích hoạt skill, sửa dự án, chạy script của skill hoặc gọi dịch vụ. Dùng Python 3.10+ và Git. Không cần cài gói Python.

## Chạy từ dự án đích

Đặt biến `AI_SKILL_LIST` trỏ tới bản clone tin cậy như [hướng dẫn đồng bộ](DONG-BO.md#kiểm-tra-trong-dự-án). Mở đúng thư mục ứng dụng. Với monorepo, kiểm tra từng ứng dụng.

```powershell
py -3 -B "$env:AI_SKILL_LIST/scripts/skill-check.py" --project .
```

```bash
python3 -B "$AI_SKILL_LIST/scripts/skill-check.py" --project .
```

Có thể thêm các tùy chọn sau vào cuối lệnh.

| Mục đích | Tùy chọn |
|---|---|
| Thiết kế giao diện APK | `--profile android --profile ui` |
| Kiểm tra code backend có SQL | `--profile core --profile backend --skill sql-query-tuning` |
| Kiểm tra từ ý tưởng đến tự thực hiện | `--profile planning --execution self --verbose` |
| Chỉ rà tệp cần cho nhánh giao việc đã chọn | `--skill writing-plans --execution delegated` |
| Phân biệt đồ thị, CLI và bản hướng dẫn | `--skill graphify --verbose` |
| Bỏ qua thư mục dùng chung, kiểm tra khả năng clone | `--no-user --portable` |
| Thêm thư mục thư viện chứa trực tiếp các thư mục con có `SKILL.md` | `--library ../library/skills` (lặp được) |
| Nhận báo cáo cho agent hoặc hệ thống tự động | `--json` |

Nếu chỉ định `--skill` hoặc `--profile`, chỉ kiểm tra mục đã chọn và phụ thuộc. Các giới hạn phạm vi, gọi tay và bản ghim của dự án vẫn áp dụng. `--skill` nâng mục đó lên bắt buộc **cho lần kiểm tra**, không cấp quyền thực thi.

## Chọn theo công việc

| Bộ | Khi dùng | Bắt buộc trong bộ | Tùy chọn hoặc chỉ gọi tay |
|---|---|---|---|
| `core` | Triển khai code | `project-coding-workflow` và [phụ thuộc](DANH-MUC.md#phụ-thuộc-của-workflow) | `systematic-debugging`, `conventional-commits` |
| `planning` | Kiểm tra đủ các bước của Superpowers | `brainstorming`, kế hoạch và nhánh triển khai được chọn | `using-git-worktrees` khi cần tách nơi làm việc |
| `verification` | Rà thay đổi | `ponytail-review`, `security-audit`, `verification-before-completion` | Chỉ rà thì giữ chế độ chỉ đọc |
| `backend` | Chẩn đoán dịch vụ | `systematic-debugging` | `sql-query-tuning` khi có SQL |
| `android` | Kiểm kê khả năng làm Android | Chọn thêm theo việc | `android-profiler`, `impeccable`, `a2ui` |
| `ui` | Thiết kế, bao gồm giao diện Android | `impeccable`, `a2ui` | Chỉ tích hợp A2UI khi có UI do agent tạo lúc chạy |
| `web` | Thiết kế và thử giao diện web | Hai skill UI, `webapp-testing`, `web-design-guidelines` | Thử trình duyệt riêng |
| `office` | Xử lý tài liệu | Chọn thêm theo việc | `docx`, `pdf`, `humanizer` |
| `tools` | Kiểm tra máy | Chọn thêm theo việc | `graphify`, `agent-desktop`, `find-skills`. Chỉ gọi tay `setup-matt-pocock-skills` |
| `orca` | Kiểm kê Orca | Chỉ kiểm tra khi cần | `orca-loop` chỉ gọi tay. Kiểm tra lại trên máy và worktree của từng worker |
| `da-nas` | Chỉ khi chọn riêng cho `DucAnh28/DA-NAS` | Không có | [`reverse-engineer-anything`](DONG-BO.md#rea-cho-da-nas) chỉ gọi tay, chỉ nhận bản trong dự án |

Khi chưa có cấu hình và không chỉ định bộ, công cụ chọn `core` và tìm dấu hiệu ngay ở thư mục đích. Chẳng hạn `app/src/main/AndroidManifest.xml` gợi ý Android, `vite.config.ts` gợi ý web, `go.mod` gợi ý backend. Có `brainstorming`, `writing-plans` hoặc `executing-plans` trong dự án thì thêm `planning`. Có đồ thị hoặc skill Graphify ở dự án thì kiểm tra thêm như mục tùy chọn. Đây là gợi ý, không phải yêu cầu cài đặt.

Với `--profile da-nas --no-user`, công cụ chỉ kiểm kê REA. Dùng `--skill reverse-engineer-anything --no-user` để trả mã lỗi nếu thiếu tệp. Cả hai cách và cấu hình dự án đều phải khớp `project_repo` trong danh mục. Công cụ đối chiếu mọi URL fetch và push của `origin` tại máy theo dạng `https://github.com/`, `git@github.com:` hoặc `ssh://git@github.com/`. Thiếu hoặc khác đích thì dừng với mã `2`. Tên thư mục không đủ để xác định dự án.

Nếu `origin` dùng bí danh SSH, tự xác nhận `HostName` trỏ tới GitHub trong cấu hình SSH của máy trước khi thêm `--github-ssh-alias <bí-danh>` vào lệnh. Tùy chọn chỉ áp dụng cho tên máy chủ SSH trong lần kiểm tra đó. Công cụ vẫn đối chiếu tên chủ kho và repo, không đọc cấu hình SSH hoặc tự kết nối.

### Khai báo cho từng dự án

Chọn dòng trong [mẫu AGENTS.md](mau/AGENTS.md) để agent biết khi nào dùng, cách kiểm chứng và khi nào dừng. Muốn thống nhất bộ cần kiểm tra, điều chỉnh [mẫu JSON](mau/skill-check.json) rồi lưu ở `.agents/skill-check.json`. Tệp gần thư mục đích nhất tính đến gốc Git có hiệu lực trọn vẹn. Không ghi đường dẫn máy vào tệp này.

- `profiles` thay lựa chọn tự động, có thể là danh sách rỗng nếu dùng `required`, `optional` hoặc `manual` riêng. Cùng một mục trong nhiều bộ được kiểm tra một lần, mức bắt buộc cao nhất thắng.
- `required` và `optional` bổ sung tên. `manual` đánh dấu chỉ gọi tay. Điều kiện từ danh mục, `SKILL.md` và `agents/openai.yaml` vẫn có hiệu lực. Một mục có thể vừa cần kiểm tra vừa chỉ được gọi tay.
- `project_only` yêu cầu mục được chọn nằm trong phạm vi dự án. `pins` ghim riêng từng `SKILL.md` theo mã blob Git SHA-1 đầy đủ, chuẩn hóa CRLF thành LF. Lấy trường `blob` trong JSON sau khi đối chiếu nguồn và duyệt tùy chỉnh. Ví dụ `"pins": {"ponytail": "d64edd32265ba21cbf5270158f04e97d96925f27"}`. Mã này chỉ đại diện cho tệp chính. Tệp phụ vẫn phải có, kiểm tra riêng nội dung đã chỉnh và quyền thực thi. Ghi nguồn và cách thử trong tài liệu dự án.

### Kế hoạch và phụ thuộc

[Superpowers tại mốc chuẩn](DANH-MUC.md#mốc-cho-các-bộ-kiểm-tra) đi từ `brainstorming` đến `writing-plans`. `execution` chỉ chọn nhánh **kiểm tra**.

- `self` mặc định kiểm tra `executing-plans`, `test-driven-development`, `verification-before-completion` và `finishing-a-development-branch`. Các script dùng chung trong `../subagent-driven-development/scripts/`, hướng dẫn Codex và mẫu review ở thư mục bên cạnh vẫn cần có ngay cả khi tự làm.
- `delegated` kiểm tra `subagent-driven-development` cùng prompt, script, tài liệu và bước kết thúc. Đã có script hỗ trợ chưa chứng minh có skill này. Chỉ giao việc khi được phép. Đọc quy tắc dự án trước khi tạo worktree, commit hoặc push.

Kiểm tra cả chuỗi để chuẩn bị cho dự án. Khi đang làm, chỉ áp dụng bước người dùng yêu cầu. Chẳng hạn xin phương án không tự chuyển sang viết kế hoạch hay thực hiện kế hoạch.

## Đọc kết quả

| Kết quả | Hành động |
|---|---|
| `FILES` | Đã qua các kiểm tra tệp được khai báo. Đối chiếu phiên và chạy thử thao tác phù hợp nếu được phép |
| `LIBRARY` | Có nguồn trong thư viện. Đọc theo chỉ định hoặc bật đúng phạm vi khi đã được phép |
| `MISSING` | Chưa tìm thấy trong phạm vi quét. Kiểm tra plugin, thư viện khác và tên thực |
| `BROKEN`, `PARTIAL` | Xem chi tiết về liên kết, khai báo, tệp, công cụ, phiên hoặc Git. Giữ lại phần vẫn dùng được |
| `DIFF` | Khác mốc đã chọn hoặc chưa đối chiếu được. Kiểm tra bản riêng trước, không tự nâng hoặc hạ |
| `CONFLICT` | Có nhiều bản cùng tên. Dùng `--verbose`, đối chiếu đường dẫn thực và bản dự án yêu cầu |

Mã thoát `0` khi không có mục bắt buộc gặp vấn đề trong phạm vi kiểm tra, `1` khi có, `2` khi đối số, đường dẫn hoặc cấu hình không hợp lệ. Một bộ chỉ gồm mục tùy chọn hoặc gọi tay có thể trả `0` dù còn thiếu. Để kiểm tra riêng một mục, dùng `--skill`.

Công cụ dò từng cấp từ ứng dụng đến gốc Git trong `.agents/skills` và `.codex/skills`, rồi kiểm tra phạm vi người dùng và thư viện. Ưu tiên ứng viên gần nhất để chẩn đoán, giữ cả thông tin trùng tên. Thư mục hỏng ở dự án không được âm thầm thay bằng bản dùng chung. Chỉ đọc các trường front matter thông dụng, các phụ thuộc và tệp đã khai báo. Không quét kho riêng bot, tự tìm plugin hoặc thay cho trình nạp của agent.

## Xác minh trong phiên

1. Kiểm tra menu và đường dẫn thực trong [phiên mới ở đúng thư mục](DONG-BO.md#kiểm-tra-trong-dự-án). Nếu có sẵn phản hồi JSON `skills/list` của Codex, dùng `--session <tệp>`. Công cụ đối chiếu đúng `cwd`, tên, đường dẫn `SKILL.md` và `enabled`. Không có phản hồi thì trạng thái là `unknown`. Bản chụp chỉ chứng minh thời điểm chụp, không lưu vào Git.
2. Phân biệt tệp, CLI và hoạt động thực tế. Mặc định chỉ tìm tệp chạy trên máy. Graphify báo riêng đồ thị có dữ liệu, CLI và mốc skill. Với Impeccable, xem `scripts/VERSION`, đường dẫn engine và bản tùy chỉnh. Không chạy trình tải engine để thử. Nếu đã xác minh tệp tin cậy và được phép chạy, có thể dùng `--skill graphify --graphify-cli <đường-dẫn-tuyệt-đối>` để gọi `--version` hoặc `--skill impeccable --impeccable-bin <engine-gốc>` để gọi `engine-probe`. Hai tùy chọn này chạy chương trình bên ngoài. Không truyền wrapper, trình cài hay tệp từ dự án chưa tin cậy.
3. Thử trên luồng phù hợp với quyền hiện tại. Ví dụ với APK, nêu màn hình và thiết bị đã thử. Với Graphify, nêu truy vấn và tệp đã đối chiếu. Thiếu engine thì vẫn có thể đọc hướng dẫn thiết kế, ghi rõ bước chưa chạy. Không tuyên bố đã dùng skill chỉ vì có trong danh sách.

## Kiểm tra trước khi chuyển máy

Dùng `--portable --verbose` cho bộ cần có ngay sau clone. Kiểm tra so với `HEAD` của dự án, cả tệp dùng chung ở thư mục bên cạnh. Các tệp chỉ mới stage, thay đổi cục bộ, bị bỏ qua hoặc trỏ ra ngoài sẽ được báo. Không yêu cầu skill dùng chung phải đưa vào Git nếu dự án chủ đích thiết lập lại qua trình quản lý trên máy đích. Chọn bộ cần kiểm tra tương ứng.

Kết quả này chỉ bao gồm các tệp đã khai báo. Kiểm tra riêng giấy phép, tệp bổ sung, cấu hình, phụ thuộc hệ thống và việc commit đã có trên remote. Không tự stage các mục bị báo. Với liên kết cũ hãy [đối chiếu trước khi pull](DONG-BO.md#trước-khi-cập-nhật-dự-án-có-liên-kết-cũ).
