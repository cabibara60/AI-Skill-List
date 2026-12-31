# AI-Skill-List

**Lưu chung trên từng máy, bật riêng theo dự án.** Máy mới có thể dùng lại cùng danh mục, nguồn và phiên bản. Mỗi dự án quyết định cần skill nào, lúc nào dùng và có giữ bản riêng hay không.

[Đồng bộ trên Linux, macOS và Windows](DONG-BO.md) · [Danh mục và phiên bản chuẩn](DANH-MUC.md#phiên-bản-chuẩn) · [Mẫu AGENTS.md](mau/AGENTS.md) · [Ví dụ gọi tay](GOI-SKILL-THU-CONG.md)

## Giao việc bằng tiếng Việt

Ví dụ, “Đề xuất hai cách sửa màn đăng nhập APK, khoan code.” Agent đọc quy tắc dự án, chọn phần thiết kế, so sánh với giao diện sẵn có rồi dừng ở phương án. Khi giao triển khai, yêu cầu agent báo phép thử, kết quả và phần chưa kiểm chứng. Những skill [chỉ gọi tay](GOI-SKILL-THU-CONG.md) vẫn cần người dùng gọi đích danh.

Để dùng lại ở các phiên sau, ghép các dòng phù hợp từ [mẫu AGENTS.md](mau/AGENTS.md) vào dự án. Có thể lưu [cấu hình mẫu](mau/skill-check.json) tại `.agents/skill-check.json` sau khi chọn bộ phù hợp. [Kiểm tra skill](KIEM-TRA.md) bằng Python 3.10+ và Git. Ví dụ chạy từ AI-Skill-List, thay đường dẫn bằng thư mục ứng dụng.

```bash
python3 -B scripts/skill-check.py --project ../my-app
```

```powershell
py -3 -B scripts/skill-check.py --project ..\my-app
```

Mặc định chỉ đọc. Dùng `--portable` trước khi chuyển máy để tìm tệp còn thiếu trong bản commit hiện tại. Tên bộ và điều kiện sử dụng nằm ở [bảng chọn theo công việc](KIEM-TRA.md#chọn-theo-công-việc).

## Chọn nơi lưu

| Phạm vi | Khi nào chọn | Cách dùng với Codex |
|---|---|---|
| Chung cho người dùng | Thường dùng ở nhiều nơi, như `humanizer`, `docx`, `find-skills`. Giữ công cụ phù hợp với máy như Orca hoặc Graphify nếu nhiều dự án cần | Cài một lần ở `~/.agents/skills/` hoặc dùng bản có sẵn của nền tảng. Chỉ chọn những mục thực sự cần |
| Thư viện của máy | Chỉ vài dự án cần, như SQL, thiết kế giao diện, phân tích Android hoặc thiết lập ticket | Lưu ngoài các thư mục agent tự quét. Đọc theo đường dẫn khi dùng một lần. Khi cần thường xuyên, xem [cách bật trong dự án](DONG-BO.md#bật-một-skill-cho-một-dự-án). Trên Windows tránh junction trong worktree |
| Bản riêng của dự án | Có tùy chỉnh, cần ghim độc lập hoặc phải dùng ngay sau khi clone | Lưu thư mục thật tại `.agents/skills/<tên>/` trong Git nếu giấy phép cho phép. Giữ nguồn, phiên bản gốc, ghi chú sửa đổi và giấy phép. Nếu không thể phân phối, ghi cách lấy đúng bản |
| Riêng một bot | Hướng dẫn chỉ dành cho bot đó | Giữ trong phạm vi bot. Không đồng bộ sang máy khác như skill dùng chung |

Hai dự án có thể [đọc cùng một bản](GOI-SKILL-THU-CONG.md#gọi-từ-thư-viện) `ducanh-code-rule` trên máy. Dự án có quy tắc khác giữ bản của mình trong Git. Nâng thư viện phải giữ nguyên bản riêng đó.

## Bắt đầu ở một máy khác

1. [Clone AI-Skill-List](DONG-BO.md#chuẩn-bị-thư-viện) ngoài thư mục tự nạp. Repo chứa sáu skill nội bộ trong `skills/` và [danh mục nguồn ngoài](DANH-MUC.md). Clone hoặc pull chỉ cập nhật bản nguồn.
2. Mở đúng checkout hay worktree của **dự án đích**. Đọc quy tắc hiện hành. Nếu đang chuẩn bị hướng dẫn cho nhóm, ghép các dòng cần dùng từ [mẫu](mau/AGENTS.md) vào `AGENTS.md`, giữ nội dung đã có. Khai báo không tự cài hay bật skill.
3. [Kiểm tra trước](DONG-BO.md#kiểm-tra-trong-dự-án). Ghi riêng những gì **dùng được trong phiên**, **chỉ có trên máy** và **chưa cài**. Nếu lệch phiên bản hoặc chưa thử được, ghi rõ. Tên trong menu chưa chứng minh CLI, engine, hook hoặc dịch vụ hoạt động.
4. Bổ sung đúng phần thiếu được phép. [REA chỉ dành cho DA-NAS](DONG-BO.md#rea-cho-da-nas). Mở phiên mới trong và ngoài dự án, kiểm tra lại bản agent nhận và thử một yêu cầu chỉ đọc. Sau này [đồng bộ từng mục](DONG-BO.md#đồng-bộ-và-nâng-cấp) theo cùng cách.

## Máy đã cài theo cách cũ

- Kiểm kê tên trong `SKILL.md`, nguồn, phiên bản, đường dẫn thật, liên kết, tệp khóa, hook và tùy chỉnh. Tìm nơi còn sử dụng, kể cả bot, plugin và worktree khác.
- Sao lưu trước khi chuyển, giữ đủ tệp đi kèm và thông tin khôi phục ở ngoài thư mục tự nạp. Thử bản sao. Không di chuyển bản do công cụ quản lý hoặc đích của liên kết đang dùng.
- Chuyển từng mục chuyên biệt sang thư viện khi đã xác nhận nhu cầu. Kiểm tra lại các dự án phụ thuộc trước khi dọn bản dư. Chưa rõ nguồn hoặc còn khác biệt thì giữ nguyên. Nếu cần hoàn tác, khôi phục bản cũ, liên kết và tệp khóa tương ứng.

Khi thêm nguồn hoặc đổi bản chuẩn, làm theo [quy tắc bảo trì danh mục](AGENTS.md).
