# Bài 301 – Tổng quan AWS Secrets Manager

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về dịch vụ rất đơn giản: **AWS Secrets Manager**. Dịch vụ mới hơn, dùng để **lưu secret**, và khác **SSM Parameter Store** ở chỗ:

- **Buộc xoay vòng (rotation) secret mỗi X ngày** → lịch quản lý secret tốt hơn.
- **Tự động sinh secret mới khi rotation** – phải định nghĩa **Lambda function** để tạo secret mới.
- **Tích hợp rất tốt** với dịch vụ AWS: **Amazon RDS** (MySQL, PostgreSQL, SQL Server), **Aurora**, và các database khác – có sẵn. Nghĩa là **username/password** vào database **lưu trực tiếp trong Secrets Manager** và **có thể rotation**…
- Secret được **mã hóa bằng KMS**.

Trong đề, hễ thấy **secrets**, hay **tích hợp RDS/Aurora với secrets** → nghĩ **Secrets Manager**.

### Multi-Region Secrets
**Nhân bản secret** sang nhiều region; Secrets Manager giữ **replica đồng bộ** với primary secret. Ví dụ: tạo secret ở region chính → nhân bản thành cùng secret ở region phụ.

Vì sao?
- Nếu **us-east-1** gặp sự cố, có thể **promote replica secret** thành secret độc lập.
- Xây **ứng dụng đa region**.
- **Chiến lược disaster recovery**.
- Nếu có **RDS database nhân bản** giữa các region, dùng **cùng secret** để truy cập database tương ứng ở region tương ứng.

---

## 2. Phân tích & tóm tắt kiến thức

### Secrets Manager vs Parameter Store

| | **Secrets Manager** | **SSM Parameter Store** |
|---|---|---|
| Mục đích chính | **Secret** (credential DB, API key) | **Cấu hình** + secret đơn giản |
| **Rotation tự động** | ✅ (**Lambda**; sẵn có cho RDS/Aurora/Redshift/DocumentDB) | ❌ |
| Tích hợp DB | **RDS, Aurora, Redshift, DocumentDB** sẵn | – |
| Mã hóa | **KMS bắt buộc** | KMS tùy chọn (SecureString) |
| **Multi-region replication** | ✅ | ❌ |
| Giá | **$0.40/secret/tháng** + API | Standard miễn phí |
| Liên kết | – | Tham chiếu được secret của Secrets Manager |

### Multi-Region Secrets
```text
us-east-1: Primary secret ══ replicate ══► us-west-2: Replica secret
          (có thể promote replica thành standalone khi DR)
```

### 💡 Mẹo thi SAA
- **"Tự động rotation mật khẩu database mỗi 30 ngày"** → **Secrets Manager**.
- **"Secret dùng cho RDS ở nhiều region / DR"** → **Multi-Region Secrets**.
- Rẻ, không cần rotation → **Parameter Store**.
