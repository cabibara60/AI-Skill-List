---
name: ducanh-code-rule
description: "Viết, sửa và refactor code đa ngôn ngữ theo cấu trúc project đang mở; ưu tiên tái sử dụng code hiện có, code đơn giản, dễ mở rộng, chia module/package đúng trách nhiệm và design pattern phù hợp. Không cố định ngôn ngữ, phiên bản hay framework."
---

# Ducanh Code Rule

Skill này thay thế `java-code` và áp dụng cho **mọi ngôn ngữ/stack** (Backend, Frontend, Bot/CLI, Mobile, Game...). Khi cập nhật cấu hình hoặc hướng dẫn cho agent, dùng tên và đường dẫn `ducanh-code-rule`, gọi bằng `$ducanh-code-rule`.

Áp dụng khi triển khai, sửa lỗi hoặc refactor code. Dùng các quy tắc chung theo yêu cầu, cấu hình và kiến trúc của project đang mở; không mặc định ngôn ngữ, phiên bản, framework hay mô hình nghiệp vụ.

Đọc hướng dẫn của dự án ở thư mục đang làm, kể cả `AGENTS.md` nếu có. Ưu tiên quy tắc riêng và bản skill dự án đã ghim. Nếu bản đang mở khác bản được yêu cầu, báo rõ chênh lệch trước khi áp dụng phần liên quan. Không ghi đè tùy chỉnh hoặc tự cài thêm skill.

## Yêu cầu cốt lõi của người dùng

