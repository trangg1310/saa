# Bài 130 – Bảo mật S3: Bucket Policy

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Các lớp bảo mật S3
- **User-Based**: **IAM policies** – cho phép API call nào với IAM user cụ thể.
- **Resource-Based**:
  - **S3 Bucket Policies** – quy tắc toàn bucket, gán trực tiếp từ console S3. Cho phép một user cụ thể, hoặc user **từ tài khoản khác** (**cross-account**) truy cập bucket. Cũng là cách để **làm bucket public**.
  - **Object ACL (Access Control List)** – bảo mật **chi tiết hơn**, **có thể tắt**.
  - **Bucket ACL** – ít phổ biến hơn nhiều, **có thể tắt**.
- Cách phổ biến nhất hiện nay: **Bucket Policies**.

**Khi nào IAM principal truy cập được S3 object?** Nếu **IAM permissions cho phép** **HOẶC** **resource policy cho phép**, **VÀ không có explicit deny**.

- **Mã hóa**: mã hóa object bằng encryption keys – cũng là một cách bảo mật.

### S3 Bucket Policy trông thế nào?
Chính sách dạng **JSON**, dễ đọc:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "PublicRead",
    "Effect": "Allow",
    "Principal": "*",
    "Action": ["s3:GetObject"],
    "Resource": ["arn:aws:s3:::examplebucket/*"]
  }]
}
```
- **Resource**: bucket và object mà policy áp dụng – ở đây **mọi object** trong `examplebucket` (dấu `*`).
- **Effect**: **Allow** hoặc **Deny**.
- **Action**: tập API được cho phép/từ chối – ở đây **GetObject** (lấy object).
- **Principal**: tài khoản/user mà policy áp dụng – `*` là **bất kỳ ai**.
→ Policy này cho phép **đọc public** mọi object trong bucket.

**Dùng bucket policy để:**
- **Cấp quyền public** cho bucket.
- **Bắt buộc object được mã hóa** khi upload.
- **Cấp quyền cho tài khoản khác (cross-account)**.

### Các tình huống
- **Public access**: khách truy cập website trên internet muốn đọc file → gắn **bucket policy cho phép public** → truy cập được mọi object.
- **IAM user trong tài khoản**: gán **IAM permissions (policy)** cho user → truy cập bucket.
- **EC2 instance**: **không dùng IAM user** – dùng **IAM Role** (EC2 instance role) có quyền phù hợp.
- **Cross-account**: IAM user ở **tài khoản AWS khác** → phải dùng **Bucket Policy** cho phép cross-account cho user đó.

### Block Public Access
- Thiết lập ở bucket (bật khi tạo bucket) – lớp bảo mật bổ sung AWS tạo ra để **ngăn rò rỉ dữ liệu** công ty.
- Dù đặt bucket policy làm public, nếu các thiết lập này **bật** thì bucket **không bao giờ public**.
- Nếu biết bucket **không bao giờ nên public** → để bật, bảo vệ trước người đặt nhầm policy.
- Nếu **mọi bucket** đều không bao giờ public → đặt ở **cấp tài khoản (account level)**.

---

## 2. Tóm tắt kiến thức

| Cơ chế | Loại | Dùng khi |
|---|---|---|
| **IAM policy** | User-based | User/role **cùng tài khoản** |
| **Bucket policy** | Resource-based | **Public**, **cross-account**, bắt buộc encryption |
| Object/Bucket **ACL** | Resource-based | Chi tiết – **có thể tắt** (khuyến nghị tắt) |
| **IAM Role** | — | **EC2/Lambda** truy cập S3 |
| **Block Public Access** | Bucket/Account | Ngăn rò rỉ dữ liệu (ghi đè policy public) |

**Quy tắc truy cập:** `(IAM allow OR Resource policy allow) AND không có explicit Deny`

### Mẹo thi SAA
- "Cho tài khoản AWS khác truy cập bucket" → **Bucket Policy**.
- "EC2 truy cập S3" → **IAM Role**, không phải IAM user/access key.
- "Đặt policy public mà vẫn AccessDenied" → kiểm tra **Block Public Access**.
- "Đảm bảo không bucket nào public" → **Block Public Access ở cấp account**.
