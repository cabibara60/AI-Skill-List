# Bảo trì AI-Skill-List

Phạm vi của repo là danh mục, nguồn, phiên bản chuẩn, tài liệu, công cụ kiểm tra và các skill nội bộ trong `skills/`. [Mẫu cho dự án khác](mau/AGENTS.md) là ví dụ để chọn từng dòng. Các skill trong mẫu không phải phụ thuộc bắt buộc của kho này.

1. Đọc [README](README.md) và [danh mục](DANH-MUC.md) trước khi sửa. Viết tiếng Việt, giữ nguyên tên lệnh và tên skill. Giữ hướng dẫn [gọi tay](GOI-SKILL-THU-CONG.md), kể cả điều kiện chỉ gọi khi có yêu cầu.
2. Khi thêm hoặc nâng skill, ghi nguồn chính chủ, đường dẫn thư mục, bản phát hành hoặc commit, phạm vi và phụ thuộc. Kiểm tra cả `SKILL.md`, tài liệu, script, giấy phép và quyền thực thi. Nguồn mới chưa có bản chuẩn phải ghi rõ. Không nhập cả kho bên ngoài hay tự cài lên máy.
3. Sau khi stage một skill nội bộ, chạy `git write-tree` rồi `git ls-tree <mã-vừa-in> skills/`. Cập nhật mã cây tương ứng trong [bảng phiên bản](DANH-MUC.md#phiên-bản-chuẩn) và ví dụ có dùng bản đó. Nếu đổi quy tắc, đối chiếu workflow, hướng dẫn Orca Loop và mẫu giao việc. Giữ tùy chỉnh của dự án đích khi hướng dẫn nâng cấp.
4. Kiểm tra liên kết, tiêu đề, các lệnh và `git diff --check`. Với lệnh có ghi dữ liệu, chỉ thử ở thư mục mẫu. Kiểm tra cả trường hợp đã có skill cùng tên. Nêu rõ hệ điều hành đã thử và phần chỉ kiểm tra cú pháp.
5. Không đưa vào Git đường dẫn cá nhân, symlink hoặc junction phụ thuộc máy, tệp khóa của người dùng, cache, đồ thị hay cấu hình riêng. Hướng dẫn cho máy khác cần dùng biến môi trường và đường dẫn tương đối trong dự án.
6. Khi thay đổi mốc hoặc phụ thuộc được kiểm tra, đối chiếu [catalog.json](catalog.json), [các bộ](profiles/sets.json) và [hướng dẫn kiểm tra](KIEM-TRA.md). Mã cây nội bộ lấy theo bước 3. Chạy `python3 -B -m unittest discover -s tests` hoặc `py -3 -B -m unittest discover -s tests`. Giữ chế độ mặc định chỉ đọc và chỉ gọi tay theo yêu cầu.