- **Đề xuất trước khi thay đổi logic.** Trước khi thay đổi nghiệp vụ hoặc hành vi xử lý, phải trình bày vấn đề và bằng chứng, phương án sửa và phạm vi, ưu/nhược điểm, ảnh hưởng/rủi ro và cách kiểm chứng. Đặc biệt áp dụng cho async, transaction, locking, retry, chuyển trạng thái, validation và refactor làm thay đổi hành vi. Chờ người dùng chọn hoặc chấp thuận phương án rồi mới sửa code. Nếu người dùng đã chỉ rõ phương án/phạm vi hoặc đã chấp thuận chúng, thực hiện đúng phần đó và không hỏi lại cho cùng phương án.
- **Chỉ đọc khi được hỏi, điều tra hoặc review.** Khi chưa được yêu cầu chỉnh sửa, trả lời trực tiếp, không sửa hay tạo file, dựng khung, ghi báo cáo vào repo hoặc commit.
- **Tái hiện trước khi sửa mọi bug, kể cả bug nhỏ.** Xác nhận hành vi mong đợi và chạy test hồi quy trên bản chưa sửa để thấy lỗi đúng như báo cáo. Nếu bị chặn, ghi lý do và dùng bằng chứng tái hiện tương đương với đầu vào và các bước lặp lại được. Nếu chưa tái hiện được, tiếp tục chẩn đoán, báo trở ngại và xin thông tin còn thiếu, không sửa theo phỏng đoán. Sau khi sửa, chạy lại đúng ca đó và các test liên quan.
- **Không tự mở rộng phạm vi sửa lỗi.** Yêu cầu rà soát, kiểm tra, sửa một lỗi hoặc "sửa code thôi" không tự động cho phép bổ sung logic, validation, thay đổi kiến trúc hay cơ chế thực thi ngoài lỗi đã chỉ định. Phân biệt nguyên nhân đã kiểm chứng với rủi ro chỉ suy luận từ code; nêu các đề xuất bổ sung riêng để người dùng quyết định, không dùng rủi ro giả định làm lý do tự thay đổi luồng đang chạy.
- **Giữ bản sửa đúng phạm vi đã chốt.** Khi sửa trường dữ liệu hoặc mapping đã xác định, giữ các cơ chế async/transaction và workflow hiện tại trừ khi người dùng chấp thuận thay đổi chúng. Tái sử dụng hook và cấu trúc hiện có, không tự thêm tầng kiểm tra hoặc lớp điều phối. Trong phạm vi được phép sửa, có thể trực tiếp kiểm tra build và dọn import liên quan mà không đổi hành vi.
- **Sửa đúng chỗ và giữ Git diff sạch (Surgical Changes).** Tuyệt đối không "tiện tay" format lại, sửa comment hay đổi cách thụt lề ở các đoạn code lân cận ngoài phạm vi được yêu cầu. Mọi dòng code thay đổi trong diff đều phải truy vết trực tiếp về yêu cầu của người dùng. Chỉ dọn dẹp import, biến hoặc hàm thừa do chính thay đổi của mình tạo ra; không tự tiện xóa dead code cũ đã có từ trước (chỉ ghi chú nếu thấy cần thiết).
- **Chủ động phản biện sự phức tạp (Push back when warranted).** Nếu có cách tiếp cận đơn giản hơn nhiều hoặc nhận thấy yêu cầu/hướng đi có dấu hiệu over-complicated (tạo quá nhiều lớp trung gian, pattern cồng kềnh cho logic đơn giản), phải thẳng thắn nêu phương án tối giản để người dùng cân nhắc trước khi triển khai; không âm thầm làm theo cách cồng kềnh.
- **Không gắn skill với ngôn ngữ, phiên bản hay framework cụ thể.** Xác định ngôn ngữ, runtime, framework, dependency, namespace và build tool từ project đang mở. Dùng cú pháp/API tương thích với cấu hình đó; chỉ nâng cấp khi nằm trong yêu cầu của người dùng.
- **Ưu tiên code đơn giản, dễ đọc và đúng nghiệp vụ (Simplicity First).** Chọn cách triển khai nhỏ nhất đáp ứng đầy đủ yêu cầu. Không thêm lớp trung gian, interface, generic framework hoặc dependency để phục vụ nhu cầu giả định; không tạo interface/abstraction nếu chỉ có duy nhất một implementation và không có nhu cầu đa hình thực tế; không thêm try-catch, null-check bọc lót cho các trường hợp bất khả thi (impossible scenarios).
- **Luôn code để dễ mở rộng về sau.** Trong phạm vi đã chốt, tổ chức code để có thể bổ sung nghiệp vụ, loại xử lý hoặc tích hợp mới bằng thay đổi cục bộ, hạn chế sửa luồng dùng chung. Đây là tiêu chí thiết kế cho phần đang làm, không phải cho phép triển khai trước tính năng tương lai hoặc tự thay đổi kiến trúc.
- **Trước khi tạo hàm hoặc module dùng chung mới, phải rà code có thể tái sử dụng.** Tìm hàm, helper, component, service và hook tương đương trong module đang sửa và các module dùng chung liên quan; đọc implementation và caller để đối chiếu contract, hành vi null và tác dụng phụ. Ưu tiên gọi lại hoặc mở rộng code hiện có khi phù hợp và không làm sai hành vi của caller hiện tại. Chỉ tạo hàm/module dùng chung mới khi code hiện có không đáp ứng hợp lý; nêu ngắn phần khác biệt trong báo cáo thay đổi, không sao chép logic rồi chỉ đổi tên. Áp dụng cùng bước rà soát trước khi thêm class/type, DTO/schema, subclass, converter hoặc wrapper; không tạo cấu trúc mới chỉ để tách luồng hoặc chuyển đổi dữ liệu không cần thiết. Nếu việc mở rộng làm thay đổi logic, tuân thủ quy tắc đề xuất và chấp thuận ở trên.
- **DTO/Schema dùng chung có thể có trường không áp dụng cho một luồng.** Tiếp tục dùng cấu trúc chung và bỏ qua trường đó trong xử lý của luồng tương ứng nếu vẫn đáp ứng nghiệp vụ. Không tạo DTO/type riêng chỉ để ẩn hoặc bỏ một trường, không làm thay đổi các luồng vẫn sử dụng trường đó. Nếu API/hàm hiện tại đã trả trực tiếp được giá trị đúng kiểu người dùng yêu cầu, dùng luôn cấu trúc hiện có.
- **Chỉ comment khi cần thiết.** Comment giải thích lý do, quy tắc nghiệp vụ khó suy ra, giới hạn tích hợp hoặc quyết định có chủ đích. Ưu tiên tên rõ nghĩa và tách hàm hợp lý. Không comment diễn giải lại từng dòng, thêm thông tin tác giả/ngày tạo, sinh doc-comment hình thức hay giữ code đã comment out.

