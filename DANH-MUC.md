# Danh mục và cách cài

[Chọn phạm vi trước khi cài](README.md) · [Ví dụ trong chat](GOI-SKILL-THU-CONG.md) · [Hằng ngày](#hằng-ngày) · [Skill của repo](#skill-của-repo) · [Viết code](#viết-code) · [UI](#ui-và-frontend) · [Công cụ](#công-cụ-và-dịch-vụ)

Chạy lệnh trong terminal. Mỗi dòng cài là một lựa chọn riêng. Ghi ngày thêm theo dạng `dd-mm-yyyy`. Sao chép `23‑12‑2026` rồi thay các chữ số để giữ dấu nối không ngắt dòng. Ô trống nghĩa là chưa ghi ngày.

## Phiên bản chuẩn

Dùng bảng này để [đồng bộ từng máy](DONG-BO.md). Bản chuẩn là mốc để đối chiếu khi dự án chưa ghim riêng. Ngày thêm, nhánh `main`, ví dụ lệnh cài và mục chưa có trong bảng đều **không xác định phiên bản**. Các nguồn chưa ghim chỉ để tham khảo. Ghi lại nguồn và commit đã kiểm tra trước khi dùng cho cả nhóm. Không hạ phiên bản đang dùng chỉ vì bảng ghi mốc thấp hơn.

### Nguồn nội bộ

Phiên bản từng thư mục là **mã cây Git** của nó tại bản danh mục đang đọc. Ví dụ, chạy `git rev-parse HEAD:skills/ducanh-code-rule` trong bản clone sạch. Mã cây bao gồm cả tệp tham chiếu và quyền thực thi. Kiểm tra thêm `git status --short -- skills/ducanh-code-rule` vì mã cây của `HEAD` không phản ánh sửa đổi chưa commit.

| Thư mục trong AI-Skill-List | Mã cây chuẩn |
|---|---|
| [skills/ducanh-code-rule](skills/ducanh-code-rule/) | `df70b4f95a038ff5bfc73f336235eead714204e1` |
| [skills/project-coding-workflow](skills/project-coding-workflow/) | `50b78a33635917ae185905430cdc16b55860c588` |
| [skills/conventional-commits](skills/conventional-commits/) | `95e1925936e62a19592c085504bbde7763f45226` |
| [skills/security-audit](skills/security-audit/) | `fcb8a4682dabd9e88dca1b94f2ac0c625ac6eeeb` |
| [skills/sql-query-tuning](skills/sql-query-tuning/) | `79b97e8af414eb73e5a0ad13bf9e79cae7874231` |
| [skills/orca-loop](skills/orca-loop/) | `df83772d12c4b84c9bddba92f439ce1edad3dcf7` |

### Nguồn ngoài đã đối chiếu

Liên kết chứa commit đầy đủ. Chọn đúng thư mục, kể cả khi kho có nhiều bản dành cho các agent khác nhau.

| Skill hoặc công cụ | Nguồn chuẩn | Bản và phạm vi đề xuất |
|---|---|---|
| `humanizer` | [blader/humanizer](https://github.com/blader/humanizer/tree/772ddef05eaca885ea74a24eb3ff56c96a200a3b) | `772ddef05eac`, gốc kho, dùng chung nếu thường viết |
| `docx` | [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/docx) | `719bc4d77075`, dùng chung khi thường đọc Word |
| `find-skills` | [vercel-labs/skills](https://github.com/vercel-labs/skills/tree/cf40f6eb937e8ec9212250622e95d59b276f6802/skills/find-skills) | `cf40f6eb937e`, dùng chung khi thường tra cứu |
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/baf94cc174f06237455ae511b7c0fff5ee38390f/.agents/skills/impeccable) | `4.13.21` tại `baf94cc174f0`, engine `0.1.56`. Thư viện, chỉ bật cho dự án cần UI |
| `setup-matt-pocock-skills` | [mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194/skills/engineering/setup-matt-pocock-skills) | `688f28b1fffc`. Thư viện, gọi tay khi thiết lập dự án |
| `graphify` | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify/tree/93060102f482ff4c757344187fe51b0192bdc3ad/graphify) | `graphifyy 0.9.133` và skill cùng bản. Có thể dùng chung, đồ thị và hook tách theo dự án |
| `agent-desktop` | [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop/tree/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills) | CLI `1.4.1` và hướng dẫn cùng bản cho hệ điều hành của máy có giao diện |

### Mốc cho các bộ kiểm tra

Các mốc sau cùng bảy nguồn ở trên nằm trong [catalog.json](catalog.json). Mỗi mục có khóa nguồn, thư mục, phạm vi đề xuất và các phụ thuộc được kiểm tra. `{name}` là tên skill. Giữ giấy phép nguồn và các tệp đi kèm. Bảng chỉ xác nhận nguồn và cấu trúc đã đối chiếu. Kiểm tra lại quyền thực thi, môi trường và giấy phép trước khi dùng hoặc đưa vào Git.

| Nguồn tại commit | Mục cần lấy | Phạm vi và lưu ý |
|---|---|---|
| [Superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills) | `skills/<tên>` của `brainstorming`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `using-git-worktrees`, `finishing-a-development-branch` | Dự án. Giữ `LICENSE` (MIT), script Bash, quyền thực thi và [tệp dùng chung](KIEM-TRA.md#kế-hoạch-và-phụ-thuộc). Kiểm tra Git, Bash và công cụ shell. Chỉ dùng tính năng giao việc khi đã được phép |
| [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67/skills) | `skills/ponytail`, `skills/ponytail-review` | Dự án. Hướng dẫn viết và rà code, `LICENSE` (MIT) |
| [Android Profiler](https://github.com/android/skills/tree/c3391a1fd07434c7d4e4b34838cbca26e5f569d0/profilers/android-profiler) | `profilers/android-profiler` | Dự án Android. `LICENSE.txt` ở gốc. Kiểm tra Perfetto, quyền chạy trace processor và thiết bị nếu cần ghi trace |
| [morluto/rea](https://github.com/morluto/rea/tree/b945c9c83362fc49e12082378d09f77b2a386544/.agents/skills/reverse-engineer-anything) | `.agents/skills/reverse-engineer-anything` và `LICENSE` (MIT) ở gốc kho | Chỉ `DucAnh28/DA-NAS`, gọi tay. [`rea-agents-7.2.0`](https://github.com/morluto/rea/releases/tag/rea-agents-7.2.0) có cả bản hướng dẫn và CLI/MCP cho Node.js. [Cách lấy riêng](DONG-BO.md#rea-cho-da-nas) |
| [A2UI](https://github.com/a2ui-project/a2ui/tree/dcc9f1820f6daacb2b8cd78ef2aa630c7f517651/skills/a2ui) | `skills/a2ui` | Dự án UI. `LICENSE` ở gốc. Phụ thuộc renderer tùy nền tảng khi tích hợp |
| [Webapp Testing](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) | `skills/webapp-testing` | Dự án web. Python, Playwright, trình duyệt và ứng dụng thử. Giữ `LICENSE.txt` và `scripts/with_server.py` |
| [Web Design Guidelines](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines) | `skills/web-design-guidelines` | Dự án web. Xem mục License trong README nguồn. Giữ `references/command.md`. Xác nhận quyền truy cập hướng dẫn bên ngoài khi cần |
| [PDF](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/pdf) | `skills/pdf` | Dùng chung khi thường xử lý PDF. Giữ `LICENSE.txt`, `FORMS.md`, `REFERENCE.md` và script. Tùy thao tác cần Python, pypdf hoặc Poppler |

## Cách chọn bản cài

1. Đọc [cách chọn phạm vi](README.md) và [kiểm tra trong dự án](DONG-BO.md#kiểm-tra-trong-dự-án). Dùng bản đúng đã có, kể cả bản từ plugin. Chỉ tải phần thiếu. Kiểm tra `SKILL.md` cùng phụ thuộc, script và giấy phép.
2. Mặc định giữ skill chuyên biệt trong thư viện. [Bật riêng một mục](DONG-BO.md#bật-một-skill-cho-một-dự-án) hoặc [đọc tay](GOI-SKILL-THU-CONG.md#gọi-từ-thư-viện). Khi cần ghim hay tùy chỉnh, theo [cách quản lý trong repo](DONG-BO.md#khi-dự-án-phải-giữ-bản-riêng).
3. Các dòng `npx skills add` bên dưới là **lựa chọn cài trực tiếp** khi đã quyết định phạm vi, có thể lấy bản khác bảng chuẩn. Muốn dùng đúng mốc, lấy nguồn tại commit trong bảng. Không chạy cả khối. [Skills CLI](https://github.com/vercel-labs/skills) cần Node.js và npm. Dùng [`--list`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) để xem tên trước khi cài.
4. Với Codex, `-g` chọn phạm vi người dùng. Nếu cố ý cài vào dự án, chạy ở gốc dự án đích và bỏ `-g`. Đổi `-a codex` theo [agent và đường dẫn thực tế](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Chẳng hạn Claude Code dùng `.claude/skills/`. Kiểm tra liên kết, thay đổi cấu hình, hook và `skills-lock.json`. Giữ bản đã ghim, không cập nhật cả danh sách để xử lý một mục.

## Hằng ngày

| Nguồn | Dùng khi | Hướng dẫn | Ngày&nbsp;thêm |
|---|---|---|---|
| [Humanizer](https://github.com/blader/humanizer) | `humanizer` sửa văn phong và giữ dữ kiện. Hướng dẫn gốc viết cho tiếng Anh. | [Cài cho Codex hoặc Claude Code](https://github.com/blader/humanizer#installation) | 03‑12‑2026 |
| [DOCX của Anthropic](https://github.com/anthropics/skills/tree/main/skills/docx) | `docx` đọc và sửa Word, gồm nhận xét và Track Changes. | [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) · [AgenticSkills](https://agenticskills.io/skills/docx) | 25‑11‑2026 |
| [vercel-skills](https://github.com/vercel-labs/skills) | `find-skills` tìm skill theo nhu cầu. | [README](https://github.com/vercel-labs/skills/blob/main/README.md) | 16‑09‑2026 |
| [caveman](https://github.com/JuliusBrussee/caveman) | `caveman` cho câu trả lời ngắn, `caveman-commit` cho thông điệp commit, `caveman-compress` ghi đè tệp. | [README](https://github.com/JuliusBrussee/caveman/blob/main/README.md) | 16‑09‑2026 |
| [PDF của Anthropic](https://github.com/anthropics/skills/tree/main/skills/pdf) | Cần trích bảng, ghép hoặc tách trang PDF. | [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) | 23‑12‑2026 |

Chọn dòng tương ứng với việc thường làm. Trước khi dùng `caveman-compress`, đọc [lưu ý về dữ liệu và bản sao](GOI-SKILL-THU-CONG.md#văn-bản-và-tệp).

```bash
npx skills add blader/humanizer --skill humanizer -a codex -g
npx skills add anthropics/skills --skill docx -a codex -g
npx skills add vercel-labs/skills --skill find-skills -a codex -g
npx skills add anthropics/skills --skill pdf -a codex -g
```

Với Word, giữ cả thư mục skill, gồm script và lược đồ XSD. Tùy thao tác, cần `pandoc` để đọc nhanh, gói Node.js `docx` để tạo tệp, Python để chạy `merge_runs.py`, `comment.py`, `accept_changes.py` hoặc `office/validate.py`. Kiểm tra kết quả hiển thị bằng LibreOffice (`soffice`) và `pdftoppm` của Poppler. Đọc yêu cầu của phiên bản đang dùng trước khi thêm phụ thuộc như `lxml` hay `defusedxml`.

## Skill của repo

| Chọn khi | Hướng dẫn gốc |
|---|---|
| Lên ý tưởng, đọc đặc tả, lập kế hoạch, sửa lỗi hoặc kiểm chứng thay đổi | [`project-coding-workflow`](skills/project-coding-workflow/SKILL.md) |
| Viết và sửa code theo cấu trúc, cách đặt tên và cách chia module của dự án | [`ducanh-code-rule`](skills/ducanh-code-rule/SKILL.md) |
| Tối ưu truy vấn, chỉ mục, phân trang hoặc giao dịch | [`sql-query-tuning`](skills/sql-query-tuning/SKILL.md) |
| Rà cách kiểm tra quyền, xử lý đầu vào và che dữ liệu trong log | [`security-audit`](skills/security-audit/SKILL.md) |
| Soạn thông điệp commit theo Conventional Commits | [`conventional-commits`](skills/conventional-commits/SKILL.md) |
| Giao việc cho worker Orca khi người dùng gọi trực tiếp | [`orca-loop`](skills/orca-loop/SKILL.md) |

Sau khi clone, sáu thư mục trên đã có trong thư viện. Dùng [ví dụ cho một dự án](DONG-BO.md#bật-một-skill-cho-một-dự-án). `skills/` trong bản clone là nơi lưu nguồn, Codex không tự nạp cả danh mục từ đó.

### Phụ thuộc của workflow

`project-coding-workflow` tách việc nhỏ như sửa chính tả, việc còn phải bàn và việc đã sẵn sàng triển khai. Câu hỏi và review mặc định chỉ đọc. Xem [phạm vi và bằng chứng](skills/project-coding-workflow/SKILL.md#phạm-vi-và-bằng-chứng), [cách đọc đặc tả Office](skills/project-coding-workflow/SKILL.md#đối-chiếu-đặc-tả-excel-và-word), [thiết kế trước khi dựng khung](skills/project-coding-workflow/SKILL.md#thiết-kế-tổng-thể-trước-khi-dựng-khung) và [cách sửa bug](skills/project-coding-workflow/SKILL.md#sửa-bug).

Khi triển khai, [kiểm tra bộ `core`](KIEM-TRA.md) gồm workflow, `ducanh-code-rule`, `ponytail` (mặc định `full`), `ponytail-review`, `security-audit` và `verification-before-completion`. Chỉ thêm các mục chuyên môn cần dùng. Sửa truy vấn cần xem `sql-query-tuning`. Kiểm tra Agent Memory và đồ thị nếu dự án dùng chúng. Nếu thiếu phụ thuộc, báo rõ bước bị ảnh hưởng và không tự cài thêm.

### Orca Loop

Chỉ chọn [`orca-loop`](skills/orca-loop/SKILL.md) trên máy có Orca và chỉ chạy khi được gọi trực tiếp. Nếu dùng thường xuyên, có thể cài một bản chung. Giữ đủ `scripts/`, `templates/`, `agents/` và hai tệp prompt. Xác định `<K>` từ thư mục chứa bản `SKILL.md` vừa gọi. Với bản cũ yêu cầu `~/.agents/skills/orca-loop`, giữ đường dẫn cho đến khi nâng và kiểm tra xong.

Kiểm tra Orca CLI, Python và các skill mà chế độ đã chọn sử dụng, kể cả `ponytail-review` và `security-audit`. Xem [quyền commit, báo cáo ticket và mở PR](GOI-SKILL-THU-CONG.md#orca-loop).

## Viết code

| Nguồn | Dùng khi | Hướng dẫn | Ngày&nbsp;thêm |
|---|---|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail` chọn cách sửa gọn. `ponytail-review` rà diff, `ponytail-audit` rà repo, `ponytail-debt` liệt kê nợ kỹ thuật. | [README](https://github.com/DietrichGebert/ponytail/blob/main/README.md) | 16‑09‑2026 |
| [superpowers](https://github.com/obra/superpowers) | `brainstorming` làm rõ ý tưởng, `systematic-debugging` tìm nguyên nhân, `test-driven-development` viết test trước. Còn có các bước lập kế hoạch, triển khai và kiểm chứng. | [README](https://github.com/obra/superpowers/blob/main/README.md) · [Cài cho Codex](https://github.com/obra/superpowers#codex-cli) | 16‑09‑2026 |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | Làm rõ yêu cầu, chia ticket, triển khai và review. | [README](https://github.com/mattpocock/skills/blob/main/README.md) | 26‑10‑2026 |
| [Archify](https://github.com/tt-a1i/archify) | `archify` vẽ sơ đồ HTML tương tác từ mã nguồn. | [Cài cho Claude Code hoặc Codex](https://tt-a1i.github.io/archify/start.html) | 29‑11‑2026 |
| [ECC (Everything Claude Code)](https://github.com/affaan-m/everything-claude-code) | Nguồn mẫu cho `database-reviewer`, `security-review` và `backend-patterns`. Kiểm tra từng mẫu trước khi dùng. | [README](https://github.com/affaan-m/everything-claude-code/blob/main/README.md) | 30‑10‑2026 |
| [Android Profiler của Google](https://github.com/android/skills/tree/main/profilers/android-profiler) | `android-profiler` phân tích bản ghi Perfetto khi ứng dụng Android bị giật, dùng nhiều CPU hoặc tốn RAM. | [SKILL.md](https://github.com/android/skills/blob/main/profilers/android-profiler/SKILL.md) | 24‑12‑2026 |

```bash
npx skills add DietrichGebert/ponytail --list
npx skills add obra/superpowers --list
npx skills add mattpocock/skills --list
npx skills add android/skills --list
```

Chỉ khi cần cài trực tiếp vào dự án, chọn một dòng và giữ lại cặp `--skill` cùng tên cần dùng. Với skill đã có trong thư viện, bỏ qua khối này.

```bash
npx skills add DietrichGebert/ponytail --skill ponytail --skill ponytail-review -a codex
npx skills add obra/superpowers --skill systematic-debugging -a codex
npx skills add mattpocock/skills --skill domain-modeling --skill to-spec -a codex
npx skills add android/skills --skill android-profiler -a codex
```

Với `android-profiler`, chỉ bật ở dự án Android cần phân tích. Giữ cả `references/` và `workflows/` cùng `SKILL.md`.

Với Matt Pocock, đối chiếu [manifest](https://github.com/mattpocock/skills/blob/main/.claude-plugin/plugin.json) với `SKILL.md` trong `skills/engineering/` hoặc `skills/productivity/`. [Thiết lập dự án](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md) khi cần xác định nơi lưu ticket, nhãn, thuật ngữ và quyết định kiến trúc. [Ví dụ gọi từng bước](GOI-SKILL-THU-CONG.md#matt-pocock).

## UI và frontend

| Nguồn | Khi cần | Ngày&nbsp;thêm |
|---|---|---|
| [A2UI](https://a2ui.org/) | Đọc trước khi sửa UI theo workflow. Chỉ tích hợp A2UI cho giao diện do agent tạo lúc chạy. | 03‑12‑2026 |
| [Impeccable](https://github.com/pbakaus/impeccable) | Định hướng thiết kế, nhận xét luồng thao tác và rà chất lượng giao diện. | 16‑09‑2026 |
| [Webapp Testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Chạy luồng thật trên trình duyệt bằng Playwright và chụp ảnh. | 22‑12‑2026 |
| [Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | Rà bàn phím, nhãn, trạng thái focus và khả năng tiếp cận. | 22‑12‑2026 |
| [Unslop](https://github.com/heydamir/unslop) | Tìm phần trang trí thừa và chỗ khó đọc. | 22‑12‑2026 |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) | Kiểm tra HTML, CSS và Web API mà trình duyệt hỗ trợ. | 25‑11‑2026 |
| [The Replica](https://github.com/Jakeschincariol/replica-skill) | Chọn [bước cần dùng](GOI-SKILL-THU-CONG.md#the-replica) từ khảo sát đến kiểm thử và phát hành. | 04‑12‑2026 |
| [Anatomy](https://github.com/wheresryan22/anatomy) | Minh họa cơ chế bằng SVG tương tác, có thể dùng WebGL. | 22‑12‑2026 |
| [Pixelcore](https://github.com/xikhar/pixelcore) | Vẽ pixel art với [skill và thư viện WebGL2](https://github.com/xikhar/pixelcore/blob/main/skills/pixelcore/SKILL.md). | 22‑12‑2026 |

Theo [workflow](skills/project-coding-workflow/SKILL.md#project-coding--ideation-workflow), đọc `a2ui` trước khi sửa giao diện. Giữ component hiện có cho màn hình thường. Với UI mới, thống nhất thiết kế và duyệt bản thử trước khi triển khai đầy đủ. [Kiểm tra giao diện web](skills/project-coding-workflow/SKILL.md#thiết-kế-và-kiểm-chứng-giao-diện) bằng `webapp-testing` và `web-design-guidelines`. Nếu thiếu skill, dùng công cụ hiện có để kiểm tra tương đương và báo giới hạn.

Nếu đã chọn cài trực tiếp cho một dự án giao diện, xem từng lựa chọn dưới đây. Với Impeccable đã ghim, ưu tiên bản trong bảng chuẩn hoặc bản riêng của dự án.

```bash
npx skills add a2ui-project/a2ui --skill a2ui -a codex
npx impeccable install --providers=codex --scope=project
npx skills add anthropics/skills --skill webapp-testing -a codex
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a codex
npx skills add heydamir/unslop --skill unslop -a codex
npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance -a codex
npx skills add Jakeschincariol/replica-skill --skill replica-design -a codex
npx skills add wheresryan22/anatomy --skill anatomy -a codex
npx skills add xikhar/pixelcore --skill pixelcore -a codex
```

[Impeccable](https://github.com/pbakaus/impeccable#installation) dùng trình cài riêng. Kiểm tra phạm vi và hook trước khi đồng ý. Với The Replica, thay `replica-design` bằng [tên bước](GOI-SKILL-THU-CONG.md#the-replica). Xem thêm [A2UI](https://a2ui.org/get-help/) và [Unslop](https://github.com/heydamir/unslop#install). Thư viện dựng hình của Anatomy và Pixelcore đi cùng skill.

Modern Web Guidance cho phép tra cứu hoặc rà code cũ mà chưa cần cài skill.

```bash
npx modern-web-guidance@latest search "animate a dialog modal backdrop"
npx modern-web-guidance@latest legacy-scan .
```

### Cách cài khác cho giao diện

Chọn một cách cài Modern Web Guidance cho đúng agent. Trình hướng dẫn cần Node.js 22 trở lên. Kiểm tra phạm vi trước khi đồng ý cài plugin.

```bash
npx modern-web-guidance@latest install
```

```bash
# Antigravity CLI
agy plugin install https://github.com/GoogleChrome/modern-web-guidance

# Claude Code
claude plugin marketplace add GoogleChrome/modern-web-guidance
claude plugin install modern-web-guidance@googlechrome
```

[Unslop trong Codex](GOI-SKILL-THU-CONG.md#cài-unslop-trong-codex) có thêm cách cài bằng `skill-installer`. Với một dự án, ưu tiên bật riêng từ thư viện.

## Công cụ và dịch vụ

| Nguồn | Dùng khi | Hướng dẫn | Ngày&nbsp;thêm |
|---|---|---|---|
| [agent-desktop (Vercel Labs)](https://github.com/vercel-labs/agent-desktop) | Đọc và thao tác giao diện ứng dụng qua cây trợ năng. | [README](https://github.com/vercel-labs/agent-desktop/blob/main/README.md) | 05‑11‑2026 |
| [Agent Memory](https://github.com/rohitg00/agentmemory) | Lưu và tìm quyết định của dự án. | [Cài dịch vụ](https://github.com/rohitg00/agentmemory#install) · [Kết nối agent](https://github.com/rohitg00/agentmemory#other-agents) | 14‑10‑2026 |
| [graphify](https://github.com/Graphify-Labs/graphify) | Tra quan hệ giữa mã nguồn, tài liệu và dữ liệu. | [README](https://github.com/Graphify-Labs/graphify/blob/v8/README.md) | 28‑10‑2026 |
| [Context7](https://context7.com) | Tra tài liệu theo phiên bản thư viện. | [Tài liệu chính chủ](https://context7.com) | 29‑10‑2026 |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Xem DOM, console và yêu cầu mạng trong Chrome. | [README](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/README.md) | 29‑10‑2026 |
| [Playwright MCP](https://github.com/microsoft/playwright) | Thử luồng người dùng trên trình duyệt. | [Tài liệu chính chủ](https://github.com/microsoft/playwright-mcp) | 29‑10‑2026 |
| [REA](https://github.com/morluto/rea) | `reverse-engineer-anything` đối chiếu gói phát hành của DA-NAS khi mã nguồn chưa giải thích được khác biệt. | [Chỉ cài trong DA-NAS](DONG-BO.md#rea-cho-da-nas) · [Gọi tay](GOI-SKILL-THU-CONG.md#rea-cho-da-nas) | 31‑12‑2026 |

### Ứng dụng trên máy

Trên máy có giao diện, `agent-desktop` dùng cây trợ năng để nhận diện nút và ô nhập bằng `@ref`. Với ứng dụng Windows, kiểm tra [`agent-desktop-windows`](https://github.com/vercel-labs/agent-desktop/blob/main/skills/agent-desktop-windows/SKILL.md). Trên macOS, xem [`agent-desktop-macos`](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop-macos/SKILL.md). Với desktop Linux, xem [`agent-desktop-linux`](https://github.com/vercel-labs/agent-desktop/blob/main/skills/agent-desktop-linux/SKILL.md) và AT-SPI. Bỏ qua nhóm này trên máy chủ không có giao diện.

Nếu cần CLI mà máy chưa có, gói npm yêu cầu Node.js từ 18. Lệnh này cài CLI vào thư mục toàn cục của npm.

```bash
npm install -g agent-desktop@1.4.1
```

Xác nhận CLI đang chạy và đọc hướng dẫn tích hợp cho hệ điều hành hiện tại. Khi cần kiểm tra quyền trên máy được phép thao tác, dùng `agent-desktop status`. Tài liệu cài rời có thể khác bản đi kèm CLI.

```bash
agent-desktop --version
agent-desktop skills get desktop
agent-desktop skills get platform
```

Nếu agent chưa có skill, xem danh sách và chọn đúng mục cần dùng. Có thể thay `agent-desktop` sau `--skill` bằng tên bản hướng dẫn riêng cho hệ điều hành.

```bash
npx skills add vercel-labs/agent-desktop --list
npx skills add vercel-labs/agent-desktop --skill agent-desktop -a codex -g
```

Với Orca, kiểm tra các skill có sẵn như `orca-cli`, `orchestration` và `orca-computer-use` trước. Giữ bản do Orca quản lý và các liên kết còn dùng. Không lấy skill riêng của bot làm bản cài chung.

### Agent Memory

Cần dịch vụ đang chạy và [kết nối MCP của agent](https://github.com/rohitg00/agentmemory#other-agents). Các skill chỉ hướng dẫn cách dùng. Trước khi khởi chạy, kiểm tra [điều kiện cài đặt](https://github.com/rohitg00/agentmemory#install) gồm Node.js từ 20, npm và npx.

```bash
npx -y @agentmemory/agentmemory@latest
```

Trên [Windows](https://github.com/rohitg00/agentmemory#windows), làm theo hướng dẫn của phiên bản đang dùng. Trình cài hiện có thể tự tải bản `iii-engine` đã ghim. Chỉ cài thủ công khi cần và đối chiếu phiên bản cùng checksum. WSL2 dùng hướng dẫn Linux.

Nếu plugin đã cung cấp skill, bỏ qua bước cài trùng. Nếu chưa có, liệt kê rồi chọn các thao tác cần dùng. Ví dụ sau chỉ thêm hướng dẫn tra cứu cho dự án.

```bash
npx skills add rohitg00/agentmemory --list
npx skills add rohitg00/agentmemory --skill memory-discipline --skill recall -a codex
```

Muốn Codex và Antigravity cùng đọc quyết định của một dự án, kết nối cùng dịch vụ và dùng cùng mã dự án. Xem [cách đọc, ghi và xác nhận trước khi quên](GOI-SKILL-THU-CONG.md#agent-memory).

### Graphify

Nếu đã có `graphify-out/graph.json`, tra đồ thị trước khi đọc nhiều tệp. Đối chiếu kết quả với code. Đọc `GRAPH_REPORT.md` khi cần xem tổng quan.

```bash
graphify query "<câu hỏi>"                    # BFS/DFS lấy subgraph liên quan nhất
graphify path "<KháiNiệmA>" "<KháiNiệmB>"     # Tìm đường liên kết ngắn nhất giữa 2 thành phần
graphify explain "<KháiNiệm>"                 # Giải thích node và các kết nối lân cận
graphify section "<Tiêu đề>"                  # Trích đúng mục Markdown cần xem
```

Trong monorepo có đồ thị riêng từng ứng dụng, chạy tại thư mục ứng dụng hoặc truyền `--graph "<app>/graphify-out/graph.json"`, ví dụ `--graph "nplayer app/graphify-out/graph.json"`. Không chạy `graphify update .` ở gốc hoặc cài quy tắc mặc định trỏ vào đồ thị gốc.

<details>
<summary>Cài CLI, skill và hook nếu dự án cần</summary>

Tên gói Python là `graphifyy`, lệnh chạy là `graphify`. Chọn cách cài hoặc nâng cấp phù hợp với môi trường hiện tại. Kiểm tra bản ghim trước khi nâng cấp. Trên Windows, kiểm tra `PATH` của thư mục chứa `graphify.exe`.

Trên máy mới chọn **một** lệnh cài CLI, rồi kiểm tra phiên bản. Nếu đã cài, dùng trình quản lý hiện tại để nâng đến bản dự án chọn, tránh tạo CLI thứ hai trên `PATH`.

```bash
pipx install graphifyy==0.9.133
# hoặc: uv tool install graphifyy==0.9.133
graphify --version
```

Nếu chỉ cần dùng CLI thì dừng ở đây. Nếu cần skill, ưu tiên bản đã có đúng phiên bản. Với [Graphify 0.9.133](https://github.com/Graphify-Labs/graphify/tree/93060102f482ff4c757344187fe51b0192bdc3ad), chọn đúng **một** biến thể và kiểm tra tác động trước khi cài vào dự án.

| Khi cần | Lệnh và tác động |
|---|---|
| Bộ tài liệu Agents ở đường dẫn Codex quét trong repo | `graphify install --project --platform agents` ghi vào `.agents/skills/graphify/` |
| Tích hợp Codex riêng của Graphify | `graphify install --project --platform codex` ghi vào `.codex/skills/graphify/`, có thể sửa `AGENTS.md` và `.codex/hooks.json`. Chỉ dùng khi đã duyệt cả các thay đổi này |

Hai biến thể có tài liệu khác nhau. Bỏ `--project` chỉ khi chủ đích là cài ở phạm vi người dùng. Khi nâng, giữ đúng biến thể và phạm vi cũ. So sánh `SKILL.md`, `references/` và `.graphify_version`. Kiểm tra lại trong phiên mới trước khi [tạo đồ thị](GOI-SKILL-THU-CONG.md#graphify) từ thư mục cần phân tích.

Với repo đơn, xem hook và merge driver có sẵn trước khi quyết định bật đồng bộ tự động. `graphify hook install` có thể sửa `post-commit`, `post-checkout`, `post-merge` và `post-rewrite`. Kiểm tra trạng thái trước và sau khi cài.

```bash
graphify hook status
```

Nếu monorepo đồng bộ theo từng ứng dụng, giữ hook riêng của dự án. Chỉ cập nhật đồ thị của ứng dụng có thay đổi và giữ kết thúc dòng `LF` cho shell script trên Windows.

</details>

### Context7 và trình duyệt

Context7 tra tài liệu thư viện. Chrome DevTools MCP xem trạng thái trang đang mở. Playwright MCP chạy các bước như nhập biểu mẫu rồi kiểm tra kết quả. Chỉ cấu hình dịch vụ cần dùng, trên trình duyệt và dữ liệu được phép thử.

<details>
<summary>Ví dụ cấu hình MCP cho Antigravity và Codex</summary>

Với [Context7](https://github.com/upstash/context7), chọn trình thiết lập hoặc cấu hình thủ công. Kiểm tra xem đã có kết nối hay skill cùng tên chưa. Nếu dùng endpoint `https://mcp.context7.com/mcp`, làm theo hướng dẫn xác thực của dịch vụ.

```bash
npx ctx7 setup
```

Với Antigravity, ghép mục cần dùng vào `mcpServers` trong `~/.gemini/config/mcp_config.json`. Hai ví dụ là hai cấu hình riêng. Giữ các mục khác đang có.

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    }
  }
}
```

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp"]
    },
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

Với Codex, thêm khối tương ứng vào `~/.codex/config.toml` nếu chưa có.

```toml
[mcp_servers.context7]
command = "npx"
args = ["-y", "@upstash/context7-mcp"]
```

```toml
[mcp_servers.chrome-devtools]
command = "npx"
args = ["-y", "chrome-devtools-mcp"]

[mcp_servers.playwright]
command = "npx"
args = ["-y", "@playwright/mcp@latest"]
```

</details>

## Cập nhật danh mục

Sửa skill nội bộ trong `skills/<tên-skill>/`, gồm `SKILL.md` và các tệp đi kèm. Với nguồn ngoài, thêm liên kết, cách chọn và hướng dẫn của tác giả. [Cập nhật mốc đã đối chiếu](AGENTS.md) cùng ví dụ và mẫu khai báo có liên quan. Không chép repo ngoài vào đây hoặc thêm submodule.

Để đối chiếu lệnh cài toàn cục trên máy cũ, xem `git show 5b96b77b75021910a91b45064ff0b769572cff14:README.md` trong bản clone có lịch sử đó. Chỉ dùng bản cũ để nhận diện nguồn và phạm vi. [Quay lại bước kiểm kê](README.md#máy-đã-cài-theo-cách-cũ).
