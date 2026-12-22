# AI-Skill-List

Danh mục skill và công cụ mở rộng (MCP) dùng cho các AI coding agent (Codex, Antigravity/Gemini, Claude Code, Cursor...). Repo lưu **skill tự tạo & tối ưu riêng** trong `skills/`; skill từ dự án khác chỉ có link nguồn và hướng dẫn cài, không dùng submodule hay sao chép cả repo bên ngoài.

---

## Cách gọi skill nhanh

[Xem hướng dẫn gọi skill thủ công và ví dụ có thể sao chép](GOI-SKILL-THU-CONG.md) · [Chọn skill UI theo công việc](#ui-và-frontend)

Cứ mô tả kết quả bạn muốn. Khi skill đã cài, agent hỗ trợ tự chọn skill và yêu cầu khớp với mô tả, AI có thể tự dùng. Nếu muốn chỉ định chính xác skill, gõ `$tên-skill` trong Codex rồi thêm yêu cầu.

| Mình muốn | Ví dụ câu nhắn | Skill thường dùng |
|---|---|---|
| Tìm và sửa lỗi | “Xem vì sao API đặt hàng trả 500, giải thích nguyên nhân rồi sửa giúp anh.” | `systematic-debugging` |
| Làm rõ ý tưởng | “Anh muốn thêm nhắc lịch. Hỏi anh những gì còn thiếu rồi đề xuất cách làm.” | `brainstorming`, `grilling` |
| Để agent chính triển khai plan | “Plan chốt rồi. Em tự triển khai từng bước rồi chạy test nhé.” | `executing-plans` |
| Tự làm để học | “Hướng dẫn anh từng bước. Đợi anh làm xong mỗi bước rồi mới tiếp.” | Agent hướng dẫn theo tác vụ |
| Giao từng task rồi review | “Dùng `$subagent-driven-development` để giao từng task trong plan này và review ngay sau mỗi task.” | `subagent-driven-development`, khi yêu cầu giao việc rõ |
| Giao một ticket cho worker Orca | “`$orca-loop task` Triển khai ticket này và kiểm chứng bằng test.” | `orca-loop`, gọi tay |

**AI tự dùng** nghĩa là AI có thể chọn theo yêu cầu. **Gọi tay** nghĩa là bạn chủ động chỉ định skill khi muốn chạy quy trình đó. Với việc giao cho subagent hoặc worker, hãy nói rõ bạn muốn giao việc ở tác vụ hiện tại. **Công cụ** là CLI, MCP hoặc nguồn tham khảo dùng theo tình huống trong bảng.

---

## 1. Skill tự tạo & Tối ưu hóa nội bộ

| Skill | Nội dung | Tệp chính | Khi nào AI tự dùng / gọi tay | Ví dụ câu nhắn |
|---|---|---|---|---|
| `project-coding-workflow` | Luồng làm việc chuẩn hóa toàn diện từ lúc **lên ý tưởng** đến **viết base code**: 3 tuyến xử lý (Fast Path, Ideation & Discovery, Base Code 5 bước). Kết hợp tinh hoa ECC, Ponytail và các skill cốt lõi. | [SKILL.md](skills/project-coding-workflow/SKILL.md) | **AI tự dùng** khi lên ý tưởng, [review đặc tả](skills/project-coding-workflow/SKILL.md#phạm-vi-và-bằng-chứng), lập kế hoạch hoặc triển khai thay đổi trong dự án. | Tính năng đổi địa chỉ giao hàng đã chốt. Em khảo sát code rồi triển khai theo workflow nhé. |
| `ducanh-code-rule` | Viết, sửa và refactor code **đa ngôn ngữ** (áp dụng cho mọi ngôn ngữ/stack theo cấu trúc project đang mở); ưu tiên tái sử dụng code hiện có, chia module/feature đúng trách nhiệm, giữ code đơn giản, dễ mở rộng và dùng design pattern có mục đích. | [SKILL.md](skills/ducanh-code-rule/SKILL.md) | **AI tự dùng** khi viết, sửa hoặc refactor code ở mọi ngôn ngữ/stack. | Refactor OrderService theo cấu trúc hiện có, ưu tiên tái sử dụng helper sẵn có và tách đúng trách nhiệm. |
| `sql-query-tuning` | Tối ưu hóa Database & SQL (lấy cảm hứng từ ECC `database-reviewer`): Diệt triệt để N+1 queries, tối ưu hóa Indexing (Leftmost Prefix, Covering Index), Keyset pagination, tối giản Transaction. | [SKILL.md](skills/sql-query-tuning/SKILL.md) | **AI tự dùng** khi sửa truy vấn, index, phân trang hoặc xử lý N+1. | Trang đơn hàng bị chậm. Em xem query, kiểm tra N+1 và đề xuất index. |
| `security-audit` | Rà soát bảo mật & quét lỗ hổng theo chuẩn OWASP Top 10 và ECC AgentShield: Diệt SQL Injection, chống BOLA/IDOR (truy cập trái phép đối tượng), ngăn lộ lọt Secret/Credential, che mờ log dữ liệu nhạy cảm. | [SKILL.md](skills/security-audit/SKILL.md) | **AI tự dùng** khi rà soát thay đổi liên quan đến dữ liệu đầu vào, phân quyền, secret hoặc log. | Rà soát endpoint xem người dùng có đọc được đơn hàng của tài khoản khác không. |
| `conventional-commits` | Quy chuẩn viết Git Commit Message theo chuẩn Conventional Commits 1.0.0 (`feat:`, `fix:`, `refactor:`, `perf:`, `chore:`...), cam kết commit nguyên tử (Atomic Commit), thể mệnh lệnh. | [SKILL.md](skills/conventional-commits/SKILL.md) | **AI tự dùng** khi bạn yêu cầu soạn commit message hoặc tạo commit. | Viết commit message Conventional Commits cho diff này. |
| `orca-loop` | Điều phối worker Orca đa nền tảng (chế độ `task` / `batch`) có kiểm chứng build/test thật, review độc lập 3 trục và quy chuẩn code cá nhân; chỉ kích hoạt thủ công khi gọi trực tiếp. | [SKILL.md](skills/orca-loop/SKILL.md) | **Gọi tay** bằng `$orca-loop` khi muốn giao ticket cho worker Orca và theo dõi vòng sửa, review, kiểm chứng. | `$orca-loop task` Triển khai ticket này và chạy test. |

---

### Cài đặt Skill tự tạo bằng Skills CLI

Cần Node.js/npm để chạy `npx`. Cài trực tiếp từ repo này cho Codex hoặc Antigravity:

```bash
# Cài lẻ từng skill
npx skills add cabibara60/AI-Skill-List --skill project-coding-workflow -a codex -g
npx skills add cabibara60/AI-Skill-List --skill sql-query-tuning -a codex -g
npx skills add cabibara60/AI-Skill-List --skill security-audit -a codex -g
npx skills add cabibara60/AI-Skill-List --skill conventional-commits -a codex -g
npx skills add cabibara60/AI-Skill-List --skill ducanh-code-rule -a codex -g
npx skills add cabibara60/AI-Skill-List --skill orca-loop -a codex -g
```

> **Mẹo:** Thay `-a codex` bằng `-a antigravity` (hoặc `-a claude-code`, `-a cursor`). Bỏ `-g` nếu chỉ muốn cài riêng trong phạm vi project hiện tại.

Ví dụ cài workflow cùng các skill nội bộ liên quan từ bản clone

```bash
git clone https://github.com/cabibara60/AI-Skill-List.git
cd AI-Skill-List
npx skills add . --skill project-coding-workflow --skill ducanh-code-rule --skill sql-query-tuning --skill security-audit --skill conventional-commits -a codex -g
```

---

## 2. Quy trình chuẩn khi làm việc với Code Dự án (Project Coding Workflow)

Câu hỏi, điều tra và review mặc định **chỉ đọc**. Đối chiếu từng yêu cầu với code, test và tài liệu, nêu bằng chứng và phần chưa xác minh. Fast Path không áp dụng cho review nội dung đặc tả hoặc thay đổi hành vi.

Khi review và trước khi triển khai theo [đặc tả Excel hoặc Word](skills/project-coding-workflow/SKILL.md#đối-chiếu-đặc-tả-excel-và-word), kiểm tra đúng phiên bản, cả phần gạch ngang trong cùng ô hoặc đoạn văn, comments, Track Changes và chú giải màu. Dẫn `sheet!ô` hoặc mục Word cho phần còn hiệu lực và phần đã bỏ. Nếu chỉ có văn bản thuần hoặc chưa rõ, lấy bản gốc hoặc hỏi xác nhận trước khi kết luận hay sửa phần phụ thuộc.

Với dự án hoặc nền tảng mới, chốt [thiết kế tổng thể](skills/project-coding-workflow/SKILL.md#thiết-kế-tổng-thể-trước-khi-dựng-khung) trong `DESIGN.md` hoặc tài liệu tương đương và chờ chủ dự án duyệt trước khi dựng khung. Chỉ backend thì bỏ qua phần UI. Full-stack dùng chung hợp đồng API. Với sửa đổi nhỏ, dùng lại mẫu của dự án và dẫn nguồn, không cần thêm tài liệu hay vòng duyệt thiết kế.

Khi sửa giao diện, xem [nhóm UI và frontend](#ui-và-frontend) và [quy tắc dùng skill `a2ui` trong workflow](skills/project-coding-workflow/SKILL.md#project-coding--ideation-workflow).

Dùng `impeccable` theo [quy trình thiết kế và kiểm chứng giao diện](skills/project-coding-workflow/SKILL.md#thiết-kế-và-kiểm-chứng-giao-diện). Dự án UI mới cần thống nhất hướng thiết kế và được chủ dự án duyệt prototype trước khi triển khai toàn bộ. Dự án đã có UI ưu tiên tái sử dụng quy ước và component hiện có.

Sau khi sửa UI web, mở trình duyệt, chạy luồng thực với `webapp-testing`, chụp ảnh desktop, tablet, mobile và rà khả năng tiếp cận với `web-design-guidelines`. Nếu thiếu skill, kiểm tra tương đương bằng công cụ sẵn có và báo giới hạn, không tự cài thêm.

**Sửa bug nhỏ → Xác nhận lỗi → Tái hiện được lỗi → Sửa → Test**. Áp dụng [quy trình sửa bug](skills/project-coding-workflow/SKILL.md#sửa-bug) cho mọi lỗi hành vi. Khi chưa tái hiện được, tiếp tục chẩn đoán và xin bằng chứng còn thiếu. Sửa chính tả thuần túy vẫn theo Fast Path.

```mermaid
flowchart TD
    A["Nhận 1 yêu cầu bất kỳ"] --> B{"Phân loại mục tiêu"}
    
    %% Tuyến 1
    B -- "Tra cứu, sửa typo, format, script tạm" --> P1["⚡ Tuyến 1: Fast Path<br/>• Xử lý trực tiếp, dứt điểm<br/>• Không overhead, tiết kiệm token"]
    
    %% Tuyến 2
    B -- "Ý tưởng mới, bài toán mở, chưa rõ spec" --> P2["💡 Tuyến 2: Lên ý tưởng & Mài sắc yêu cầu<br/>(Ideation & Discovery Path)"]
    subgraph "Giai đoạn Lên ý tưởng (Ideation)"
        P2 --> P2_1["1. Phỏng vấn bóc tách (grilling / /grill-me)<br/>Hỏi trúng đích theo Cây quyết định"]
        P2_1 --> P2_2["2. Mô hình hóa nghiệp vụ (domain-modeling)<br/>Chuẩn hóa thuật ngữ & Bounded Contexts"]
        P2_2 --> P2_3["3. Thử nghiệm nháp (prototype)<br/>Mockup UI / logic giả lập để cảm nhận luồng"]
        P2_3 --> P2_4["4. Chốt đặc tả (to-spec)<br/>Problem ➔ Solution ➔ User Stories"]
    end
    
    %% Tuyến 3
    P2_4 -->|"Được yêu cầu triển khai"| P3["🏗️ Tuyến 3: Triển khai Base Code Dự án (5 Bước)"]
    B -- "Triển khai hoặc sửa bug, kể cả bug nhỏ" --> P3
    
    subgraph "5 Bước làm việc Base Code (Kỷ luật & Tinh gọn)"
        P3 --> S1["Bước 1: Khảo sát & Tra cứu nhớ (Context & Recall)<br/>• Tra cứu Agent Memory (recall, memory-discipline)<br/>• Ưu tiên tra Graphify (graph.json) trước khi grep/đọc nhiều file<br/>• Đọc callers và luồng thực tế trước khi sửa"]
        
        S1 --> S2["Bước 2: Thiết kế & Đề xuất (Design & Propose)<br/>• Ponytail: The smallest complete change<br/>• sql-query-tuning: Chặn đứng N+1, tính toán Index<br/>• ducanh-code-rule: Đề xuất phương án & chờ duyệt nếu đổi logic"]
        
        S2 --> S3["Bước 3: Triển khai tinh gọn (Implementation)<br/>• The shortest working diff (tái sử dụng DTO/Helper có sẵn)<br/>• sql-query-tuning: Giữ Transaction ngắn, không gọi API trong TX<br/>• Tái hiện lỗi trước khi sửa, chạy lại cùng ca sau khi sửa"]
        
        S3 --> S4["Bước 4: Kiểm chứng & Bảo mật (Review & Verification)<br/>• ponytail-review: Soi Logic, Tải và xóa code thừa<br/>• security-audit: Diệt SQL Injection, chặn BOLA/IDOR, ẩn Secret<br/>• verification-before-completion: Chạy lệnh build/compile thực tế"]
        
        S4 --> S5["Bước 5: Chuẩn hóa Commit & Lưu nhớ (Commit & Memory)<br/>• conventional-commits: Viết commit feat/fix/perf chuẩn chỉ<br/>• remember: Lưu lại bài học/quyết định vào Agent Memory"]
    end
```

### Chi tiết 3 Tuyến:

1. **⚡ Tuyến 1: Fast Path (Tuyến nhanh)**
   * Dành cho: Tra cứu cú pháp, sửa typo, format, script tạm.
   * Xử lý ngay lập tức, không qua các bước thủ tục để tối ưu tốc độ và chi phí token.

2. **💡 Tuyến 2: Lên ý tưởng & Mài sắc yêu cầu (Ideation & Discovery)**
   * Áp dụng khi yêu cầu còn sơ khởi, mở, cần bàn bạc giải pháp kiến trúc.
   * Dùng [`grilling`](#3-skill--công-cụ-từ-nguồn-bên-ngoài) để bóc tách cây quyết định, [`domain-modeling`](#3-skill--công-cụ-từ-nguồn-bên-ngoài) thống nhất thực thể/thuật ngữ, [`prototype`](#3-skill--công-cụ-từ-nguồn-bên-ngoài) thử nghiệm cảm giác dùng, rồi [gọi `$to-spec`](GOI-SKILL-THU-CONG.md#matt-pocock) khi muốn ghi đặc tả vào hệ thống quản lý công việc.

3. **🏗️ Tuyến 3: Triển khai Base Code Dự án (5 Bước)**
   * **Bước 1 (Recall & Graphify)** — Xác minh repo, nhánh/base và thay đổi sẵn có. Đọc Agent Memory, ưu tiên tra `graphify-out/graph.json` (nếu có), đối chiếu README, đặc tả, cách triển khai gần nhất và caller.
   * **Bước 2 (Design & Propose)** — Mở `ponytail` (mặc định `full`) và `ducanh-code-rule`, ưu tiên tái sử dụng, giải thích khi cần tạo mới. Áp dụng `sql-query-tuning` khi sửa truy vấn và chờ phê duyệt nếu thay đổi logic.
   * **Bước 3 (Implementation)** — Chọn phương án ngắn gọn nhất (`shortest working diff`), chia module/package đúng trách nhiệm. Trước khi sửa bug, xác nhận test hồi quy thất bại đúng nguyên nhân hoặc tái hiện tương đương nếu bị chặn. Sau khi sửa, chạy lại cùng ca và test liên quan.
   * **Bước 4 (Review & Verification)** — Dùng `ponytail-review` và `security-audit` rà toàn bộ diff, kể cả phần đã stage, file mới, caller và tài liệu. Chạy test và build/compile phù hợp, đối chiếu kết quả với tiêu chí nghiệm thu (`verification-before-completion`).
   * **Bước 5 (Commit & Remember):** Soạn Git commit message chuẩn quốc tế (`conventional-commits`), lưu bài học/quyết định vào Agent Memory (`remember`).

---

## 3. Skill & Công cụ từ nguồn bên ngoài

### UI và frontend

Chọn một dòng theo việc cần làm. Mỗi skill có tên gọi và cách cài riêng. [Ví dụ cho từng skill UI](GOI-SKILL-THU-CONG.md#ui-và-frontend) dùng cú pháp của Codex.

| Skill và nguồn | Dùng khi nào | Cách gọi trong Codex | Ngày thêm |
|---|---|---|:---:|
| [A2UI](https://a2ui.org/) | Theo [workflow](skills/project-coding-workflow/SKILL.md#project-coding--ideation-workflow), đọc trước khi sửa UI. Giữ component hiện có cho màn hình thường. Tích hợp A2UI khi agent cần tạo thẻ hoặc biểu mẫu lúc chạy. | AI tự dùng theo workflow hoặc `$a2ui` | 2026-12-03 |
| [Impeccable](https://github.com/pbakaus/impeccable) | Thiết kế màn hình, đánh giá luồng thao tác, chỉnh bố cục, kiểu chữ và khả năng sử dụng trên màn hình nhỏ. | AI có thể tự chọn. Gọi `$impeccable init` lần đầu, rồi `$impeccable critique checkout` để đánh giá. | 2026-09-16 |
| [Webapp Testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | Chạy luồng thực trên trình duyệt với Playwright và chụp ảnh màn hình sau khi sửa UI web. | AI tự dùng theo workflow hoặc `$webapp-testing` | 2026-12-22 |
| [Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | Rà giao diện web và khả năng tiếp cận, gồm nhãn và thứ tự focus của biểu mẫu. | AI tự dùng khi review UI web hoặc `$web-design-guidelines` | 2026-12-22 |
| [Unslop](https://github.com/heydamir/unslop) | Rà một màn hình có vẻ rập khuôn, tìm phần trang trí thừa, chữ khó đọc hoặc khoảng cách lệch và đề xuất hướng sửa theo sản phẩm. | AI có thể tự chọn hoặc gọi `$unslop` kèm màn hình. | 2026-12-22 |
| [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) | Tra HTML, CSS, Web API và khả năng hỗ trợ của trình duyệt trước khi viết JavaScript thay cho tính năng có sẵn. | AI tự dùng khi sửa web phía trình duyệt hoặc `$modern-web-guidance` | 2026-11-25 |
| [The Replica](https://github.com/Jakeschincariol/replica-skill) | [Bộ 11 skill](GOI-SKILL-THU-CONG.md#the-replica) gồm `replica-recon` để khảo sát, `replica-design` để định nghĩa màu, chữ và component, `replica-build` để dựng màn hình và `replica-test` để thử luồng. | Gọi theo bước, ví dụ `$replica-design` hoặc `$replica-test`. | 2026-12-04 |
| [Anatomy](https://github.com/wheresryan22/anatomy) | Minh họa nguyên lý hoạt động bằng hình SVG đẳng cự tương tác, có thể thêm hiệu ứng WebGL. | AI có thể tự chọn khi cần hình giải thích hoặc gọi `$anatomy`. | 2026-12-22 |
| [Pixelcore](https://github.com/xikhar/pixelcore) | Vẽ màn hình, cảnh tĩnh hoặc hoạt ảnh theo phong cách pixel art. [Skill `pixelcore`](https://github.com/xikhar/pixelcore/blob/main/skills/pixelcore/SKILL.md) đi kèm thư viện dựng hình WebGL2. | Mô tả hình pixel art hoặc gọi `$pixelcore` nếu Codex đã nhận skill. | 2026-12-22 |

**Anatomy và Pixelcore** là skill đồ họa. Các thư viện dựng hình đi kèm không có lệnh gọi skill riêng. Để kiểm tra giao diện đang chạy, dùng [Chrome DevTools hoặc Playwright qua MCP](#bộ-công-cụ-mcp-cho-web--frontend-chrome-devtools--playwright).

#### Cài riêng cho Codex trong dự án

Chạy **một dòng** trong terminal ở thư mục dự án. Với [Skills CLI](https://github.com/vercel-labs/skills), thêm `-g` nếu muốn dùng ở mọi dự án. Với [trình cài Impeccable](https://github.com/pbakaus/impeccable#installation), chọn phạm vi bằng `--scope`.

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

- [A2UI](https://a2ui.org/get-help/) có thể cài cho mọi dự án bằng `npx skills add a2ui-project/a2ui --skill a2ui --global --agent codex`.
- [Unslop](https://github.com/heydamir/unslop#install) cũng hỗ trợ [cài trực tiếp trong chat Codex](GOI-SKILL-THU-CONG.md#cài-unslop-trong-codex).
- Với The Replica, thay `replica-design` bằng tên bước cần cài. Để cài cả bộ cho mọi dự án, dùng `npx skills add Jakeschincariol/replica-skill --skill "*" -a codex -g`.

<details>
<summary>Các cách cài khác và lệnh tra cứu Modern Web Guidance</summary>

1. **Cài bằng trình hướng dẫn (Node.js 22 trở lên)**
   ```bash
   npx modern-web-guidance@latest install
   ```

2. **Cài bằng Skills CLI cho Codex hoặc Antigravity**
   ```bash
   npx skills add GoogleChrome/modern-web-guidance -a codex -g
   npx skills add GoogleChrome/modern-web-guidance -a antigravity -g
   ```

3. **Cài plugin cho từng agent**
   ```bash
   # Antigravity CLI
   agy plugin install https://github.com/GoogleChrome/modern-web-guidance

   # Claude Code
   claude plugin marketplace add GoogleChrome/modern-web-guidance
   claude plugin install modern-web-guidance@googlechrome
   ```

4. **Tra cứu hoặc quét mã web cũ mà không cần cài skill**
   ```bash
   npx modern-web-guidance@latest search "animate a dialog modal backdrop"
   npx modern-web-guidance@latest legacy-scan .
   ```

</details>

### Các skill và công cụ khác

| Nguồn | Skill tiêu biểu | Hướng dẫn cài chính chủ | Ngày thêm | Khi nào AI tự dùng / gọi tay | Ví dụ câu nhắn |
|---|---|---|:---:|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) | `ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-review` (Triết lý Lazy Senior Dev) | [README](https://github.com/DietrichGebert/ponytail/blob/main/README.md) | 2026-09-16 | **AI tự dùng** khi cần thay đổi code gọn, review diff hoặc audit repo theo yêu cầu. | Review diff này, chỉ ra logic sai và phần code có thể bỏ. (`ponytail-review`) |
| [superpowers](https://github.com/obra/superpowers) | `brainstorming`, `systematic-debugging`, `test-driven-development` | [README](https://github.com/obra/superpowers/blob/main/README.md) · [Cài cho Codex](https://github.com/obra/superpowers#codex-cli) | 2026-09-16 | **AI tự dùng** theo giai đoạn, như làm rõ yêu cầu, debug, TDD hoặc tự triển khai plan. Yêu cầu giao việc rõ nếu muốn dùng subagent. | Tái hiện lỗi bằng một test thất bại rồi sửa đến khi test pass. (`test-driven-development`) |
| [caveman](https://github.com/JuliusBrussee/caveman) | `caveman`, `caveman-commit`, `caveman-compress` | [README](https://github.com/JuliusBrussee/caveman/blob/main/README.md) | 2026-09-16 | **AI tự dùng** khi bạn muốn câu trả lời hoặc commit message ngắn. **Gọi tay** `$caveman-compress` kèm đường dẫn để nén tệp. | `$caveman-compress ./TODO.md` |
| [vercel-skills](https://github.com/vercel-labs/skills) | `find-skills`; CLI khám phá và cài skill | [README](https://github.com/vercel-labs/skills/blob/main/README.md) | 2026-09-16 | **AI tự dùng** `find-skills` khi cần tìm skill. **Công cụ** Skills CLI để cài skill đã chọn. | Tìm giúp anh một skill để review accessibility. |
| [Agent Memory](https://github.com/rohitg00/agentmemory) | Bộ nhớ lâu dài qua MCP: `memory-discipline`, `recall`, `remember`, `forget` | [Cài dịch vụ](https://github.com/rohitg00/agentmemory#install) · [Kết nối agent](https://github.com/rohitg00/agentmemory#other-agents) | 2026-10-14 | **AI tự dùng** khi workflow cần đọc hoặc lưu quyết định, nếu đã kết nối MCP. Chỉ định rõ mục cần quên khi muốn xóa. | Tìm lại quyết định về phân trang rồi lưu phương án team vừa chốt. |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | `domain-modeling`, `grilling`, `code-review`, `to-spec`, `retro` | [README](https://github.com/mattpocock/skills/blob/main/README.md) | 2026-10-26 | **AI tự dùng** khi làm rõ yêu cầu hoặc mô hình miền. **Gọi tay** để [thiết lập dự án, đăng đặc tả hoặc tổng kết phiên](GOI-SKILL-THU-CONG.md#matt-pocock). | `$retro` Nhìn lại phiên làm việc này. |
| [graphify](https://github.com/Graphify-Labs/graphify) | Biến codebase, docs, schema thành knowledge graph (`/graphify`); ưu tiên tra đồ thị cục bộ trước khi đọc code để tiết kiệm token | [README](https://github.com/Graphify-Labs/graphify/blob/v8/README.md) | 2026-10-28 | **AI tự dùng** (ưu tiên tra `graph.json` trước khi `grep`/đọc nhiều file khi repo có đồ thị). Gọi `$graphify` khi muốn tạo/cập nhật graph cho một thư mục cụ thể. | Giải thích module thanh toán phụ thuộc module nào. / `$graphify ./src` |
| [Context7](https://context7.com) | Tra cứu tài liệu và code example mới nhất theo phiên bản qua MCP (giảm hallucination) | [Tài liệu chính chủ](https://context7.com) | 2026-10-29 | **Công cụ** dùng khi cần tra API, ví dụ hoặc tài liệu theo phiên bản thư viện. | Dùng Context7 tra cách cấu hình CORS theo bản Spring Boot trong repo. |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | MCP Server kết nối Chrome DevTools: inspect DOM, console logs, network cho Web/Frontend | [README](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/README.md) | 2026-10-29 | **Công cụ** dùng khi cần xem DOM, console, network hoặc kiểm chứng hành vi trong Chrome. | Mở trang checkout bằng Chrome DevTools và kiểm tra request lỗi. |
| [Playwright MCP](https://github.com/microsoft/playwright) | MCP Server tự động hóa browser: test E2E user flows, tương tác UI tự động | [Tài liệu chính chủ](https://github.com/microsoft/playwright-mcp) | 2026-10-29 | **Công cụ** dùng khi cần chạy luồng E2E hoặc tương tác với web để kiểm tra. | Dùng Playwright kiểm tra luồng đăng nhập trên màn hình điện thoại. |
| [ECC (Everything Claude Code)](https://github.com/affaan-m/everything-claude-code) | Kho tham khảo mẫu: `database-reviewer`, `security-review`, `backend-patterns` | [README](https://github.com/affaan-m/everything-claude-code/blob/main/README.md) | 2026-10-30 | **Công cụ** tham khảo mẫu theo nhu cầu. Cách gọi tùy skill đã cài từ bộ này. | Tham khảo mẫu `database-reviewer` của ECC để review truy vấn này. |
| [agent-desktop (Vercel Labs)](https://github.com/vercel-labs/agent-desktop) | `agent-desktop`, `agent-desktop-windows` (Computer Use cho AI qua OS Accessibility Tree, điều khiển GUI Desktop) | [README](https://github.com/vercel-labs/agent-desktop/blob/main/README.md) | 2026-11-05 | **AI tự dùng** khi cần đọc hoặc thao tác với ứng dụng desktop qua giao diện. | Mở ứng dụng desktop và kiểm tra nút Lưu có khả dụng không. |
| [Anthropic Skills — DOCX](https://github.com/anthropics/skills/tree/main/skills/docx) | `docx` (Tạo, đọc, sửa file Word `.docx` chuẩn OOXML kèm Tracked Changes, Comments, gộp runs và XSD Validator chống hỏng file) | [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) · [AgenticSkills](https://agenticskills.io/skills/docx) | 2026-11-25 | **AI tự dùng** khi tạo, đọc hoặc sửa file Word. | Sửa chính tả trong file Word này bằng Track Changes. |
| [Archify](https://github.com/tt-a1i/archify) | `archify` vẽ luồng nghiệp vụ từ codebase thành sơ đồ HTML tương tác, cho phép xem từng bước và các nhánh xử lý | [Cài cho Claude Code hoặc Codex](https://tt-a1i.github.io/archify/start.html) | 2026-11-29 | **AI tự dùng** khi yêu cầu cần sơ đồ hệ thống, luồng xử lý hoặc dữ liệu. | Vẽ sơ đồ tương tác cho luồng xử lý đơn hàng từ code hiện tại. |
| [Humanizer](https://github.com/blader/humanizer) | `humanizer` biên tập README, bài viết và thông báo phát hành cho tự nhiên hơn, giữ nguyên dữ kiện và có thể bám theo mẫu văn phong của người viết. | [Cài cho Codex hoặc Claude Code](https://github.com/blader/humanizer#installation) | 2026-12-03 | **AI tự dùng** khi được yêu cầu biên tập văn phong cho tự nhiên hơn. Gọi `$humanizer` khi muốn chỉ định bước biên tập. | `$humanizer` Biên tập release note cho tự nhiên và giữ nguyên dữ kiện. |

---

### Cài từng skill bên ngoài bằng Skills CLI

Liệt kê trước khi chọn:

```bash
npx skills add DietrichGebert/ponytail --list
npx skills add obra/superpowers --list
npx skills add mattpocock/skills --list
```

Ví dụ cài cho Codex hoặc Antigravity:

```bash
npx skills add DietrichGebert/ponytail --skill ponytail --skill ponytail-review -a codex -g
npx skills add obra/superpowers --skill systematic-debugging -a codex -g
npx skills add mattpocock/skills --skill domain-modeling --skill to-spec -a codex -g
npx skills add rohitg00/agentmemory --skill memory-discipline --skill recall --skill remember -a codex -g
npx skills add blader/humanizer --global --agent codex
```

---

### Matt Pocock: engineering và productivity

Bộ skill hỗ trợ hiểu codebase, làm rõ yêu cầu, lập kế hoạch, triển khai, review và rút kinh nghiệm. Các skill phát hành chính thức nằm trong `skills/engineering/` và `skills/productivity/`, được liệt kê trong [manifest của tác giả](https://github.com/mattpocock/skills/blob/main/.claude-plugin/plugin.json).

Liệt kê trước, rồi chọn lệnh cài cho Codex hoặc Antigravity:

```bash
npx skills add mattpocock/skills --list
npx skills add mattpocock/skills -a codex -g
npx skills add mattpocock/skills -a antigravity -g
```

`-g` cài ở phạm vi người dùng. Để chỉ cài một vài skill, thêm tên cụ thể, ví dụ `--skill domain-modeling --skill retro --skill code-review`. Nếu dùng Antigravity CLI, thay `antigravity` bằng `antigravity-cli`.

Sau khi cài, mở phiên agent mới. Để [thiết lập dự án](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md) lần đầu, gọi `$setup-matt-pocock-skills` trong Codex hoặc `/setup-matt-pocock-skills` trong Claude Code. Bước này xác định nơi lưu ticket, nhãn phân loại, glossary và ADR.

---

### Agent Memory: dịch vụ MCP và skills

Agent Memory lưu và tìm lại quyết định, bối cảnh và bài học giữa các phiên làm việc. Cần **dịch vụ bộ nhớ đang chạy**, **kết nối MCP của agent** và **skills hướng dẫn cách đọc/lưu**; chỉ cài skills không thay thế hai phần đầu.

Cần Node.js **20 trở lên** cùng npm/npx. Chạy trình thiết lập chính thức:

```bash
npx -y @agentmemory/agentmemory@latest
```

Làm theo [hướng dẫn upstream](https://github.com/rohitg00/agentmemory#other-agents) để kết nối MCP cho agent đang dùng. Trên Windows native, cần cài thủ công `iii-engine` đúng phiên bản upstream chỉ định; xem [điều kiện cài đặt](https://github.com/rohitg00/agentmemory#install) trước khi chạy.

Liệt kê skills rồi cài riêng bộ cơ bản cho Codex hoặc Antigravity:

```bash
npx skills add rohitg00/agentmemory --list
npx skills add rohitg00/agentmemory --skill memory-discipline --skill recall --skill remember --skill forget -a codex -g
npx skills add rohitg00/agentmemory --skill memory-discipline --skill recall --skill remember --skill forget -a antigravity -g
```

`memory-discipline` hướng dẫn đọc bộ nhớ trước khi làm việc và lưu quyết định đã xác minh; `recall` tìm lại, `remember` lưu thêm, `forget` xóa ghi chú theo yêu cầu.

Để Codex và Antigravity dùng chung bộ nhớ, cấu hình cả hai kết nối cùng một dịch vụ và dùng mã project nhất quán.

---

### Graphify: knowledge graph cho codebase

Graphify phân tích mã nguồn, tài liệu, schema thành đồ thị tri thức (knowledge graph) chạy local hoàn toàn (AST parsing, không dùng vector store). Hỗ trợ Claude Code, Cursor, Codex, Antigravity/Gemini CLI, OpenCode và GitHub Copilot.

#### 1. Khuyến nghị tiết kiệm token cho các agent

Khi repo (hoặc thư mục app con trong monorepo) đã có `graphify-out/graph.json`, các agent nên **tra cứu đồ thị trước khi `grep` diện rộng hoặc đọc hàng loạt file thô**:

```bash
graphify query "<câu hỏi>"                    # BFS/DFS lấy subgraph liên quan nhất
graphify path "<KháiNiệmA>" "<KháiNiệmB>"     # Tìm đường liên kết ngắn nhất giữa 2 thành phần
graphify explain "<KháiNiệm>"                 # Giải thích node và các kết nối lân cận
graphify section "<Tiêu đề>"                  # Trích đúng mục Markdown cần xem
```

* Với monorepo, truyền thêm `--graph "<thư mục app>/graphify-out/graph.json"` (ví dụ `--graph "nplayer app/graphify-out/graph.json"`).
* Chỉ mở `GRAPH_REPORT.md` khi cần nhìn tổng quan kiến trúc hoặc khi các lệnh trên chưa đủ ngữ cảnh; chỉ đọc file mã nguồn ở đúng dòng/file mà đồ thị chỉ ra. Xem thêm quy tắc tích hợp trong [workflow chuẩn](skills/project-coding-workflow/SKILL.md).

#### 2. Cài đặt & nâng cấp mới nhất

Cài đặt CLI bằng `uv`, `pipx` hoặc `pip` (tên gói `graphifyy`):

```bash
uv tool install --upgrade graphifyy
# hoặc: pipx upgrade graphifyy
# hoặc: python -m pip install -U graphifyy
```

* **Lưu ý Windows:** Đảm bảo thư mục `Scripts` của Python (nơi chứa `graphify.exe`) đã nằm trong `PATH`, hoặc gọi trực tiếp qua `python -m graphify ...`.
* Sau khi nâng cấp gói Python, chạy lại lệnh `install` tương ứng để đồng bộ `SKILL.md` và toàn bộ thư mục `references/` mới nhất:

```bash
graphify install
# Hoặc chỉ định rõ nền tảng, ví dụ trên Windows cho Antigravity / Agents / Codex:
graphify install --platform antigravity-windows
graphify install --platform agents
graphify install --platform codex
```

#### 3. Kích hoạt tự dùng (always-on) cho agent

Để agent tự nhớ tra `graphify` mà không cần gõ `/graphify` thủ công mỗi phiên:

```bash
graphify agents install        # Ghi mục ## graphify vào AGENTS.md + cài skill ~/.agents/skills/graphify
graphify codex install         # Ghi mục ## graphify vào AGENTS.md (Codex)
graphify antigravity install   # Ghi .agents/rules + .agents/workflows + skill (repo đơn)
# Tương tự cho Claude Code / Gemini CLI:
graphify claude install
graphify gemini install
```

* **Lưu ý cho monorepo:** Nếu repo chứa nhiều app và mỗi app lưu đồ thị riêng ở `<app>/graphify-out/`, **không** dùng `graphify antigravity install` hay rule mặc định trỏ vào `graphify-out/` ở thư mục gốc. Thay vào đó, chỉ cài skill (`graphify install --platform ...`) và ghi quy ước rõ trong `AGENTS.md` để agent truyền `--graph "<app>/graphify-out/graph.json"` và không chạy `graphify update .` ở root.

#### 4. Tự động cập nhật đồ thị theo Git

* **Repo đơn:** Chạy một lần trong repo để cài đủ 4 git hook (`post-commit`, `post-checkout`, `post-merge`, `post-rewrite`) kèm merge driver:

  ```bash
  graphify hook install
  graphify hook status
  ```

* **Monorepo nhiều app:** Dùng custom git hook (`post-commit`, `post-merge`, `post-checkout` gọi chung một script sync) để kiểm tra `git diff` theo từng app con và chỉ rebuild `<app>/graphify-out/` của app nào thực sự có thay đổi (nhớ lưu file shell hook bằng line ending `LF` trên Windows).

Khởi tạo lần đầu bằng `$graphify .` trong Codex hoặc `/graphify .` trong Claude Code để sinh thư mục `graphify-out/` gồm `graph.html` (trực quan hóa tương tác), `GRAPH_REPORT.md` (tóm tắt liên kết và khái niệm chính) và `graph.json` (đồ thị cấu trúc).

---

### Context7: tra cứu tài liệu và code example mới nhất qua MCP

Context7 (phát triển bởi Upstash) giải quyết vấn đề AI bị lỗi thời kiến thức (stale training data) và sinh mã theo API cũ hoặc sai lệch (hallucination). Khi lập trình với các thư viện thay đổi liên tục (như Next.js, Tailwind, Supabase, LangChain...), Context7 tự động truy xuất tài liệu và ví dụ chính xác theo phiên bản đưa vào bối cảnh của agent.

Hỗ trợ đồng thời cho cả **Antigravity** và **Codex** (cũng như Claude Code, Cursor) qua chuẩn MCP:

1. **Thiết lập tự động qua CLI**:
   ```bash
   npx ctx7 setup
   ```

2. **Cấu hình thủ công cho Antigravity** (`~/.gemini/config/mcp_config.json`):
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
   *(Hoặc dùng trực tiếp endpoint remote HTTP: `"url": "https://mcp.context7.com/mcp"`)*

3. **Cấu hình thủ công cho Codex** (`~/.codex/config.toml`):
   ```toml
   [mcp_servers.context7]
   command = "npx"
   args = ["-y", "@upstash/context7-mcp"]
   ```

---

### Bộ công cụ MCP cho Web / Frontend: Chrome DevTools & Playwright

> **Khuyến nghị**: Nên cài nếu làm **Web / Frontend**. Giúp AI theo phong cách *vibe coding* tự kiểm tra giao diện, bắt lỗi console/network và tự động sửa lỗi ngay trong chu trình lập trình.

Hai công cụ bổ trợ nhau:
- **Chrome DevTools MCP**: Cho phép agent kết nối vào trình duyệt Chrome qua DevTools Protocol để đọc log console, theo dõi network requests lỗi và soi cấu trúc DOM khi web đang chạy.
- **Playwright MCP**: Cho phép agent mở browser, tương tác click, nhập form, chụp ảnh màn hình và chạy kiểm thử E2E mô phỏng hành vi người dùng thật.

**Cấu hình cho Antigravity** (`~/.gemini/config/mcp_config.json`):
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

**Cấu hình cho Codex** (`~/.codex/config.toml`):
```toml
[mcp_servers.chrome-devtools]
command = "npx"
args = ["-y", "chrome-devtools-mcp"]

[mcp_servers.playwright]
command = "npx"
args = ["-y", "@playwright/mcp@latest"]
```

---

### agent-desktop: Cho AI dùng và điều khiển máy tính (Computer Use)

`agent-desktop` (phát triển bởi Vercel Labs) là công cụ CLI mã nguồn mở viết bằng Rust, cho phép các AI Agent (Antigravity, Codex, Claude Code, Cursor...) quan sát và thao tác trực tiếp với các ứng dụng desktop trên Windows, macOS và Linux.

**Điểm đột phá:**
- **Không đoán tọa độ pixel:** Thay vì chụp màn hình rồi phán đoán tọa độ chuột (dễ lệch pixel), công cụ đọc trực tiếp cây trợ năng hệ điều hành (**Microsoft UI Automation - UIA** trên Windows).
- **Định danh phần tử chuẩn xác (`@ref`):** Mỗi button, form, menu nhận một mã Ref ID duy nhất (ví dụ `@s8f3k2p9:e12`). Agent thao tác trực tiếp trên ref đó, không lo cửa sổ bị xê dịch hay đổi độ phân giải màn hình.
- **Thao tác ngầm (Headless):** Đọc dữ liệu và kích hoạt hành vi phần tử mà không cần chiếm quyền điều khiển chuột hay cướp tiêu điểm (focus) màn hình của người dùng.
- **Đóng gói sẵn Skill:** Tích hợp sẵn bộ hướng dẫn `SKILL.md` cho Agent cùng tài liệu chi tiết cho từng nền tảng hệ điều hành.

1. **Cài đặt CLI (Toàn cục)** (Yêu cầu Node.js >= 18):
   ```bash
   npm install -g agent-desktop
   ```

2. **Kiểm tra trạng thái & quyền hạn:**
   ```bash
   agent-desktop status
   ```

3. **Cài đặt Skill vào Agent:**
   ```bash
   # Cài đặt qua Skills CLI
   npx skills add vercel-labs/agent-desktop --skill agent-desktop -a codex -g
   npx skills add vercel-labs/agent-desktop --skill agent-desktop -a antigravity -g
   
   # Hoặc trích xuất tài liệu skill trực tiếp từ chính binary đã cài:
   agent-desktop skills get desktop
   agent-desktop skills get windows
   ```

---

### Anthropic DOCX: tạo, sửa và kiểm định file Word (.docx) chuẩn OOXML

Skill `docx` chính chủ từ kho [`anthropics/skills`](https://github.com/anthropics/skills/tree/main/skills/docx) (bộ gốc đứng sau tính năng xử lý tài liệu của Claude). Khác với các skill chỉ nhắc lý thuyết bằng prompt, gói này đi kèm sẵn dàn script Python xử lý trực tiếp cấu trúc OOXML và bộ XSD Schema chuẩn ISO/Microsoft chống vỡ file Word:

- **Tạo mới chuẩn chỉnh (`docx-js`):** Kèm checklist tránh các lỗi kinh điển về khổ giấy DXA, bảng lệch cột trên Google Docs/LibreOffice, nền đen `ShadingType.SOLID`, mục lục TOC và đánh số tự động.
- **Sửa file `.docx` có sẵn an toàn:** Có sẵn `merge_runs.py` gom các thẻ `<w:r>` bị Word cắt vụn (do spellcheck/rsid), `comment.py` tự nối chéo đủ 6 file XML cho Comments, và `accept_changes.py` cho Tracked Changes.
- **Tự kiểm định XSD & giao diện thực tế:** `office/validate.py` đối chiếu hơn 30 file XSD (`--auto-repair`, kiểm tra sót redline với `--author`), kết hợp quy trình xuất PDF → ảnh (`soffice` + `pdftoppm`) để AI tự soi bố cục từng trang trước khi bàn giao.

1. **Cài đặt qua Skills CLI:**
   ```bash
   # Cài dùng chung cho toàn bộ Agent trên máy (Antigravity, Codex, OpenClaw, Claude Code, Cursor...)
   npx skills add anthropics/skills --skill docx -a '*' -g -y

   # Hoặc cài lẻ cho từng Agent
   npx skills add anthropics/skills --skill docx -a codex -g
   npx skills add anthropics/skills --skill docx -a antigravity -g
   ```

2. **Cài đặt các công cụ phụ trợ (Runtime Dependencies):**
   Skill phát huy 100% sức mạnh (tạo file, đọc nhanh, chạy validator XSD và tự soi ảnh trang) khi môi trường có đủ:
   - **Node.js package `docx`:** `npm install -g docx` *(nhớ cấu hình `NODE_PATH` trỏ tới `node_modules` global nếu chạy script rời ngoài project)*.
   - **Python packages (`lxml`, `defusedxml`):** `python3 -m pip install --user lxml defusedxml` *(phục vụ bộ `merge_runs.py`, `comment.py`, `validate.py`)*.
   - **CLI hệ thống:** `pandoc` *(đọc nhanh `.docx` sang Markdown)*, `libreoffice` (`soffice`) và `pdftoppm` (`poppler-utils` — kết xuất trang Word ra ảnh để AI kiểm tra hiển thị).

---

## 4. Cập nhật và đóng góp

* **Cập nhật skill tự tạo:** Sửa trực tiếp nội dung trong `skills/<tên-skill>/`, gồm file `SKILL.md` và tài liệu đi kèm.
* **Bổ sung skill bên ngoài:** Thêm link upstream và hướng dẫn cài vào bảng; không thêm submodule, bản fork hoặc copy cả thư mục nguồn bên ngoài.
* `git pull` để cập nhật danh mục và các skill tự tạo mới nhất.