## Chọn cách triển khai gọn trước khi viết code

- Trước khi sửa, rà luồng dữ liệu, caller và code có sẵn; chọn cách ít bước, ít truy vấn và ít chuyển đổi trung gian nhất mà vẫn đúng nghiệp vụ, dễ đọc và dễ debug. Không viết cách vòng vèo trước rồi mới tính chuyện tối ưu.
- Với dữ liệu lấy từ DB mà có thể lấy hợp lý ngay trong truy vấn hiện tại, ưu tiên projection, JOIN hoặc EXISTS tại tầng truy cập dữ liệu; tránh query thêm rồi gom map/list và đối chiếu lại trong code ứng dụng. Kiểm tra tính duy nhất của khóa, null, phân trang, count và chi phí truy vấn trước khi chọn; không mặc định đẩy mọi nghiệp vụ xuống SQL.
- Chỉ thêm class/module, hàm con, wrapper, collection hoặc bước mapping khi có trách nhiệm hay lợi ích rõ ràng. Không tách vụn luồng hoặc thêm cấu trúc trung gian chỉ để phục vụ cách triển khai do mình tạo ra; tận dụng cấu trúc và trường dữ liệu đã có.
- Ngắn gọn phải đi cùng dễ hiểu: không nén thành chuỗi biểu thức, ternary lồng nhau hoặc truy vấn khó đọc để giảm số dòng. Đưa điều kiện bất biến ra ngoài vòng lặp và bỏ bước xử lý lặp, chuyển đổi qua lại, biến trung gian không cần thiết.
- Trước khi bàn giao, tự rà từng phần mới: có thể dùng code hiện có, tính trực tiếp ở nơi đã có dữ liệu hoặc bỏ hẳn bước nào không? Giữ nguyên hợp đồng API và điều kiện nghiệp vụ khi rút gọn; không tuyên bố nhanh hơn nếu chưa đo.

## Đọc ngữ cảnh trước khi sửa

1. Khi bắt đầu hoặc tiếp tục, xác minh repo, remote, workspace/worktree, nhánh/base và thay đổi mới nhất của chủ dự án. Mở `ponytail` (mặc định `full`). Đọc README, đặc tả, test, hướng dẫn áp dụng cho repository, trạng thái thay đổi hiện tại và file cấu hình/build liên quan (`pom.xml`, `build.gradle`, `package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml` hoặc tương đương).
2. Lần theo luồng cần sửa và cách triển khai gần nhất từ điểm vào qua xử lý nghiệp vụ, dữ liệu/tích hợp đến kết quả và các caller. Dẫn nguồn cho mục tiêu, hành vi cần giữ, file dự kiến sửa và cách kiểm chứng.
3. Đọc các phần liên quan trong [quy tắc kiến trúc và triển khai đa ngôn ngữ](references/project-conventions.md), rồi đối chiếu với cấu hình và mã nguồn hiện tại trước khi áp dụng.
4. Theo cách tổ chức module/package, quản lý dependency, xử lý lỗi và persistence của dự án đang sửa. Áp dụng nguyên tắc và sở thích của người dùng trong phạm vi yêu cầu; không áp đặt kiến trúc hoặc công nghệ khác lên project.
5. Xác định phần xử lý ổn định và phần có thể thay đổi theo từng nghiệp vụ; tìm điểm mở rộng hiện có trước khi chọn cách triển khai. Nếu cần đổi kiến trúc hoặc contract để mở rộng, đề xuất và chờ chấp thuận theo quy tắc ở trên.

Khi review và trước khi triển khai theo Excel/Word, kiểm tra phiên bản gốc, gạch ngang cả ô hoặc một phần chữ, comments, Track Changes, chú giải màu và lịch sử sửa đổi. Dẫn `sheet!ô` hoặc mục Word cho phần còn hiệu lực và phần đã bỏ, đối chiếu với code, caller và test. Chỉ triển khai phần còn hiệu lực. Nếu chỉ có văn bản thuần, mất định dạng hoặc chưa rõ, nêu giới hạn và lấy bản đủ thông tin. Nếu vẫn thiếu bằng chứng, hỏi và chờ xác nhận trước khi kết luận hay sửa phần phụ thuộc.

