---
name: project-coding-workflow
description: "Luồng chuẩn làm việc với dự án, từ lên ý tưởng đến triển khai, gồm sửa giao diện. Phân 3 tuyến: Tuyến nhanh (Fast Path), Tuyến Lên ý tưởng & Mài sắc yêu cầu (Ideation/Grill/Spec), và Tuyến triển khai Base Code 5 bước (Khảo sát → Thiết kế/Ponytail → Triển khai → Kiểm chứng → Lưu nhớ)."
---

# Project Coding & Ideation Workflow

Quy trình chuẩn hóa toàn diện từ lúc **thai nghén ý tưởng** đến khi **viết code vào base code dự án**. Luồng này phối hợp chặt chẽ giữa:
- **Tư duy kiến tạo & Thử thách ý tưởng:** `grilling`, `domain-modeling`, `prototype`, `to-spec`.
- **Tính kỷ luật của ECC & Triết lý Ponytail:** `ponytail` (Lazy Senior Dev - The shortest working diff).
- **Quy tắc làm việc cốt lõi:** [`ducanh-code-rule`](../ducanh-code-rule/SKILL.md), `verification-before-completion`, `memory-discipline`.

---

**Nêu rõ giả định (Explicit Assumptions).** Đối chiếu yêu cầu với tài liệu và code hiện có. Nêu rõ giả định và thông tin còn thiếu có thể ảnh hưởng đến kết quả. Nếu vẫn có nhiều cách hiểu dẫn đến hành vi hoặc phạm vi khác nhau, trình bày các cách hiểu, đề xuất một phương án và hỏi người dùng trước khi làm phần phụ thuộc vào lựa chọn đó.

