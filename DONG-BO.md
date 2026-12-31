# Dùng cùng danh mục trên nhiều máy

[Chọn phạm vi](README.md) · [Phiên bản chuẩn](DANH-MUC.md#phiên-bản-chuẩn) · [Mẫu dự án](mau/AGENTS.md) · [Gọi tay](GOI-SKILL-THU-CONG.md)

Ví dụ dùng Git và Codex. Chạy trên máy thực sự chạy agent. Nếu mở từ macOS nhưng agent làm việc trên HomeServer, kiểm tra thư viện và CLI trên HomeServer. Mỗi checkout hoặc worktree cần được kiểm tra riêng.

## Chuẩn bị thư viện

Chọn một thư mục ngoài các dự án và ngoài đường dẫn agent tự quét. Nếu máy đã có thư viện, dùng lại vị trí hiện tại. Giữ các bộ có sẵn trong thư mục con theo ngày và kiểm tra nơi đang trỏ tới trước khi chuyển. Tên và biến dưới đây chỉ là quy ước cục bộ.

| Máy | Thư viện ví dụ | Thư mục Codex dùng chung |
|---|---|---|
| HomeServer Linux | `$HOME/.local/share/ai-skill-list` | `$HOME/.agents/skills` |
| macOS | `$HOME/Library/Application Support/AI-Skill-List` | `$HOME/.agents/skills` |
| Windows, PowerShell | `$env:LOCALAPPDATA\AI-Skill-List` | `$HOME\.agents\skills` |

Trong mỗi terminal mới, đặt lại biến thư viện. Thư mục `catalog` chứa bản clone của AI-Skill-List. Chỉ chạy lệnh clone khi đích chưa có. Nếu đã có, kiểm tra `git remote -v` tại đó rồi [đồng bộ](#đồng-bộ-và-nâng-cấp).

**Linux hoặc macOS** dùng Bash hoặc Zsh.

```bash
library="$HOME/.local/share/ai-skill-list"
if [ "$(uname -s)" = Darwin ]; then
  library="$HOME/Library/Application Support/AI-Skill-List"
fi
catalog="$library/catalog"
```

```bash
mkdir -p "$library" &&
git clone https://github.com/cabibara60/AI-Skill-List.git "$catalog"
```

**Windows** dùng PowerShell với Git trên PATH.

```powershell
$Library = Join-Path $env:LOCALAPPDATA 'AI-Skill-List'
$Catalog = Join-Path $Library 'catalog'
```

```powershell
New-Item -ItemType Directory -Path $Library -Force -ErrorAction Stop | Out-Null
git clone https://github.com/cabibara60/AI-Skill-List.git $Catalog
if ($LASTEXITCODE -ne 0) { throw 'Clone thất bại, kiểm tra đích.' }
```

Các skill nội bộ nằm ở `catalog/skills/<tên>/`. Với nguồn ngoài, lấy đúng thư mục ở [bảng phiên bản](DANH-MUC.md#phiên-bản-chuẩn), giữ nguyên tệp đi kèm và giấy phép. Có thể dùng bản clone theo phiên bản để thử hoặc đọc tay. Ví dụ dưới đây chạy **một lần** trong thư viện trên mỗi máy. Chạy từng dòng, dừng khi có lỗi hoặc đích đã tồn tại.

```bash
cd "$library"
git clone --no-checkout https://github.com/mattpocock/skills.git matt-688f28b1fffc
git -C matt-688f28b1fffc switch --detach 688f28b1fffc493a91d0d92f4a41ec1a8a853194
git -C matt-688f28b1fffc rev-parse HEAD
```

Trên Windows dùng `Set-Location -LiteralPath $Library` thay dòng `cd`. Kiểm tra SHA in ra trước khi đọc `matt-688f28b1fffc/skills/engineering/setup-matt-pocock-skills/SKILL.md`. Chỉ định đường dẫn này trong chat khi muốn dùng một lần. Không cần thêm cả bộ Matt Pocock vào dự án. Trở về thư mục dự án trước bước tiếp theo.

## Kiểm tra trong dự án

Nếu đã clone AI-Skill-List, tại thư mục ứng dụng đặt `AI_SKILL_LIST` trỏ tới bản clone. Bash hoặc Zsh dùng `export AI_SKILL_LIST="$catalog"`, PowerShell dùng `$env:AI_SKILL_LIST = $Catalog`. Chạy [công cụ chỉ đọc](KIEM-TRA.md) rồi đối chiếu các bước bên dưới. Chuyển máy thì đặt lại biến. Giữ đường dẫn cá nhân ngoài Git.

1. Chạy `git rev-parse --show-toplevel` và `git status --short --branch`. Xác nhận đúng máy, nhánh, worktree và thư mục con của ứng dụng. Đọc `AGENTS.md` áp dụng cho phần việc. Trong [Codex](https://developers.openai.com/codex/guides/agents-md/), `AGENTS.override.md` được xét trước `AGENTS.md` cùng cấp. Nếu có nhiều cấp, kiểm tra cả quy tắc gần thư mục làm việc.
2. Đối chiếu tên trong `SKILL.md`, nguồn, phiên bản, đường dẫn thật, tệp khóa, plugin và cấu hình tắt skill. [Codex](https://developers.openai.com/codex/skills/) tìm `.agents/skills/` từ thư mục làm việc lên gốc repo và có phạm vi người dùng. Nhiều bản cùng tên có thể cùng xuất hiện. Chọn đúng bản dự án chỉ định, không suy ra từ tên.
3. Mở phiên mới ở đúng thư mục. Kiểm tra menu `/skills` hoặc gõ `$` trong Codex. Với agent khác, dùng menu và đường dẫn của agent đó. Đề nghị agent nêu nguồn và tóm tắt một quy tắc trong bản đã chọn. Nếu chưa chứng minh được bản nào đang nạp, ghi **chưa xác minh**.
4. Kiểm tra riêng CLI, engine, quyền và dữ liệu cần dùng. Ví dụ, `graphify --version` phải khớp `.graphify_version` của bản skill thực tế. `graphify hook status` kiểm tra hook Git, còn `graphify-out/graph.json` thuộc từng ứng dụng. Với agent-desktop dùng `agent-desktop --version` và `agent-desktop skills get platform`. Không chạy tác vụ có tác dụng phụ để thử tên skill.

| Kết quả | Dấu hiệu | Việc tiếp theo |
|---|---|---|
| Dùng được trong phiên | Agent nhận đúng bản, đọc được tài liệu và đủ phụ thuộc cho bước cần làm | Gọi theo [ví dụ](GOI-SKILL-THU-CONG.md). Ghi riêng những lệnh chưa chạy |
| Chỉ có trên máy | Có tệp trong thư viện hoặc ở phạm vi khác, nhưng phiên này không nhận | Đọc tay theo đường dẫn nếu được chỉ định, hoặc bật riêng cho dự án khi cần |
| Chưa cài | Đã kiểm tra các nguồn liên quan mà vẫn thiếu skill | Tra danh mục, báo phần thiếu trước khi cài |
| Lệch bản hoặc bị chặn | Trùng tên, link hỏng, bị tắt, thiếu công cụ hoặc bản ghim khác chuẩn | Nêu cả bản yêu cầu và bản tìm thấy. Giữ tùy chỉnh, không âm thầm chọn bản khác |

**Ví dụ kiểm tra đường dẫn** ở gốc dự án, sau khi đặt biến ở trên. Thay tên để kiểm tra mục khác. Đích có tệp chưa chứng minh agent đã nạp.

```bash
name=ducanh-code-rule
for dir in ".agents/skills/$name" "$HOME/.agents/skills/$name" "$catalog/skills/$name"; do
  if [ -r "$dir/SKILL.md" ]; then
    (cd "$dir" && pwd -P)
  elif [ -L "$dir" ]; then
    printf 'Liên kết cần kiểm tra: %s\n' "$dir"
  fi
done
git -C "$catalog" rev-parse "HEAD:skills/$name"
git -C "$catalog" status --short -- "skills/$name"
```

```powershell
$Name = 'ducanh-code-rule'
foreach ($Dir in @(".agents/skills/$Name", "$HOME/.agents/skills/$Name", "$Catalog/skills/$Name")) {
    $Item = Get-Item -LiteralPath $Dir -Force -ErrorAction SilentlyContinue
    if ($Item) {
        $Item | Format-List FullName, LinkType, Target
        Test-Path -LiteralPath (Join-Path $Dir 'SKILL.md') -PathType Leaf
    }
}
git -C $Catalog rev-parse "HEAD:skills/$Name"
git -C $Catalog status --short -- "skills/$Name"
```

## Bật một skill cho một dự án

Ưu tiên [bản riêng trong Git](#khi-dự-án-phải-giữ-bản-riêng) cho skill cả nhóm cần sau khi clone. Khi chỉ dùng một lần, [đọc theo đường dẫn](GOI-SKILL-THU-CONG.md#gọi-từ-thư-viện). Trên Windows, tránh tạo junction trong worktree. Git có thể ghi xuyên qua junction vào thư viện chung khi nhánh đến chứa tệp ở cùng đường dẫn, kể cả khi `git status` sạch.

Ví dụ POSIX dưới đây dành cho dự án muốn theo một bản trong thư viện, **không ghim**. Kiểm tra cây nguồn khớp danh mục, không có sửa đổi riêng hay bản cùng tên ở cấp khác. Chạy ở gốc dự án và chỉ dùng thư mục mình quản lý. [Loại trừ cục bộ của Git](https://git-scm.com/docs/gitignore) có thể tác động mọi worktree. Không loại trừ toàn bộ `.agents/skills/`. Kiểm tra nhánh sắp chuyển như bên dưới trước khi dùng liên kết.

**Linux và macOS**

```bash
(
  set -eu
  name=ducanh-code-rule
  src="$catalog/skills/$name"
  dst=".agents/skills/$name"
  test "$(pwd -P)" = "$(git rev-parse --show-toplevel)"
  test -r "$src/SKILL.md"
  test ! -L .agents && test ! -L .agents/skills || exit 1
  test ! -e "$dst" && test ! -L "$dst" || exit 1
  tracked=$(git ls-files -- "$dst")
  test -z "$tracked"
  mkdir -p .agents/skills
  exclude=$(git rev-parse --git-path info/exclude)
  if ! git check-ignore -q -- "$dst"; then
    printf '\n/%s\n' "$dst" >> "$exclude"
  fi
  git check-ignore -q -- "$dst"
  ln -s "$src" "$dst"
  test -r "$dst/SKILL.md"
  git status --short -- "$dst"
)
```

Nếu đích đã có, dừng và kiểm tra bản đó. Sau khi bật, kiểm tra lại trong và ngoài dự án ở phiên mới. Gỡ đúng liên kết khi cần, giữ nguyên nguồn.

### Trước khi cập nhật dự án có liên kết cũ

Chạy ở gốc dự án đích. Sau khi fetch, thay `origin/main` bằng **đúng nhánh hoặc mã commit sắp nhận**. Kiểm tra mọi đường dẫn đang liên kết, kể cả thư mục cha. Ví dụ sau chạy được trong PowerShell và Bash.

```bash
git worktree list
git ls-tree -r --name-only origin/main -- .agents/skills
git check-ignore -v -- .agents/skills/ducanh-code-rule/SKILL.md
git status --short --ignored -- .agents/skills/ducanh-code-rule
```

Nếu nhánh đến có tệp trùng đường dẫn, hoặc chưa chắc nhánh nào sẽ được áp dụng, **gỡ liên kết trước** khi pull, merge hoặc chuyển nhánh. Không dựa vào `--ff-only` hay `info/exclude` để bảo vệ bản chung. Sao lưu ở ngoài đường dẫn tự quét nếu có thay đổi riêng. Khi không thể đối chiếu an toàn, dùng một checkout sạch khác.

Trên Windows, kiểm tra bằng PowerShell. Ví dụ chỉ gỡ **junction cũ đã xác nhận** trỏ đúng vào `$Catalog`. Dùng khi đã quyết định gỡ. Với đích khác, dừng để đối chiếu. Không xóa đệ quy hay xóa tệp bên trong liên kết.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $Root = git rev-parse --show-toplevel
    if ($LASTEXITCODE -ne 0 -or (Get-Item -LiteralPath $Root).FullName -ne $PWD.Path) { throw 'Sai gốc dự án.' }
    $Name = 'ducanh-code-rule'
    $Src = Get-Item -LiteralPath (Join-Path $Catalog "skills/$Name") -Force
    foreach ($Parent in @('.agents', '.agents/skills')) {
        $Dir = Get-Item -LiteralPath $Parent -Force
        if (!$Dir.PSIsContainer -or ($Dir.Attributes -band [IO.FileAttributes]::ReparsePoint)) { throw 'Kiểm tra thư mục cha.' }
    }
    $Dst = Join-Path $PWD ".agents/skills/$Name"
    $Link = Get-Item -LiteralPath $Dst -Force
    if ($Link.LinkType -ne 'Junction' -or @($Link.Target).Count -ne 1 -or @($Link.Target)[0] -ne $Src.FullName) { throw 'Giữ nguyên đích.' }
    if (!(Test-Path -LiteralPath (Join-Path $Src.FullName 'SKILL.md') -PathType Leaf)) { throw 'Kiểm tra nguồn.' }
    [IO.Directory]::Delete($Link.FullName, $false)
    if ((Test-Path -LiteralPath $Dst) -or !(Test-Path -LiteralPath $Src.FullName -PathType Container)) { throw 'Kiểm tra lại liên kết và nguồn.' }
}
```

Trên Linux và macOS, kiểm tra bằng `readlink` và chỉ gỡ chính symlink đã xác nhận bằng `unlink` (đường dẫn không có dấu `/` cuối). Không tái tạo link nếu nhánh mới đã có bản riêng.

### Khi dự án phải giữ bản riêng

Ghép những dòng phù hợp từ [mẫu AGENTS.md](mau/AGENTS.md) vào tài liệu hiện tại. Điều chỉnh tên, nguồn, bản ghim, điều kiện sử dụng và phần sửa riêng. Nếu được phép phân phối, đưa thư mục thật kèm tài liệu, script và giấy phép vào Git. Với bản đã liên kết, [gỡ liên kết](#trước-khi-cập-nhật-dự-án-có-liên-kết-cũ) **trước khi sao chép**.

Kiểm tra `git check-ignore -v -- .agents/skills/ducanh-code-rule/SKILL.md`. Nếu tệp thật bị ẩn, xem `git rev-parse --git-path info/exclude` và các worktree khác. Xóa đúng dòng mình thêm khi không còn nơi nào cần. Nếu phải giữ dòng đó, chỉ sau khi xác minh thư mục thật, có quyền đưa vào Git và đã rà từng tệp, có thể stage từng đường dẫn bằng `git add -f -- .agents/skills/ducanh-code-rule/SKILL.md` và các tệp đi kèm tương ứng. Không dùng `-f` trên cả thư mục.

Trước khi commit, đối chiếu `git diff --cached --summary`, `git diff --cached --name-only` và giấy phép. Không stage liên kết máy, tệp khóa cá nhân hay cache. Giữ tệp khóa do dự án quản lý. Sau khi commit, [kiểm tra với `--portable`](KIEM-TRA.md#kiểm-tra-trước-khi-chuyển-máy) ở worktree cần dùng.

## REA cho DA-NAS

Đây là bước tự chọn, chỉ ở gốc worktree `DucAnh28/DA-NAS`. Bỏ qua khi đồng bộ chung hoặc làm việc ở dự án khác. Sau khi [đặt biến thư viện](#kiểm-tra-trong-dự-án), chọn một lệnh chỉ đọc theo máy.

```powershell
py -3 -B "$env:AI_SKILL_LIST/scripts/skill-check.py" --project . --profile da-nas --no-user --verbose
```

```bash
python3 -B "$AI_SKILL_LIST/scripts/skill-check.py" --project . --profile da-nas --no-user --verbose
```

Nếu dùng [bí danh SSH đã xác minh](KIEM-TRA.md#chọn-theo-công-việc), thêm `--github-ssh-alias <bí-danh>` vào mỗi lệnh kiểm tra. Chỉ tiếp tục khi `origin` hai chiều đúng dự án và kết quả có đúng một mục `reverse-engineer-anything`. Nếu đã có bản cùng tên, đối chiếu nguồn, bản ghim và tùy chỉnh, không ghi đè. Giữ các tệp khóa hiện có. Không chạy `rea setup`, `npx ...@latest` hay trình cài toàn cục.

**Nếu chỉ cần hướng dẫn**, lấy đúng [thư mục tại commit đã ghim](DANH-MUC.md#mốc-cho-các-bộ-kiểm-tra) của `morluto/rea`. Chép `SKILL.md`, cả `references/` và `LICENSE` ở gốc nguồn vào `.agents/skills/reverse-engineer-anything/`. Dùng thư mục thật trong dự án, kiểm tra cả thư mục cha để tránh ghi qua liên kết. Nếu cần cả CLI hoặc MCP, lấy hướng dẫn từ gói bên dưới để chỉ tải một lần.

**Khi cần CLI hoặc MCP**, dùng npm và Node.js thỏa `^22.23.4 || ^24.22.1 || >=26.12.1` theo [package.json](https://github.com/morluto/rea/blob/b945c9c83362fc49e12082378d09f77b2a386544/package.json). Chỉ thực hiện các bước cài sau khi được phép trên máy mới.

1. Kiểm tra `git check-ignore -v -- .local/tools/rea .local/tmp/rea-7.2.0` và phạm vi Graphify. Chỉ tạo hai thư mục mới khi đã xác nhận đường dẫn thật trong dự án, ngoài Git và đồ thị. Nếu một trong hai đã tồn tại, dừng để đối chiếu. Trong tiến trình riêng, đặt `TEMP`, `TMP`, `TMPDIR` vào đường dẫn tuyệt đối của `.local/tmp/rea-7.2.0/`, `npm_config_cache` và `npm_config_logs_dir` vào hai thư mục con riêng. Dừng nếu không cô lập được.
2. Từ gốc dự án, lấy đúng gói. Đối chiếu SHA-512 dạng Base64 của tệp nén với `dist.integrity` trong [metadata npm 7.2.0](https://registry.npmjs.org/rea-agents/7.2.0) trước khi giải nén.

   ```bash
   npm pack rea-agents@7.2.0 --ignore-scripts --pack-destination .local/tmp/rea-7.2.0
   ```

3. Giải nén nội dung `package/` vào `.local/tools/rea/`. Kiểm tra `package.json` ngay tại đó ghi `rea-agents` bản `7.2.0`. Với [npm 12](https://docs.npmjs.com/cli/v12/configuring-npm/package-lock-json/#npm-shrinkwrapjson), đổi tên `npm-shrinkwrap.json` thành `package-lock.json` chỉ trong bản vừa giải nén. Từ gốc dự án chạy lệnh sau để bỏ qua script cài đặt và phụ thuộc tùy chọn. Một số tính năng cần thư viện riêng theo hệ điều hành có thể không dùng được.

   ```bash
   npm ci --prefix .local/tools/rea --ignore-scripts --omit=dev --omit=optional --no-audit --no-fund
   ```

4. Nếu chưa có skill, chỉ lấy `skills/reverse-engineer-anything/` và `LICENSE` từ gói, chép như trên. Giữ giấy phép và `THIRD_PARTY_NOTICES.md` trong bản cài. Dọn đúng thư mục tạm vừa tạo sau khi dùng.

**Kiểm tra từng phần trên máy mới**

- Với cả hai cách lấy skill, chạy lại lệnh đầu với `--skill reverse-engineer-anything` thay `--profile da-nas`. [Danh mục](catalog.json) nhận hai mã blob `SKILL.md` theo thứ tự Git và npm vì bản đóng gói bổ sung metadata. `FILES` chỉ xác nhận tệp hướng dẫn. Mở phiên mới, kiểm tra đúng đường dẫn và [chỉ gọi tay](GOI-SKILL-THU-CONG.md#rea-cho-da-nas).
- Khi đã tin cậy và được phép chạy CLI, kiểm tra bằng `node .local/tools/rea/scripts/rea.mjs --version`. Cô lập thư mục tạm, cache và log trong `.local/tmp/` cho từng lần chạy CLI và MCP. Không cài thêm công cụ phân tích.
- Nếu cần MCP, chỉ cấu hình stdio trong dự án với Node.js, đường dẫn tuyệt đối tới `scripts/rea.mjs` của bản cục bộ và đối số `mcp`. Đặt thư mục làm việc tại gốc DA-NAS. Kiểm tra kết nối trong phiên mới. Nếu agent không hỗ trợ cấu hình theo dự án thì bỏ qua MCP.

## Đồng bộ và nâng cấp

Các lệnh Git dưới đây dùng được cả trong Bash, Zsh và PowerShell sau khi đặt biến như ở đầu trang. PowerShell không phân biệt hoa thường trong tên biến. Nếu dùng đường dẫn khác, đặt biến trỏ đúng bản clone.

```bash
git -C "$catalog" status --short --branch
git -C "$catalog" fetch origin main
git -C "$catalog" diff --stat HEAD origin/main -- DANH-MUC.md DONG-BO.md catalog.json profiles/ scripts/ skills/
```

1. Kiểm tra đang ở `main`, đúng nguồn và không có thay đổi riêng. Tìm các dự án còn liên kết vào `catalog/skills/`. **Cập nhật clone sẽ đổi ngay nội dung ở mọi liên kết đó.** Nếu chưa thể nâng tất cả, thử bản mới trong thư mục khác và giữ bản cũ tại chỗ.
2. Khi đã sẵn sàng, chạy `git -C "$catalog" merge --ff-only origin/main`. Đối chiếu `git -C "$catalog" rev-parse HEAD origin/main` để xác nhận hai mã giống nhau. Nếu lịch sử phân kỳ hoặc có commit riêng, dừng để đối chiếu. Không reset hoặc chép đè. Với nguồn ngoài, lấy bản mới vào thư mục riêng, so sánh nội dung và giữ bản đang dùng để hoàn tác.
3. Chỉ đồng bộ những mục đã chọn. Khi xử lý hàng loạt, bỏ qua mục có `project_repo` như [REA cho DA-NAS](#rea-cho-da-nas). Với skill do CLI hay plugin quản lý, dùng đúng trình quản lý, phạm vi và bản đã chọn. Kiểm tra riêng tài liệu, CLI, engine, hook, tệp khóa và cấu hình. Tránh chạy trình cài chỉ vì một lệnh kiểm tra báo khác phiên bản.
4. Với bản tùy chỉnh, đối chiếu ba phần gồm bản gốc cũ, thay đổi của dự án và bản mới. Chỉ chuyển các thay đổi cần thiết qua review của dự án. Cập nhật khai báo sau khi kiểm chứng.
5. [Kiểm tra lại](#kiểm-tra-trong-dự-án) trong phiên mới. Nếu lỗi, trỏ lại bản cũ hoặc khôi phục bản sao và tệp khóa. Chỉ dọn bản cũ, cache đã xác nhận không còn dùng sau khi thử lại. Giữ dữ liệu dự án, đồ thị và bản sao lưu còn cần.