Trước khi dựng khung cho dự án hoặc nền tảng mới, đối chiếu thiết kế đã được chủ dự án duyệt trong `DESIGN.md` hoặc tài liệu tương đương theo `project-coding-workflow`. Dẫn nguồn hiện có, không chép lại. Sửa nhỏ theo mẫu sẵn có không cần vòng duyệt thiết kế riêng.

Với mỗi file, dependency, cấu hình, lớp trừu tượng mới hoặc thay đổi schema, nêu yêu cầu cụ thể và vì sao không thể dùng lại phần sẵn có. Không thêm cấu hình chưa dùng hoặc tự refactor ngoài phạm vi. Giữ các test cần thiết.

## Chia module và cấu trúc dự án theo trách nhiệm

- **Bám sát kiến trúc sẵn có của repo trước.** Khi sửa dự án đang có, tuân theo quy ước đặt tên và phân tách hiện tại; không di chuyển hàng loạt file hay đổi cấu trúc thư mục ngoài phạm vi yêu cầu.
- **Tổ chức theo feature/domain, tách tầng rõ bên trong.** Đặt code riêng của nghiệp vụ trong đúng feature/module sở hữu nó; chỉ tạo những thư mục/module thật sự có code (không dựng khung thư mục rỗng hình thức).
- **Giữ chiều phụ thuộc một chiều rõ ràng:** `Entrypoint / UI / Controller → Business / Service → Data / Repository / External Client → Shared / Core`. Tránh phụ thuộc vòng và không gọi ngược tầng entrypoint/UI từ tầng nghiệp vụ.
- **Mẫu phân ranh giới chuẩn theo loại dự án** (áp dụng khi tạo dự án hoặc module mới):
  - **Backend API / Service:** chia theo `domain/<feature>` hoặc `modules/<feature>` với các tầng thực tế cần dùng: `controller/handler` (nhận & validate đầu vào) → `service/usecase` (nghiệp vụ & điều phối transaction) → `repository/client` (truy cập dữ liệu & gọi hệ thống ngoài), cùng `dto/schema`, `model/entity`, `mapper` (chỉ khi cần mapping riêng).
  - **Frontend / Web / Mobile UI:** chia theo `features/<feature>` (UI components, state/hooks, api client, types) tách biệt với `shared/ui` (component hiển thị thuần dùng chung) và `shared/lib` (tiện ích độc lập nghiệp vụ); không trộn logic gọi API hoặc xử lý nghiệp vụ phức tạp trực tiếp vào component hiển thị.
  - **Bot / CLI / Worker / Script:** tách `commands/entrypoints` (nhận lệnh/sự kiện & parse tham số) → `services/handlers` (luồng nghiệp vụ) → `clients/adapters` (API, DB, file, storage) + `config/constants`.
  - **Game / Ứng dụng tương tác:** tách dữ liệu cấu hình tĩnh, luật/trạng thái cốt lõi (core logic) và lớp hiển thị/điều khiển (UI, input, render).
- **Giữ ranh giới cho phần dùng chung:** Chỉ đưa code vào `shared` / `common` khi thực sự có từ nhiều feature/module cùng dùng. Helper chỉ phục vụ một feature phải ở trong feature đó; tránh biến `utils`, `common` hoặc một service lớn thành nơi gom mọi nghiệp vụ.
- **Không ép interface/tầng rỗng:** Chỉ đặt `impl` hoặc tách interface khi dự án đang dùng quy ước đó hoặc thực sự có nhiều implementation/nhu cầu thay thế.

## Tái sử dụng code và quản lý constants

