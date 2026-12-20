# Bài 022 – Thực hành AWS CLI

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo access key
Bấm vào username `Stephane` → **Security credentials** → kéo xuống → **Create access key**.

Bạn phải chọn mục đích sử dụng, và tùy lựa chọn, AWS sẽ đưa ra **phương án thay thế được khuyến nghị**. Ví dụ với **CLI**, AWS khuyên:
- Dùng **CloudShell** (bài sau sẽ giới thiệu), hoặc
- Dùng **CLI v2 với xác thực qua IAM Identity Center** (phức tạp hơn, không trình bày ở đây).

Tùy trường hợp (code chạy local, ứng dụng chạy ngoài hay trong AWS…) sẽ có khuyến nghị khác nhau. Hiện tại ta vẫn dùng CLI với access keys, tick **"I understand the above recommendation"** và tạo access key – vì bạn cần hiểu chúng là gì và hoạt động ra sao.

👉 Đây là **lần duy nhất** bạn xem được **Access Key** và **Secret Access Key**.

(Phần sau giảng viên dùng lại video cũ với giao diện cũ, nhưng nội dung không đổi.)

### Cấu hình CLI
```
aws configure
```
- Nhập **AWS Access Key ID** → Enter.
- Nhập **AWS Secret Access Key** → Enter.
- **Default region name**: region gần bạn. Giảng viên chọn `eu-west-1` vì làm mọi bài thực hành ở đó; bạn chọn region của mình. Mã region lấy từ dropdown chọn region trên Console (hiển thị cả tên và mã).
- **Default output format**: để trống, Enter.

### Thử lệnh
```
aws iam list-users
```
Kết quả liệt kê mọi user trong tài khoản: user `Stephane` với **UserId**, **ARN**, thời điểm tạo, lần cuối dùng mật khẩu – tương tự thông tin trên Console. Console và CLI cho thông tin tương đương.

### Thử gỡ quyền
- Dùng root account: vào group **admins**, gỡ user Stephane. Giờ Stephane không có quyền nào.
- Trên Console (phiên Stephane), refresh → báo lỗi không có quyền.
- Trên CLI, chạy lại `aws iam list-users` → **không có kết quả** (bị từ chối).

→ **Quyền của CLI giống hệt quyền trên IAM console** (vì cùng là một IAM user).

**Bài học:** có thể truy cập AWS qua Management Console, hoặc qua access key + secret access key được cấu hình trong CLI.

Đừng quên **thêm lại user vào group admins**, nếu không sẽ rất phiền. Vào Groups → admins → add Stephane → lại là administrator.

---

## 2. Phân tích & tóm tắt kiến thức

### Lệnh quan trọng
| Lệnh | Tác dụng |
|---|---|
| `aws configure` | Nhập Access Key ID, Secret, region, output format |
| `aws iam list-users` | Liệt kê IAM users |
| `aws sts get-caller-identity` | (Bổ sung) xem mình đang gọi AWS với định danh nào |

Thông tin cấu hình được lưu tại `~/.aws/credentials` và `~/.aws/config` (Windows: `%USERPROFILE%\.aws\`).

### Điểm then chốt
- Access key **gắn với IAM user** → mọi quyền/giới hạn của user áp dụng y hệt cho CLI/SDK.
- AWS hiện **khuyến nghị tránh access keys dài hạn**: dùng **CloudShell**, **IAM Identity Center** (`aws configure sso`), hoặc **IAM Role** khi chạy trong AWS.
- Region trong `aws configure` là region **mặc định**; có thể ghi đè bằng `--region`.

### Bảo mật
- Không commit thư mục `.aws` hay key lên Git.
- Định kỳ **rotate** access keys; xóa key không dùng (xem Credentials Report ở bài 027–028).
