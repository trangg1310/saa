# Bài 302 – AWS Secrets Manager: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Secrets Manager giúp **dễ dàng rotation, quản lý và lấy secret** trong suốt vòng đời. Giống Parameter Store ở chỗ lưu được thứ bí mật, nhưng khác vì có **rotation**, **quản lý**, và **tích hợp chặt với database** như MySQL, PostgreSQL, Aurora, RDS…

**Giá:** **dùng thử 30 ngày**, sau đó **$0.40/secret/tháng** và **$0.05/10.000 API call**. Muốn nằm trong free tier: tạo rồi xóa secret.

### Lưu secret mới
**Secret type** (theo thời gian có thể thêm tích hợp): **Amazon RDS**, **Amazon DocumentDB**, **Amazon Redshift**, **other databases**, hoặc **other type of secret**.
- Với RDS: hỏi **username và password**…
- Với **other type of secret**: lưu gì cũng được, ví dụ `MySecretKey = MyVerySecretValue`, `API_KEY = ...`. Nhập qua giao diện key/value hoặc **plaintext (JSON)**. Chỉ người có **IAM permission** đúng mới truy cập được.
- **Encryption key**: mặc định, hoặc **KMS key của bạn**.
- **Tên**: `prod/my-secret`; mô tả tùy chọn.
- **Resource permissions**: **policy giới hạn ai truy cập secret** – kể cả **cross-account** nhờ resource policy (JSON, giống S3 bucket policy).
- **Replicate secret**: nhân bản sang region khác cho **ứng dụng/database đa region** – ví dụ sang **us-west-2** với key mã hóa X, sang **ap-southeast-1**…
- **Automatic rotation**: có/không, **khi nào** rotation; bật thì phải chỉ định **rotation function** – **Lambda function** thực hiện rotation. Giờ tắt.
- Review: có **code mẫu** để lấy secret từ client.

### Secret cho RDS
Tạo **credential cho Amazon RDS database**: nhập username/password và **chọn database**. Nhờ tích hợp RDS ↔ Secrets Manager, username/password dùng để **đăng nhập database**; khi **rotation**, **database cũng tự cập nhật**. Có thể cấu hình multi-region replication, rotation…

---

## 2. Phân tích & tóm tắt kiến thức

### Các tùy chọn khi tạo secret

| Mục | Lựa chọn |
|---|---|
| Secret type | **RDS**, **DocumentDB**, **Redshift**, other DB, **other (key/value, JSON)** |
| Encryption | KMS mặc định (`aws/secretsmanager`) / CMK |
| Resource policy | Giới hạn truy cập, **cross-account** |
| Replication | Sang region khác (mỗi region một KMS key) |
| Rotation | Bật/tắt, chu kỳ, **Lambda rotation function** |

### Giá
- **$0.40 / secret / tháng** + **$0.05 / 10.000 API call** (dùng thử 30 ngày).

### Lấy secret trong code (Python)
```python
import boto3, json
client = boto3.client("secretsmanager")
secret = json.loads(client.get_secret_value(SecretId="prod/my-secret")["SecretString"])
```

### 💡 Mẹo thi SAA
- Rotation credential RDS → Secrets Manager **cập nhật cả mật khẩu trong DB**.
- Secret dùng **cross-account** → **resource-based policy** trên secret + quyền KMS key.