**Sửa giao diện:** Ở mọi tuyến, dùng skill [`a2ui`](https://a2ui.org/) trước khi chỉnh sửa giao diện. Áp dụng hướng dẫn tích hợp A2UI khi yêu cầu liên quan đến UI do agent tạo lúc chạy. Với các chỉnh sửa UI thông thường, dùng các thành phần và kiến trúc hiện có của dự án. Tuân theo [quy trình giao diện](#thiết-kế-và-kiểm-chứng-giao-diện) cả khi sửa nhỏ.

**Tra cứu codebase bằng Graphify (tiết kiệm token):** Ở mọi tuyến (kể cả Fast Path khi cần giải thích luồng code hoặc Bước 1 trước khi sửa base code), nếu dự án (hoặc thư mục app con trong monorepo) đã có `graphify-out/graph.json`, ưu tiên chạy `graphify query "<câu hỏi>"` (cùng `path`, `explain`, `section`; thêm `--graph <đường dẫn>` với monorepo) trước khi `grep` rộng hoặc đọc nhiều file mã nguồn. Chỉ đọc `GRAPH_REPORT.md` khi cần nhìn tổng quan kiến trúc, và chỉ mở file mã nguồn ở đúng vị trí graph chỉ ra hoặc khi cần sửa/debug chi tiết.

## Phạm vi và bằng chứng

* Khi bắt đầu hoặc tiếp tục tác vụ, đọc bản hiện hành của skill này. Đọc lại sau khi cập nhật. Trước khi sửa, xác minh đúng repo, remote, worktree, nhánh và base theo yêu cầu. Kiểm tra thay đổi đã stage, chưa stage và file mới để giữ nguyên phần việc của người khác.
* Câu hỏi, điều tra và review mặc định **chỉ đọc**. Nếu chưa được yêu cầu sửa, trả lời trực tiếp, không tạo file, khung dự án, báo cáo trong repo hoặc commit. Fast Path không áp dụng cho thay đổi hành vi hay đánh giá nội dung đặc tả.
* Khi review tài liệu, đối chiếu từng yêu cầu trong phạm vi với code, test và tài liệu liên quan. Tìm mâu thuẫn, thiếu sót, ca biên, luồng lỗi, phân quyền và tiêu chí nghiệm thu. Phân biệt kế hoạch với lỗi hiện tại. Xếp phát hiện theo mức độ nghiêm trọng, dẫn mục hoặc `file:dòng`, bằng chứng, tác động và cách sửa. Luôn nêu phạm vi đã kiểm tra và phần chưa xác minh, kể cả khi không thấy lỗi.

### Đối chiếu đặc tả Excel và Word

Khi review và trước khi triển khai theo tài liệu, kiểm tra đúng phiên bản gốc bằng công cụ hiển thị định dạng hoặc đọc cấu trúc tệp giữ đủ thông tin.

1. Kiểm tra định dạng thực tế của hàng, ô và từng đoạn chữ (rich text) trong Excel, kể cả khi chỉ một mã bị gạch ngang. Trong Word, kiểm tra từng phần của câu và ô bảng. Đọc chú thích (comments), nội dung thêm/xóa trong Track Changes, chú giải màu và lịch sử sửa đổi. Không tự gán nghĩa cho màu hay coi thay đổi chờ duyệt là quyết định cuối.
2. Ghi phiên bản và `sheet!ô` hoặc mục/bảng Word cho từng phần còn hiệu lực, đã bỏ hoặc chưa rõ. Đối chiếu từng phần với vị trí code, caller và test hoặc bước kiểm chứng. Loại phần đã gạch/xóa khỏi yêu cầu hiện hành, giữ phần còn hiệu lực. Ví dụ, với `Codes!B4` ghi A1, ~~B2~~, C3, chỉ áp dụng A1 và C3. Không bỏ cả ô hay tự xóa hành vi ở luồng khác.
3. Nếu chỉ có văn bản thuần (CSV, giá trị ô), mất định dạng hoặc các dấu hiệu mâu thuẫn, nêu giới hạn và vị trí chưa rõ. Kiểm tra lại bản gốc có định dạng. Nếu không có bản gốc hoặc vẫn chưa rõ, hỏi người dùng và chờ xác nhận trước khi kết luận hay sửa phần phụ thuộc. Tiếp tục phần độc lập.

## Thiết kế và kiểm chứng giao diện

Tác vụ chỉ sửa backend bỏ qua mục này. Khi chỉ review UI, đối chiếu thiết kế và bằng chứng ở chế độ chỉ đọc, không tạo tài liệu, dựng prototype hay sửa code. Yêu cầu sửa UI không cho phép tự đổi nghiệp vụ, API, phân quyền hoặc thiết kế lại phần ngoài phạm vi.

Nếu thiếu skill, nêu rõ và làm các bước tương đương bằng công cụ sẵn có. Có thể đối chiếu thủ công theo các tiêu chí dưới đây và dùng Playwright hoặc Chrome DevTools để kiểm tra trên trình duyệt. Không tự cài thêm công cụ hay skill.

### Trước khi triển khai frontend

Dùng `impeccable` để xác định hệ thống thiết kế (design system) vừa đủ cho phần việc trước khi viết code UI, kể cả khi đã có đặc tả chức năng.

* **Dự án UI mới**
  1. Đọc yêu cầu và tài liệu đã có. Chỉ hỏi những điểm chưa rõ về người dùng mục tiêu, hành trình chính, phong cách, nhận diện thương hiệu, mẫu tham khảo, thiết bị, ưu tiên UX và giao diện sáng/tối (theme). Đề xuất phương án mặc định kèm lý do, ví dụ ưu tiên bố cục một cột nếu người dùng chủ yếu điền mẫu trên điện thoại. Thống nhất hướng thiết kế với chủ dự án.
  2. Ghi các quyết định vào `DESIGN.md` hoặc tài liệu tương đương của dự án. Mô tả màu sắc, kiểu và cỡ chữ, khoảng cách, bố cục và điểm chuyển bố cục (breakpoint), thành phần (component), tương tác, trạng thái và khả năng tiếp cận.
  3. Dựng `prototype` các màn hình đại diện cho hành trình chính. Trình bản mẫu cùng quy ước thiết kế và **chờ chủ dự án duyệt trước khi triển khai toàn bộ**. Nếu đã có bản mẫu được duyệt cho đúng phạm vi, dùng lại và dẫn nguồn.
* **Dự án đã có UI** — Kiểm tra tài liệu thiết kế, theme, token, component dùng chung và màn hình tương tự. Tái sử dụng các thành phần và quy ước đang áp dụng. Nếu chưa có hệ thống chính thức, rút ra bộ quy ước tối thiểu từ UI hiện có. Với sửa đổi nhỏ, dẫn mẫu sẽ dùng lại, không cần lập thêm tài liệu hay dựng lại prototype. Nêu điểm không nhất quán, phạm vi ảnh hưởng và xin duyệt trước khi thay đổi trên diện rộng.

Trong cả hai trường hợp, thiết kế và kiểm tra các trạng thái phù hợp với luồng đang làm, gồm đang tải, chưa có dữ liệu, lỗi, thành công, thao tác bị vô hiệu hóa và phản hồi khi dữ liệu không hợp lệ.

### Sau khi thay đổi giao diện web

1. Chạy ứng dụng, mở trình duyệt và dùng `webapp-testing` để thao tác trên luồng thực bị ảnh hưởng với dữ liệu thử nghiệm. Chụp và xem ảnh màn hình ở cả ba cỡ **desktop, tablet, mobile**, kể cả khi chỉ đổi CSS. Kiểm tra tràn nội dung, che khuất và khả năng thao tác.
2. Dùng `web-design-guidelines` rà phần đã sửa. Đối chiếu với thiết kế, thử điều hướng bằng bàn phím, kiểm tra thứ tự và dấu hiệu focus, nhãn, thông báo lỗi và độ tương phản. Sửa lỗi do thay đổi gây ra rồi kiểm tra lại.
3. Báo các bước, kết quả mong đợi và thực tế, kích thước từng khung nhìn và đính kèm hoặc dẫn tới ảnh đã che dữ liệu nhạy cảm. Nếu bị chặn, ghi rõ nguyên nhân, cách kiểm tra thay thế và phần chưa kiểm chứng. Chỉ kết luận cho những gì đã thực sự kiểm tra.

## 1. Cơ chế phân tầng tác vụ (3-Lane Routing)

```mermaid
flowchart TD
    A["Nhận yêu cầu từ người dùng"] --> B{"Phân loại mục tiêu"}
    
    B -- "Tra cứu, sửa typo, format, script tạm" --> C["⚡ 1. Tuyến nhanh (Fast Path)<br/>Xử lý trực tiếp, không thủ tục"]
    
    B -- "Ý tưởng mới, bài toán mở, chưa rõ spec" --> D["💡 2. Tuyến Lên ý tưởng (Ideation Path)<br/>Mài sắc yêu cầu, Prototype, Chốt Spec"]
    
    B -- "Yêu cầu triển khai hoặc sửa code" --> E["🏗️ 3. Tuyến triển khai Base Code<br/>Quy trình 5 bước tinh gọn (Ponytail + ducanh-code-rule)"]

    D -->|"Đã chốt phương án và được yêu cầu triển khai"| E
```

---

## 2. Tuyến 1: ⚡ Tuyến nhanh (Fast Path)
* **Áp dụng cho:**
  * Giải đáp thắc mắc kỹ thuật, tra cứu cú pháp, giải thích luồng code.
  * Sửa lỗi chính tả (typo), đổi tên biến đơn lẻ không ảnh hưởng public API.
  * Sửa định dạng (formatting), dọn import thừa không thay đổi hành vi.
  * Chạy các script tạm (scratch), đo đạc nhanh hoặc kiểm tra trạng thái môi trường.
* **Hành động:** Thực hiện trực tiếp, ngắn gọn, dứt điểm ngay mà không cần qua các bước thủ tục.

---

## 3. Tuyến 2: 💡 Tuyến Lên ý tưởng & Mài sắc yêu cầu (Ideation & Discovery)
*Áp dụng khi người dùng có ý tưởng mới, bài toán kinh doanh mở, hoặc yêu cầu còn mơ hồ trước khi bắt tay vào code.*

1. **Khơi gợi & Thử thách ý tưởng (`grilling` / `/grill-me`):**
   * Đóng vai trò đối thoại phản biện (Relentless Interviewer) để bóc tách ý tưởng thành **Cây quyết định (Design Tree)**.
   * Đặt các câu hỏi trúng đích theo từng đợt (rounds) kèm câu trả lời khuyến nghị:
     * Đối tượng thụ hưởng (actor/user) là ai?
     * Luồng chính (happy path) và các trường hợp biên/ngoại lệ (edge cases: rớt mạng, retry, timeout, conflict)?
     * Các ranh giới phi chức năng: Tải dự kiến, bảo mật, thời gian đáp ứng?
2. **Mô hình hóa miền nghiệp vụ (`domain-modeling`):**
   * Thống nhất bảng thuật ngữ chung (Glossary), định hình các Thực thể (Entities), Giá trị (Value Objects), và ranh giới nghiệp vụ (Bounded Contexts) để tránh hiểu nhầm khi code.
3. **Thử nghiệm nhanh không ràng buộc (`prototype`):**
   * Dựng một bản mockup giao diện nhỏ, state model giả lập hoặc script thử nghiệm độc lập (throwaway prototype) để người dùng "sờ tận tay" và cảm nhận luồng xử lý trước khi quyết định đưa vào base code.
4. **Cô đọng thành đặc tả kỹ thuật (`to-spec`):**
   * Tổng hợp thành bản Spec chuẩn: **Problem Statement ➔ Solution ➔ Danh sách User Stories** rõ ràng, sẵn sàng chuyển sang giai đoạn code dự án.

---

## 4. Tuyến 3: 🏗️ Tuyến triển khai Base Code (5 Bước tinh gọn)
*Áp dụng khi đã có yêu cầu/spec rõ ràng và bắt đầu tác động vào mã nguồn dự án.*

### Bước 1: Khảo sát & Tra cứu bộ nhớ (Context & Recall)
* **Tra cứu trí nhớ chia sẻ (`recall`):** Kiểm tra Agent Memory xem dự án đã có quyết định kiến trúc, quy ước đặt tên hay lưu ý đặc biệt nào chưa.
* **Tra cứu đồ thị Graphify trước khi quét file (`graphify`):** Nếu dự án (hoặc `<app>/graphify-out/graph.json` trong monorepo) đã có `graph.json`, chạy `graphify query` / `path` / `explain` / `section` trước để khoanh vùng module và callers với ít token nhất, tránh đọc tràn lan toàn bộ codebase.
* **Đọc codebase trước khi sửa:**
  * Mở bản hiện hành của `ducanh-code-rule` và `ponytail` (mặc định `full`). Đọc quy tắc repo, README, đặc tả, test và cách triển khai gần nhất. Với tài liệu Office, áp dụng mục [đối chiếu Excel và Word](#đối-chiếu-đặc-tả-excel-và-word).
  * Lần theo luồng thực tế từ Controller/Entrypoint ➔ Service ➔ Repository ➔ Database/Client.
  * Đọc các caller liên quan. Trích nguồn thực tế và nêu ngắn gọn kết quả cần đạt, hành vi cần giữ, file dự kiến sửa và cách kiểm chứng. Chạy test liên quan sẵn có trước khi đổi hành vi để có mốc đối chiếu.

### Bước 2: Thiết kế giải pháp & Đề xuất phê duyệt (Design & Propose)
* Với UI, hoàn tất các bước [trước khi triển khai frontend](#trước-khi-triển-khai-frontend) trong phạm vi được giao.
* Dùng `ponytail` để chọn thay đổi nhỏ nhất đáp ứng yêu cầu và áp dụng [ducanh-code-rule](../ducanh-code-rule/SKILL.md) cho mọi ngôn ngữ khi rà tái sử dụng code, chia module đúng trách nhiệm và chọn cách triển khai gọn.
* Với mỗi file, dependency, lớp trừu tượng mới hoặc thay đổi schema, chỉ rõ yêu cầu cần đáp ứng và vì sao phần sẵn có chưa đủ. Giữ test cần thiết, tránh helper trùng lặp, tính năng dự phòng và dọn dẹp ngoài phạm vi.
* Khi giao việc, chuyển cả phạm vi, nguồn, ràng buộc và cách kiểm chứng cho worker. Tự đối chiếu bằng chứng với tài liệu, code và kết quả chạy thực tế.
* Khi thay đổi truy vấn, dùng [sql-query-tuning](../sql-query-tuning/SKILL.md) để kiểm tra cách lấy dữ liệu, index và phân trang.
* **Xác định tiêu chí thành công trước khi viết code (Goal-Driven Execution).** Nêu kết quả mong đợi và cách kiểm chứng. Với việc nhiều bước, ghi kế hoạch ngắn theo mẫu `Bước → Cách kiểm tra → Kết quả cần đạt` cho từng bước.
* **Nguyên tắc "Đề xuất trước khi đổi logic":**
  * Nếu giải pháp tác động tới nghiệp vụ, luồng async, transaction, locking, validation: **Phải trình bày vấn đề, phương án, phạm vi, ưu/nhược điểm và rủi ro cho người dùng phê duyệt** trước khi bắt tay viết code.
  * Chỉ sửa đúng phạm vi đã chốt, không tự ý mở rộng scope.

### Bước 3: Triển khai tinh gọn (The Smallest Complete Change)
* Triển khai phương án đã chốt ở Bước 2 theo cấu trúc của dự án.
* Nếu test hiện có chưa bao phủ thay đổi nghiệp vụ, lỗi hoặc refactor có rủi ro hồi quy, bổ sung hoặc cập nhật test tập trung vào hành vi quan sát được và phần cần giữ. Dùng test tích hợp nếu unit test không kiểm chứng được tương tác giữa DB, transaction hoặc dịch vụ.
* Khi sửa lỗi, viết hoặc dùng lại test hồi quy và chạy trước khi sửa để xác nhận test thất bại đúng vì lỗi cần sửa. Sau khi sửa, chạy lại để xác nhận test đó và các test liên quan đều đạt. Nếu chưa thể chạy test, ghi rõ trở ngại và kiểm tra bằng các bước tái hiện tương đương khi có thể.

### Bước 4: Tự rà soát & Kiểm chứng bằng chứng (Review, Security & Verification)
* **Rà soát chất lượng & Tinh gọn (`ponytail-review`):**
  * Mở `ponytail-review` và tự rà toàn bộ diff của tác vụ, gồm phần đã stage, chưa stage, nội dung file mới, caller và tài liệu liên quan. Đối chiếu từng thay đổi với yêu cầu, bảo toàn chỉnh sửa khác. Sửa lỗi do mình đưa vào rồi rà lại và chạy lại các kiểm tra liên quan.
  * Đánh giá theo thứ tự: Đúng logic ➔ An toàn (transaction, deadlock) ➔ Chịu tải tốt ➔ Tinh gọn (Lean - xóa code thừa, không import bừa bãi).
* Áp dụng [security-audit](../security-audit/SKILL.md) cho bề mặt vừa sửa, gồm truy vấn, phân quyền đối tượng, secret và log.
* **Bằng chứng trước khi công bố (`verification-before-completion`):**
  * Đối chiếu kết quả thực tế với từng tiêu chí ở Bước 2. Nếu chưa đạt, sửa trong phạm vi đã chốt và kiểm tra lại. Nêu rõ tiêu chí chưa đạt hoặc chưa kiểm chứng được khi có trở ngại.
  * Sau thay đổi cuối, chạy test và lệnh build / compile thực tế phù hợp của dự án (ví dụ `mvn test-compile`, `mvn compile`, `gradle build -x test`). Báo ngắn gọn nguồn, phần tái sử dụng hoặc lý do tạo mới, lệnh đã chạy, kết quả và giới hạn. Chỉ ghi nhận skill đã thực sự áp dụng.
  * Khi thay đổi hành vi của UI hoặc API, chạy luồng bị ảnh hưởng và đính kèm bằng chứng trong báo cáo bàn giao hoặc PR. Ghi bước tái hiện, kết quả mong đợi và kết quả thực tế. Dùng ảnh hoặc clip cho UI khi cần thấy giao diện hay thao tác, và kết quả test tích hợp hoặc phản hồi API đã che dữ liệu nhạy cảm cho backend. Nếu không chạy được luồng, ghi rõ điều kiện còn thiếu.
  * Với luồng web, ưu tiên Chrome DevTools (Chrome Debug) trên máy nếu kiểm chứng được hành vi cần xem. Mọi thay đổi UI web đều cần [kiểm tra trên trình duyệt và ảnh ở ba cỡ màn hình](#sau-khi-thay-đổi-giao-diện-web).
  * Chỉ khi lệnh kiểm tra trả về thành công (exit code 0) mới kết luận đã hoàn thành tác vụ.

### Bước 5: Chuẩn hóa Commit & Lưu giữ tri thức (Commit & Housekeeping)
* **Viết Commit chuẩn quốc tế (`conventional-commits`):**
  * Soạn Git Commit Message theo chuẩn Conventional Commits: `<type>(<scope>): <mô tả ngắn bằng thể mệnh lệnh>`. Ví dụ: `feat(order): add idempotency key for checkout`.
  * Tuân thủ tính nguyên tử: 1 commit cho 1 thay đổi logic trọn vẹn.
* **Khi cùng một lỗi phải sửa lần thứ hai**, xác định nguyên nhân chung. Trong phạm vi thay đổi, ưu tiên sửa code hoặc API để ngăn lỗi tái diễn. Nếu cần phát hiện lỗi tự động, dùng lint, compiler hoặc test hồi quy theo chính sách kiểm thử ở Bước 3. Với quy ước cần người đánh giá, ghi một ví dụ đúng vào hướng dẫn của dự án.
* **Lưu tri thức (`remember`):**
  * Nếu trong quá trình làm việc phát hiện ra một gotcha (bẫy kỹ thuật), quy ước ngầm của codebase hoặc quyết định được người dùng phê duyệt, lưu ngắn gọn vào Agent Memory để dùng chung cho các phiên làm việc sau.

