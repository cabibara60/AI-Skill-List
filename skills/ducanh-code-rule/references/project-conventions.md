# Quy tắc kiến trúc và triển khai đa ngôn ngữ

Áp dụng các quy tắc dưới đây theo yêu cầu và kiến trúc của project đang mở. Đọc cấu hình build/runtime, code liên quan và quy ước của repository trước khi sửa; không mặc định ngôn ngữ, phiên bản, framework, tên module hay mô hình nghiệp vụ.

## Cấu trúc module và trách nhiệm

- Đặt code trong module, package hoặc thư mục feature sở hữu trách nhiệm của nó. Theo cách tổ chức hiện có theo domain/feature hoặc theo tầng; tránh đưa code riêng của một nghiệp vụ vào `shared`/`common`/`utils`.
- Giữ ranh giới rõ giữa các tầng: điểm vào (controller, handler, UI component, CLI command) tiếp nhận & validate đầu vào rồi chuyển tiếp cho tầng xử lý nghiệp vụ; tầng truy cập dữ liệu/adapter phụ trách persistence và tích hợp ngoài. Với kiến trúc khác, giữ ranh giới tương ứng của project.
- Tái sử dụng module, component và cơ chế dependency injection/composition đang có. Khi có nhiều implementation, kiểm tra cách chọn dependency, vòng đời và cấu hình đăng ký; không dựa vào tên class/file để suy đoán implementation thực tế.
- Chỉ tách interface, base class hoặc module dùng chung khi có nhu cầu cụ thể; không tạo interface/abstraction nếu chỉ có duy nhất một implementation đơn lẻ và không có nhu cầu đa hình thực tế. Ưu tiên cấu trúc nhỏ nhất giải quyết được yêu cầu. Không thêm try-catch hay null-check phòng ngừa cho các kịch bản bất khả thi.

## Chọn và mở rộng design pattern

- Bắt đầu bằng cách triển khai trực tiếp. Dùng pattern khi nó giải quyết sự lặp lại hoặc biến thể đã tồn tại; không thêm pattern chỉ để chuẩn bị cho nhu cầu giả định.
- Với Strategy, xác định điều kiện chọn và cách xử lý trường hợp không khớp hoặc khớp nhiều implementation theo hợp đồng nghiệp vụ. Không tự đổi thứ tự ưu tiên hoặc fallback của cơ chế hiện có.
- Với Factory hoặc registry, kiểm tra khóa tra cứu, quy tắc đăng ký và xử lý khóa không hợp lệ. Giữ cấu hình nhất quán với nơi sử dụng.
- Với Template Method, chỉ mở rộng khi luồng mới phù hợp hợp đồng, thứ tự xử lý và các hook của base class. Nếu không phù hợp, chọn cách triển khai độc lập hoặc composition thay vì ép kế thừa.

## Persistence và transaction

- Lần theo entity/model, repository và cấu hình để xác định dữ liệu thuộc nguồn nào. Trong ứng dụng có nhiều datasource/schema, chọn đúng kết nối và transaction manager; không suy ra từ tên API hoặc domain gọi vào.
- Xác định ranh giới transaction theo thao tác cần nhất quán. Kiểm tra hành vi commit, rollback, propagation và cơ chế proxy/interceptor nếu framework sử dụng chúng.
- Không giả định một transaction cục bộ bao phủ nhiều datasource hoặc dịch vụ bên ngoài. Khi yêu cầu cần phối hợp các tài nguyên đó, xác minh cơ chế hiện có và đề xuất thay đổi trong phạm vi được chấp thuận.
- Bind parameter khi tạo truy vấn. Với tìm kiếm và phân trang, giữ điều kiện lọc nhất quán giữa truy vấn dữ liệu và truy vấn đếm; kiểm tra thứ tự sắp xếp, số trang, kích thước trang và tổng bản ghi theo contract.
- Giữ các ràng buộc và cơ chế xử lý đồng thời mà nghiệp vụ đang dựa vào. Chỉ thêm hoặc đổi locking, retry và cơ chế chống xử lý trùng khi đã có yêu cầu hoặc phương án được chấp thuận.

## Contract dữ liệu, response, lỗi và mapping

- Theo hợp đồng dữ liệu đang được caller sử dụng: tên trường, kiểu dữ liệu, nullability, giá trị mặc định, serialization và cấu trúc phân trang. Xem cả nơi tạo và nơi đọc dữ liệu trước khi sửa.
- Dùng cơ chế response và xử lý lỗi của project. Khi refactor, giữ ý nghĩa mã lỗi, HTTP status nếu có, thông điệp và cách ánh xạ lỗi; thay đổi hành vi phải nằm trong phạm vi được chấp thuận.
- Đặt validation ở ranh giới phù hợp với trách nhiệm của module. Phân biệt đầu vào không hợp lệ, lỗi nghiệp vụ và lỗi hạ tầng theo quy ước hiện có.
- Khi dùng công cụ sinh code hoặc mapper (codegen, OpenAPI generator, Prisma/ORM schema, annotation processor...), sửa nguồn khai báo và cấu hình; không sửa trực tiếp file sinh tự động trong thư mục build/generated.
- Đọc cấu hình build/package để xác định dependency, compiler/codegen và namespace đang dùng. Không tự nâng phiên bản hoặc migration framework trong một thay đổi không yêu cầu việc đó.

## Kiểu dữ liệu và tính đúng nghiệp vụ

- Với tiền, số lượng và tỷ lệ, xác định đơn vị, độ chính xác, scale và quy tắc làm tròn. Dùng kiểu phù hợp với contract, như số nguyên theo đơn vị nhỏ nhất hoặc kiểu thập phân chính xác (`Decimal`, `BigDecimal`...); tránh sai số dấu phẩy động trong phép tính yêu cầu độ chính xác thập phân.
- Với ngày giờ, làm rõ đó là thời điểm tuyệt đối, ngày lịch hay giờ địa phương. Giữ format, timezone và ranh giới khoảng lọc nhất quán giữa API, xử lý nghiệp vụ và nơi lưu trữ.
- Lấy danh tính và quyền từ cơ chế xác thực được project tin cậy. Kiểm tra điều kiện chuyển trạng thái và quyền thao tác ở nơi thực thi nghiệp vụ.
- Khi sửa một luồng, rà cả các tác động liên quan như lịch sử, audit, sự kiện và thông báo. Giữ tính nhất quán của các bước đã có; không tự bổ sung tác động mới ngoài yêu cầu.
- Log đủ để chẩn đoán và theo dõi luồng. Không ghi credential, token hoặc payload chứa dữ liệu nhạy cảm vào log.

## Kiểm tra và bàn giao

- Đọc file cấu hình/build và dùng wrapper hoặc công cụ đã có để kiểm tra phần thay đổi (compile, typecheck, lint, test). Chọn lệnh theo module, build system và môi trường thực tế.
- Nếu thiếu runtime, SDK, dependency hoặc tài nguyên môi trường, báo rõ phần chưa kiểm chứng. Không thay thư viện hoặc nâng phiên bản chỉ để làm build thành công.
- Kiểm tra diff, caller và các hợp đồng bị ảnh hưởng; báo ngắn thay đổi, cách đã kiểm tra và giới hạn còn lại.
