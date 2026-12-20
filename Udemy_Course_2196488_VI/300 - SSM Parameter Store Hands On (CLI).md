# Bài 300 – SSM Parameter Store: Thực hành (CLI)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Gõ **Parameter Store** trong thanh tìm kiếm – là tính năng của **Systems Manager** (mục **Application Tools**). Tạo parameter, chỉ định type và value, rồi tham chiếu trong lệnh hay code.

### Tạo parameter
**1. `/my-app/dev/db-url`** – dùng dấu `/` để tổ chức phân cấp: app → môi trường Dev → tên parameter.
- **Tier**: **Standard** hoặc **Advanced**:
  - Standard: tới **10.000** parameter, giá trị tối đa **4 KB**, **không chia sẻ** được với account khác;
  - Advanced: tới **100.000** parameter, **8 KB**, **chia sẻ** được với account khác.
- **Type**: **String**, **StringList**, hoặc **SecureString**. Chọn String, data type **text** (hoặc `aws:ec2:image` để tham chiếu AMI).
- Value: `dev.database.stephanetheteacher.com` → Create. Có **Version 1**, xem **version history**.

**2. `/my-app/dev/db-password`** – type **SecureString** → mã hóa bằng **KMS key**: key mặc định do AWS quản lý cho SSM **`alias/aws/ssm`**, hoặc key tự tạo (ví dụ `tutorial`). Value `devpassword` → **tự động mã hóa**. Xem parameter: **giá trị bị ẩn**; bấm **Show decrypted value** → kiểm tra quyền KMS rồi giải mã.

**3–4.** Tương tự cho **prod**: `/my-app/prod/db-url`, `/my-app/prod/db-password` (SecureString). Giờ có **4 parameter** theo phân cấp.

### Truy cập bằng CLI (CloudShell)
- **`aws ssm get-parameters --names /my-app/dev/db-url /my-app/dev/db-password`** → db-url (String) trả về nguyên giá trị; db-password (SecureString) trả về **giá trị mã hóa**.
- Thêm **`--with-decryption`** → kiểm tra quyền KMS và trả về `devpassword` đã giải mã.
- **`aws ssm get-parameters-by-path --path /my-app/dev`** → mọi parameter trong namespace dev.
- **`--path /my-app`** → không ra gì; thêm **`--recursive`** → lấy **đệ quy** mọi parameter (dev và prod). Có thể kèm `--with-decryption`.

CLI rất mạnh, dùng được trong script.

---

## 2. Phân tích & tóm tắt kiến thức

### Standard vs Advanced (chi tiết)

| | **Standard** | **Advanced** |
|---|---|---|
| Số parameter | **10.000** | **100.000** |
| Kích thước | **4 KB** | **8 KB** |
| Policies | ❌ | ✅ |
| Chia sẻ cross-account | ❌ | ✅ |
| Giá | Miễn phí | $0.05/tháng |

### Các type

| Type | Dùng cho |
|---|---|
| **String** | Cấu hình thường (text, AMI ID) |
| **StringList** | Danh sách, phân cách bằng dấu phẩy |
| **SecureString** | Secret, mã hóa **KMS** (`alias/aws/ssm` hoặc CMK) |

### Lệnh CLI
```bash
aws ssm get-parameters --names /my-app/dev/db-url /my-app/dev/db-password
aws ssm get-parameters --names /my-app/dev/db-password --with-decryption
aws ssm get-parameters-by-path --path /my-app/dev
aws ssm get-parameters-by-path --path /my-app --recursive --with-decryption
```

### 💡 Mẹo thi SAA
- Đọc SecureString cần **quyền SSM + quyền `kms:Decrypt`** trên key.
- **`get-parameters-by-path --recursive`** lấy cả cây cấu hình.
