# Bài 024 – AWS CloudShell

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Mình muốn giới thiệu một phương án thay thế cho việc dùng terminal trên máy để chạy lệnh AWS: **CloudShell**.

CloudShell là biểu tượng ở **góc trên bên phải** màn hình Console. Nếu không thấy, hãy kiểm tra **các Region có hỗ trợ CloudShell**, vì nó **không có ở mọi Region** (xem phần FAQ của CloudShell). Nếu muốn làm theo, nên dùng một Region có CloudShell. Nhưng nếu không dùng CloudShell cũng hoàn toàn ổn – terminal trên máy đã chạy được thì cứ dùng.

Mở CloudShell, đợi khoảng một phút để môi trường khởi động. Sau đó bạn có thể chạy lệnh, ví dụ lệnh AWS – CLI **đã được cài sẵn**. Gõ `aws --version` thấy đang dùng **version 2**. CloudShell về cơ bản là **một terminal trên cloud của AWS, miễn phí sử dụng**.

**Điểm hay:**
- Khi dùng CLI, ví dụ `aws iam list-users`, lời gọi API sẽ dùng **chính thông tin đăng nhập của tài khoản bạn đang dùng trên Console** – vì thế lệnh chạy được mà không cần `aws configure`.
- Có thể chỉ định region bằng tham số `--region`, nhưng **mặc định region là region bạn đang đăng nhập** trên Console.
- Có **bộ lưu trữ riêng**: ví dụ chạy `echo test > demo.txt` tạo file chứa chữ "test". Nếu **khởi động lại CloudShell, file vẫn còn** – các file bạn tạo trong môi trường CloudShell được giữ lại.
- **Tùy chỉnh** được: cỡ chữ (nhỏ/vừa/lớn), theme (sáng/tối), Safe paste…
- **Tải file xuống / tải file lên**: ví dụ lấy đường dẫn đầy đủ của `demo.txt` → **Actions → Download file** → tải về máy. Ngược lại có thể **Upload file** vào môi trường CloudShell. Với giảng viên, đây là tính năng "cứu cánh".
- Có thể mở **nhiều tab**, **chia cột** (split) để có hai terminal cùng lúc.

**Tóm lại:**
1. CloudShell **chỉ có ở một số Region** – nếu muốn dùng, chọn Region có hỗ trợ.
2. Nếu không dùng được CloudShell, dùng terminal đã cấu hình trước đó là được. Trong khóa học, dùng CloudShell hay terminal đều ổn.
3. Hãy nhớ tính năng upload/download file của CloudShell.

---

## 2. Phân tích & tóm tắt kiến thức

| Đặc điểm | CloudShell |
|---|---|
| Là gì | Terminal trên trình duyệt, chạy trong AWS |
| Chi phí | **Miễn phí** |
| AWS CLI | **Cài sẵn** (v2) |
| Xác thực | Dùng **credentials của phiên Console hiện tại**, không cần access keys |
| Region mặc định | Region đang chọn trên Console |
| Lưu trữ | Thư mục home được **giữ lại** giữa các phiên (≈1 GB / Region) |
| Tiện ích | Upload/Download file, nhiều tab, split, đổi theme/font |
| Giới hạn | Không có ở mọi Region |

### Vì sao nên dùng CloudShell?
- **An toàn hơn**: không cần tạo và lưu access keys dài hạn trên máy cá nhân → đây cũng là phương án AWS khuyến nghị ở bài 022.
- Nhanh gọn cho thao tác CLI thử nghiệm, có sẵn công cụ (aws cli, git, python, node…).

### Thi SAA
- Ít khi xuất hiện; nếu có, nhớ: CloudShell = **terminal trên trình duyệt, miễn phí, dùng quyền của user đang đăng nhập**.
