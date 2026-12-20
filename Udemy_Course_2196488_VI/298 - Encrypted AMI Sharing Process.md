# Bài 298 – Quy trình chia sẻ AMI đã mã hóa

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một câu hỏi có thể ra trong đề: **quy trình chia sẻ AMI với account khác**, khi AMI **được mã hóa bằng KMS key**.

AMI nằm ở **account nguồn (A)**, mã hóa bằng KMS key của bạn. Làm sao **launch EC2 ở account B** từ AMI ở account A?

1. **Sửa thuộc tính AMI** thêm **launch permission**: danh sách launch permission cho phép **account B** launch AMI này. Đây là cách chia sẻ AMI – thêm **account ID** đích vào launch permission.
2. **Chia sẻ KMS key** để account B dùng được – thường làm qua **key policy**.
3. Ở account B, tạo **IAM role hoặc IAM user** có đủ quyền dùng **cả KMS key và AMI**. Về phía KMS cần các API: **`DescribeKey`**, **`ReEncrypt`**, **`CreateGrant`**, **`Decrypt`**.
4. Xong là **launch EC2** từ AMI đó. **Tùy chọn**, account đích có thể **mã hóa lại** volume bằng **KMS key của chính mình**.

Hiểu quy trình này là có thể trả lời một câu trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước
```text
Account A (nguồn)                                 Account B (đích)
1. AMI: Modify launch permission → thêm Account B ID
2. KMS key policy: cho phép Account B dùng key
                                                   3. IAM role/user: quyền AMI + KMS
                                                      (kms:DescribeKey, kms:ReEncrypt*,
                                                       kms:CreateGrant, kms:Decrypt)
                                                   4. Launch EC2 từ AMI
                                                      (tùy chọn re-encrypt bằng CMK của B)
```

### Điều kiện
- AMI phải mã hóa bằng **customer managed key** (không chia sẻ được AWS managed key `aws/ebs`).

### 💡 Mẹo thi SAA
- Chia sẻ AMI mã hóa = **launch permission** + **chia sẻ KMS key (key policy)** + **quyền IAM ở account đích**.
