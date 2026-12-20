# Bài 299 – Tổng quan SSM Parameter Store

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **SSM Parameter Store** – **kho lưu trữ an toàn** cho **cấu hình** và **secret**. Tùy chọn **mã hóa** cấu hình bằng **KMS** để biến chúng thành secret.

### Đặc điểm
- **Serverless**, **scalable**, **durable**, **SDK dễ dùng**.
- **Theo dõi phiên bản (version tracking)** khi cập nhật parameter.
- Bảo mật qua **IAM**; nhận **thông báo** qua **Amazon EventBridge** trong một số trường hợp.
- **Tích hợp CloudFormation**: CloudFormation dùng parameter từ Parameter Store làm **input parameter** cho stack.

### Ví dụ
Ứng dụng đọc từ Parameter Store:
- **Cấu hình plain text**: IAM permission của ứng dụng được kiểm tra (ví dụ **EC2 instance role**).
- **Cấu hình mã hóa**: Parameter Store mã hóa bằng **KMS**; ứng dụng phải có **quyền truy cập KMS key** để mã hóa/giải mã.

### Phân cấp (hierarchy)
Lưu parameter theo cấp bậc, ví dụ:
```
/my-department/
  my-app/
    dev/
      db-url
      db-password
    prod/
      db-url
      db-password
  other-app/
/other-department/
```
→ Tổ chức parameter có cấu trúc, **đơn giản hóa IAM policy**: cho ứng dụng truy cập cả department, cả app, hay chỉ một path app/môi trường cụ thể.

- **Truy cập secret của Secrets Manager qua Parameter Store** bằng tham chiếu `/aws/reference/secretsmanager/<tên-secret>` – mẹo ít người biết.
- **Public parameters** do AWS phát hành: ví dụ tìm **AMI mới nhất của Amazon Linux 2** ở region bằng một API call.

Ví dụ: **Lambda Dev** có IAM role cho phép đọc `db-url` và `db-password` trong `/my-app/dev`; **Lambda Prod** với IAM policy khác (và biến môi trường) đọc path `/my-app/prod`.

### Hai tier

| | **Standard** | **Advanced** |
|---|---|---|
| Kích thước tối đa | **4 KB** | **8 KB** |
| Parameter policies | ❌ | ✅ |
| Giá | **Miễn phí** | **$0.05/tháng/parameter** |

### Parameter Policies (chỉ Advanced)
- Gán **TTL (ngày hết hạn)** cho parameter để **buộc cập nhật hoặc xóa** dữ liệu nhạy cảm như mật khẩu. Gán được **nhiều policy** cùng lúc.
- **Expiration**: xóa parameter tại một timestamp.
- **ExpirationNotification**: qua EventBridge, ví dụ nhận thông báo **15 ngày trước** khi hết hạn → đủ thời gian cập nhật.
- **NoChangeNotification**: nếu parameter **không được cập nhật trong 20 ngày** → nhận thông báo EventBridge.

---

## 2. Phân tích & tóm tắt kiến thức

### Parameter Store trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Lưu | Cấu hình (String, StringList) + secret (**SecureString** với KMS) |
| Tính chất | Serverless, durable, **versioning** |
| Bảo mật | **IAM** (+ quyền KMS key cho SecureString) |
| Tích hợp | **CloudFormation**, EventBridge, Secrets Manager reference, **public parameters** (AMI ID) |
| Tổ chức | **Hierarchy** theo path → IAM theo path |

### Ví dụ parameter policies
```json
[
  { "Type": "Expiration", "Version": "1.0", "Attributes": { "Timestamp": "2026-12-31T00:00:00.000Z" } },
  { "Type": "ExpirationNotification", "Version": "1.0", "Attributes": { "Before": "15", "Unit": "Days" } },
  { "Type": "NoChangeNotification", "Version": "1.0", "Attributes": { "After": "20", "Unit": "Days" } }
]
```

### 💡 Mẹo thi SAA
- **"Lưu cấu hình và secret đơn giản, rẻ, có version, phân cấp"** → **Parameter Store**.
- **"Tự động rotation secret DB"** → **Secrets Manager** (bài 301), không phải Parameter Store.
- **TTL / nhắc nhở cập nhật** parameter → **Advanced tier + parameter policies**.
- **"Lấy AMI ID mới nhất trong CloudFormation"** → **public parameter** của SSM.