- Trước khi viết logic mới, tìm và tái sử dụng hàm, module, component hoặc constants phù hợp đã có. Với xử lý cần dùng ở nhiều nơi như định dạng ngày giờ, chuẩn hóa dữ liệu hay phân trang, đưa phần chung vào một module/helper đúng trách nhiệm, nhận tham số rõ ràng thay vì copy-paste giữa các nơi.
- Tập trung các hằng số dùng lại như đường dẫn API, định dạng ngày giờ, tên khóa cấu hình và mã quy ước vào file/module constants hoặc nơi sở hữu chúng theo cấu trúc project; không rải literal ở nhiều nơi. Tái sử dụng hằng hiện có. Giá trị thay đổi theo môi trường vẫn lấy từ config/env.
- Giữ helper dùng chung độc lập với nghiệp vụ của một luồng. Ví dụ, module xử lý ngày giờ chỉ chuyển đổi/định dạng thời gian; tầng nghiệp vụ mới quyết định giới hạn thời hạn và thông báo lỗi.
- Chọn hàm hoặc module nhỏ, tham số rõ ràng và cách gọi đơn giản. Chỉ tách phần có thể tái sử dụng thực tế; không thêm interface, base class hoặc framework chỉ để dự phòng.

## Thiết kế để dễ mở rộng

- Tách phần dùng chung khỏi quy tắc đặc thù tại đúng ranh giới trách nhiệm; không trộn điều phối, lựa chọn biến thể và chi tiết xử lý vào một hàm lớn. Giữ API, schema và hành vi hiện tại khi yêu cầu không thay đổi chúng.
- Ưu tiên hook, strategy, registry hoặc cơ chế dependency injection/composition đã có để thêm cách xử lý mới. Tránh rải cùng điều kiện theo loại, mã nghiệp vụ hoặc nhà cung cấp ở nhiều nơi khiến mỗi lần mở rộng phải sửa đồng loạt.
- Đặt cấu hình và quy tắc thay đổi tại nơi sở hữu rõ ràng, thay vì hard-code phân tán. Chỉ tách interface, implementation hoặc lớp trừu tượng mới khi có biến thể thực tế hoặc nhu cầu mở rộng đã được xác nhận; vài nhánh ổn định vẫn có thể dùng hàm và điều kiện trực tiếp.
- Trước khi bàn giao, rà xem thêm một trường hợp tương tự sẽ phải sửa những chỗ nào và liệu có làm ảnh hưởng các luồng hiện có. Nếu cách triển khai buộc sửa nhiều phần không liên quan, thu hẹp điểm thay đổi trong phạm vi được phép; không tự viết thêm trường hợp tương lai để minh họa.

## Áp dụng design pattern có mục đích

Ưu tiên pattern đã có trong luồng đang sửa. Chọn pattern khi có tình huống thực tế phù hợp, không cố đưa tất cả pattern vào một thay đổi.

| Pattern | Khi phù hợp | Cách giữ đơn giản |
| --- | --- | --- |
| Strategy | Cùng một thao tác có nhiều cách xử lý theo domain, loại giao dịch hoặc nhà cung cấp | Mỗi implementation/hàm xử lý có trách nhiệm rõ; giữ đúng điều kiện chọn strategy. |
| Factory / Registry | Cần chọn implementation từ các strategy/handler đã đăng ký | Tái sử dụng DI hoặc map/registry hiện có; xử lý khóa không hợp lệ hoặc đăng ký trùng một cách rõ ràng. |
| Adapter | Cần chuyển hợp đồng của thư viện hoặc hệ thống bên ngoài sang hợp đồng nội bộ | Giới hạn chuyển đổi ở biên tích hợp; tránh để chi tiết bên ngoài lan vào nghiệp vụ. |
| Template Method | Nhiều luồng có thứ tự bước ổn định và chỉ khác một vài bước | Mở rộng hook/callback có sẵn nếu phù hợp; chỉ tạo base class mới khi có phần dùng chung thực tế và quan hệ kế thừa hợp lý. |
| Builder / Options Object | Khởi tạo đối tượng hoặc gọi hàm có nhiều tham số tùy chọn khiến lời gọi khó đọc | Dùng builder/options object theo idiomatic của ngôn ngữ; constructor hoặc factory đơn giản vẫn phù hợp khi ít tham số. |

Với ít nhánh xử lý ổn định, một hàm rõ ràng hoặc điều kiện trực tiếp có thể đủ. Khi dùng pattern, có thể giải thích ngắn trong phần báo cáo thay đổi; không cần thêm comment vào code chỉ để nêu tên pattern.

## Triển khai trong phạm vi yêu cầu

