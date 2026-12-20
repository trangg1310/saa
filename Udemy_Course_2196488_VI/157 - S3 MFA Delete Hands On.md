# Bài 157 – Thực hành S3 MFA Delete

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo bucket
Tạo bucket `demo-stephane-mfa-delete-2020` ở **eu-west-1**, **bật versioning** → Create.

**Properties → Bucket Versioning → Edit**: **MFA delete: Disabled**, và **không đổi được qua console** → phải bật bằng **AWS CLI**.

### Điều kiện tiên quyết
- Đã thiết lập **MFA device cho root account** trong IAM. Đăng nhập **root** → bấm tên → **Security credentials** → mục **Multi-factor authentication (MFA)** có **virtual device** và **ARN** của nó.
- Cấu hình **AWS CLI dùng root account** – **không khuyến nghị**, chỉ làm để bật MFA Delete:
  - Tạo **access key cho root** (tải file key). **Không bao giờ chia sẻ** access key/secret của root.
  ```bash
  aws configure --profile root-mfa-delete-demo
  # nhập Access Key ID, Secret Access Key, region eu-west-1
  aws s3 ls --profile root-mfa-delete-demo   # kiểm tra
  ```
  (Lệnh lấy từ file `s3-advanced/mfa-delete.sh` của khóa học.)

### Bật MFA Delete
```bash
aws s3api put-bucket-versioning \
  --bucket demo-stephane-mfa-delete-2020 \
  --versioning-configuration Status=Enabled,MFADelete=Enabled \
  --mfa "arn-of-mfa-device mfa-code" \
  --profile root-mfa-delete-demo
```
- Thay tên bucket, **ARN MFA device**, **mã MFA** từ ứng dụng (lần đầu mã sai/hết hạn → đợi mã mới) → thành công.
- Refresh **Bucket Versioning**: **Versioning Enabled** và **MFA delete Enabled**.

### Kiểm tra
- **Upload** `coffee.jpg` → được.
- **Xóa object** (thêm delete marker) → được (không phải xóa vĩnh viễn).
- **Show versions** → xóa **một version ID cụ thể** (permanent delete) → lỗi: **"cannot delete object because MFA Delete is enabled for this bucket"** → phải dùng CLI kèm MFA, hoặc tắt MFA Delete.

### Tắt MFA Delete
Cùng lệnh nhưng `MFADelete=Disabled` với mã MFA mới → thành công. Thử xóa **delete marker** → giờ **được**. **Properties → Bucket Versioning**: MFA delete **Disabled**.

### Dọn dẹp – rất quan trọng
**Xóa/vô hiệu hóa access key của root** – giữ chúng là rất nguy hiểm.

---

## 2. Tóm tắt

| Bước | Lệnh / Thao tác |
|---|---|
| 1 | Root có **MFA device** (lấy ARN) |
| 2 | Tạo **root access key** tạm thời, `aws configure --profile ...` |
| 3 | `put-bucket-versioning ... MFADelete=Enabled --mfa "ARN CODE"` |
| 4 | Thử permanent delete → **bị chặn** |
| 5 | `MFADelete=Disabled` để tắt |
| 6 | **Xóa root access key** |

⚠️ MFA Delete **chỉ bật được bằng CLI/API với root account**.
