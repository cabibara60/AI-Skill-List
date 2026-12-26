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

Dùng khi dự án muốn theo bản trong thư viện máy. Ví dụ dưới đây tạo liên kết cho `ducanh-code-rule`, **không ghim**. Kiểm tra cây nguồn khớp danh mục và không có sửa đổi riêng. Chạy tại gốc repo đích, sau khi xác nhận chưa có bản cùng tên ở cấp khác. Chỉ dùng thư mục do mình quản lý, không đi qua thư mục cha là liên kết. Các lệnh thêm đúng một đường dẫn vào [danh sách loại trừ cục bộ của Git](https://git-scm.com/docs/gitignore), có thể dùng chung giữa các worktree. Không loại trừ toàn bộ `.agents/skills/`.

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

**Windows** dùng [junction](https://learn.microsoft.com/powershell/module/microsoft.powershell.management/new-item) trên ổ cục bộ hỗ trợ. Nếu máy hoặc agent không hỗ trợ, dùng đường dẫn thủ công. Không tự nâng quyền.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $Name = 'ducanh-code-rule'
    $Src = Join-Path $Catalog "skills/$Name"
    $Dst = ".agents/skills/$Name"
    $Root = git rev-parse --show-toplevel
    if ($LASTEXITCODE -ne 0 -or (Get-Item -LiteralPath $Root).FullName -ne $PWD.Path) { throw 'Sai gốc dự án.' }
    if (!(Test-Path -LiteralPath "$Src/SKILL.md" -PathType Leaf)) { throw 'Thiếu nguồn.' }
    foreach ($Parent in @('.agents', '.agents/skills')) {
        $Dir = Get-Item -LiteralPath $Parent -Force -ErrorAction SilentlyContinue
        if ($Dir -and (!$Dir.PSIsContainer -or ($Dir.Attributes -band [IO.FileAttributes]::ReparsePoint))) { throw 'Kiểm tra thư mục cha.' }
    }
    $Tracked = git ls-files -- $Dst
    if ($LASTEXITCODE -ne 0 -or $Tracked) { throw 'Kiểm tra bản trong Git.' }
    New-Item -ItemType Directory -Path '.agents/skills' -Force | Out-Null
    if (Get-ChildItem -LiteralPath '.agents/skills' -Force | Where-Object Name -eq $Name) { throw 'Đích đã tồn tại.' }
    $Exclude = git rev-parse --git-path info/exclude
    if ($LASTEXITCODE -ne 0) { throw 'Thiếu đường dẫn loại trừ.' }
    git check-ignore -q -- $Dst
    if ($LASTEXITCODE -eq 1) { Add-Content -LiteralPath $Exclude -Encoding ascii -Value "`n/$Dst" }
    git check-ignore -q -- $Dst
    if ($LASTEXITCODE -ne 0) { throw 'Git chưa bỏ qua liên kết.' }
    New-Item -ItemType Junction -Path $Dst -Target $Src | Out-Null
    if (!(Test-Path -LiteralPath "$Dst/SKILL.md" -PathType Leaf)) { throw 'Kiểm tra lại junction.' }
    git status --short -- $Dst
}
```

Nếu đích đã có, dừng và kiểm tra bản đó. Sau khi bật, `git status` ở trên phải trống. Kiểm tra lại trong phiên mới ở dự án và ở một thư mục ngoài dự án. Khi gỡ, đối chiếu loại liên kết và đích thật trước. Chỉ gỡ chính liên kết, giữ thư mục nguồn. Xóa đúng dòng loại trừ vừa thêm khi không còn worktree nào cần nó.

### Khi dự án phải giữ bản riêng

Ghép những dòng phù hợp từ [mẫu AGENTS.md](mau/AGENTS.md) vào tài liệu hiện tại. Điều chỉnh tên, nguồn, bản ghim, điều kiện sử dụng và phần sửa riêng. Nếu được phép phân phối, đưa thư mục thật kèm tài liệu, script và giấy phép vào Git. Với bản đã liên kết, gỡ liên kết theo bước trên **trước khi sao chép**. Kiểm tra `git check-ignore -v`, `git status --short` và `git diff --cached --summary` trước khi commit. Không stage liên kết máy, tệp khóa cá nhân hoặc cache. Không bỏ qua tệp khóa mà dự án đã chọn quản lý.

## Đồng bộ và nâng cấp

Các lệnh Git dưới đây dùng được cả trong Bash, Zsh và PowerShell sau khi đặt biến như ở đầu trang. PowerShell không phân biệt hoa thường trong tên biến. Nếu dùng đường dẫn khác, đặt biến trỏ đúng bản clone.

```bash
git -C "$catalog" status --short --branch
git -C "$catalog" fetch origin main
git -C "$catalog" diff --stat HEAD origin/main -- DANH-MUC.md skills/
```

1. Kiểm tra đang ở `main`, đúng nguồn và không có thay đổi riêng. Tìm các dự án còn liên kết vào `catalog/skills/`. **Cập nhật clone sẽ đổi ngay nội dung ở mọi liên kết đó.** Nếu chưa thể nâng tất cả, thử bản mới trong thư mục khác và giữ bản cũ tại chỗ.
2. Khi đã sẵn sàng, chạy `git -C "$catalog" merge --ff-only origin/main`. Đối chiếu `git -C "$catalog" rev-parse HEAD origin/main` để xác nhận hai mã giống nhau. Nếu lịch sử phân kỳ hoặc có commit riêng, dừng để đối chiếu. Không reset hoặc chép đè. Với nguồn ngoài, lấy bản mới vào thư mục riêng, so sánh nội dung và giữ bản đang dùng để hoàn tác.
3. Với skill do CLI hay plugin quản lý, dùng đúng trình quản lý, phạm vi và bản đã chọn. Kiểm tra riêng tài liệu, CLI, engine, hook, tệp khóa và cấu hình. Tránh chạy trình cài chỉ vì một lệnh kiểm tra báo khác phiên bản.
4. Với bản tùy chỉnh, đối chiếu ba phần gồm bản gốc cũ, thay đổi của dự án và bản mới. Chỉ chuyển các thay đổi cần thiết qua review của dự án. Cập nhật khai báo sau khi kiểm chứng.
5. [Kiểm tra lại](#kiểm-tra-trong-dự-án) trong phiên mới. Nếu lỗi, trỏ lại bản cũ hoặc khôi phục bản sao và tệp khóa. Chỉ dọn bản cũ, cache đã xác nhận không còn dùng sau khi thử lại. Giữ dữ liệu dự án, đồ thị và bản sao lưu còn cần.