- Dùng tên module, class, hàm và biến thể hiện ý nghĩa nghiệp vụ. Tách hàm theo trách nhiệm, dùng guard clause khi giúp giảm lồng điều kiện; chọn cách viết idiomatic, dễ đọc nhất của ngôn ngữ đang dùng.
- Theo cách quản lý dependency của project; ưu tiên truyền dependency rõ ràng (constructor/parameter injection) thay vì phụ thuộc ngầm vào global state. Tái sử dụng thư viện, mapper và helper nếu project đã có.
- Giữ hợp đồng API/JSON/schema, mã lỗi, trạng thái HTTP, phân trang và hành vi null hiện tại, trừ khi yêu cầu thay đổi chúng. Tái sử dụng DTO/type, response wrapper, enum lỗi và exception/error handler của project.
- Với ghi dữ liệu, xác định nguồn dữ liệu và ranh giới transaction thực tế từ repository/model/config. Tên thư mục hay module chưa đủ để xác định datasource. Không giả định transaction của một nguồn dữ liệu sẽ rollback dữ liệu ở nguồn khác.
- Giữ quy tắc quyền truy cập, người xử lý, trạng thái giao dịch, lịch sử và thông báo của use case đang sửa. Kiểm tra các điều kiện này trước khi ghi dữ liệu hoặc gọi tác vụ có tác dụng phụ.
- Giữ kiểu dữ liệu, đơn vị tiền, scale, quy tắc làm tròn và định dạng thời gian theo contract hiện tại. Không thay kiểu dữ liệu hàng loạt; tránh dùng số thực dấu phẩy động (float) cho tiền tệ hoặc phép tính yêu cầu độ chính xác thập phân.
- Dùng parameter binding cho dữ liệu đầu vào trong truy vấn; không nối trực tiếp giá trị người dùng vào SQL hoặc query động. Giữ đồng nhất điều kiện lọc giữa truy vấn dữ liệu và truy vấn đếm.
- **Luôn log dữ liệu request và response khi gọi ra ngoài.** Với mỗi lời gọi external API hoặc hệ thống bên ngoài trong phần code đang triển khai/chỉnh sửa, log payload request trước khi gửi và payload response sau khi nhận; không chỉ log thông báo bắt đầu/kết thúc. Kèm endpoint/hệ thống đích, trạng thái phản hồi và requestId/correlationId hiện có để đối chiếu. Khi timeout hoặc lỗi không nhận được response, log lỗi tương ứng cùng thông tin nhận diện request. Che hoặc loại bỏ credential, token, mật khẩu và các trường nhạy cảm trước khi ghi log; vẫn log các trường nghiệp vụ còn lại. Tái sử dụng cơ chế logging/masking chung của project, tránh log trùng ở nhiều tầng.

## Kiểm tra và bàn giao

- Mở `ponytail-review` và rà toàn bộ diff của tác vụ (đã stage, chưa stage và nội dung file mới), caller và tài liệu. Đối chiếu với yêu cầu, giữ nguyên chỉnh sửa khác. Sửa lỗi do mình đưa vào rồi rà và kiểm tra lại.
- Chạy test, build/compile và luồng bị ảnh hưởng bằng công cụ phù hợp của repo, gồm typecheck hoặc lint nếu áp dụng. Kiểm tra import, caller, mapping, nhánh nghiệp vụ và cấu hình dependency liên quan. Với thanh toán, hoàn tiền, xác thực hoặc phân quyền, kiểm chứng thêm ca lỗi, yêu cầu lặp, rollback và truy cập bị từ chối theo từng luồng.
- Báo lệnh đã chạy và kết quả. Nếu thiếu runtime, SDK, dependency nội bộ hoặc tài nguyên môi trường làm chặn kiểm tra, nêu đúng nguyên nhân và phần chưa xác minh; không tự nâng phiên bản hoặc thay thư viện chỉ để làm build chạy qua.
- Báo cáo ngắn gọn thay đổi chính, cách đã kiểm tra và giới hạn còn lại. Không khẳng định đã kiểm tra thành công nếu chưa chạy hoặc lệnh thất bại. Dẫn nguồn, nêu phần tái sử dụng hoặc lý do tạo mới. Chỉ ghi nhận skill đã thực sự áp dụng.
