# Bài 179 – AWS Transfer Family

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Muốn đưa dữ liệu **vào/ra Amazon S3 hoặc EFS**, nhưng **không dùng S3 API** hay **EFS network file system**, mà chỉ muốn dùng **giao thức FTP** → dùng **AWS Transfer Family**.

### Giao thức hỗ trợ
- **FTP** (File Transfer Protocol) – **không mã hóa**.
- **FTPS** (FTP over SSL) – **mã hóa**.
- **SFTP** (Secure File Transfer Protocol) – **mã hóa**.
(Không cần thành chuyên gia, chỉ cần biết FTP không mã hóa, FTPS và SFTP mã hóa khi truyền.)

### Đặc điểm
- Upload vào **S3** hoặc **EFS** bằng giao thức FTP.
- **Hạ tầng được quản lý hoàn toàn**: **mở rộng, tin cậy, sẵn sàng cao**.
- **Giá**: trả theo **mỗi endpoint được cấp phát mỗi giờ** + **phí mỗi GB** dữ liệu truyền vào/ra.
- **Quản lý credentials** của user **ngay trong dịch vụ**, hoặc **tích hợp hệ thống xác thực sẵn có**: **Microsoft Active Directory, LDAP, Okta, Amazon Cognito**, hoặc nguồn tùy chỉnh.
- **Use cases**: giao diện FTP cho S3/EFS → **chia sẻ file**, **chia sẻ public dataset**, **CRM**, **ERP**…

### Sơ đồ
- User truy cập trực tiếp **endpoint FTP** của Transfer Family, hoặc dùng **Route 53** để có **hostname riêng**.
- Dịch vụ Transfer **assume một IAM role** để **đọc/ghi file** vào **S3 hoặc EFS** – trong suốt, không phải thiết lập nhiều.
- Bảo mật bằng cách **xác thực user** qua hệ thống bên ngoài (AD, LDAP…).

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Chi tiết |
|---|---|
| Giao thức | **FTP** (không mã hóa), **FTPS**, **SFTP** (mã hóa) |
| Đích | **Amazon S3**, **Amazon EFS** |
| Quản lý | Fully managed, scalable, HA |
| Giá | Theo **endpoint/giờ** + **GB truyền** |
| Xác thực | Tích hợp sẵn hoặc **AD, LDAP, Okta, Cognito, custom** |
| Truy cập | IAM role để đọc/ghi S3/EFS; Route 53 cho hostname riêng |

### Mẹo thi SAA
- "Đối tác chỉ dùng **SFTP/FTP** để gửi file vào S3" → **AWS Transfer Family**.
