# Bài 294 – Tổng quan AWS KMS (Key Management Service)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS KMS** – **dịch vụ quản lý key** của AWS. Ta đã dùng nhiều mà không biết: hễ nghe **mã hóa** trong một dịch vụ AWS, rất có thể đó là **mã hóa KMS**.

### Đặc điểm
- AWS **quản lý key mã hóa** thay ta → bớt việc.
- **Tích hợp hoàn toàn với IAM** để phân quyền → kiểm soát truy cập dữ liệu mã hóa bằng KMS rất dễ.
- **Audit mọi API call** dùng key qua **CloudTrail** – đề thi có thể hỏi.
- Dùng **liền mạch** với hầu hết dịch vụ AWS: mã hóa at-rest cho **EBS** – chỉ cần bật tích hợp KMS; tương tự **S3, RDS, SSM**…
- Tự dùng KMS: nếu có **secret**, **không bao giờ lưu dạng plain text**, đặc biệt trong code. Dùng KMS qua **API** (CLI, SDK) để **mã hóa secret** bằng KMS key, rồi lưu secret đã mã hóa trong code hoặc **biến môi trường** – pattern tốt hơn nhiều.

### Loại KMS key
(Trước đây gọi là **Customer Master Key – CMK**, gây nhầm với customer managed key; giờ chỉ gọi là **KMS key**.)

**1. Symmetric (AES-256):**
- **Một key duy nhất** dùng cho cả **mã hóa và giải mã**.
- **Mọi dịch vụ AWS** tích hợp KMS dùng symmetric key.
- **Không bao giờ truy cập được key** – chỉ dùng qua **API KMS**.

**2. Asymmetric (RSA & ECC):**
- **Hai key**: **public key** để **mã hóa**, **private key** để **giải mã**.
- Dùng cho thao tác **encrypt/decrypt** hoặc **sign/verify**.
- **Tải được public key** ra khỏi KMS, nhưng **không truy cập được private key** – chỉ dùng qua API.
- Use case: **mã hóa bên ngoài AWS** bởi người dùng **không có quyền gọi API KMS** → họ dùng public key mã hóa, gửi cho bạn, bạn dùng private key trong KMS để giải mã.

### Các kiểu KMS key theo quyền sở hữu
- **AWS owned keys**: **miễn phí**, dùng cho **SSE-S3** hay tùy chọn key do DynamoDB sở hữu. Không thực sự thấy chúng.
- **AWS managed keys**: **miễn phí**, nhận biết bằng tên **`aws/<tên-dịch-vụ>`** – ví dụ `aws/rds`, `aws/ebs`, `aws/dynamodb`. Chỉ dùng **trong dịch vụ được gán**.
- **Customer managed keys**: key **tự tạo**, **$1/tháng**. **Import** key cũng **$1/tháng**.
- Ngoài ra trả theo **API call**: khoảng **$0.03 / 10.000 call**.

### Xoay vòng key (rotation)
- **AWS managed key**: **tự động mỗi 1 năm**.
- **Customer managed key**: **bật** auto rotation và **đặt chu kỳ**; cũng có **rotation theo yêu cầu (on-demand)**.
- **Imported key**: chỉ **xoay thủ công**, phải dùng **alias**.

### KMS key theo region
KMS key **gắn với region**. Ví dụ EBS volume mã hóa bằng KMS key ở **eu-west-2**, muốn copy sang region khác:
1. Tạo **snapshot** – snapshot từ volume mã hóa cũng **mã hóa bằng cùng KMS key**.
2. **Copy snapshot** sang region khác → phải **mã hóa lại bằng KMS key khác** (AWS làm giúp). **Cùng một KMS key không sống ở hai region**.
3. Restore snapshot thành EBS volume ở **ap-southeast-2** với **KMS key B**.

### KMS Key Policy
Kiểm soát truy cập KMS key, **giống S3 bucket policy**, nhưng khác ở chỗ: **không có key policy thì không ai truy cập được key**.

- **Default key policy**: tạo khi không cung cấp policy tùy biến; cho phép **mọi người trong account** truy cập – tức chỉ cần **IAM policy** cho phép user/role dùng key là được.
- **Custom key policy**: định nghĩa **user, role được dùng key** và **ai quản trị key**. Đặc biệt hữu ích cho **truy cập cross-account** – cho phép account khác dùng key.

### Copy snapshot mã hóa cross-account
1. Tạo snapshot mã hóa bằng **customer managed key** (phải là loại này để gắn custom key policy).
2. Gắn **KMS key policy** cho phép **cross-account**.
3. **Chia sẻ snapshot** đã mã hóa với account đích.
4. Ở account đích, **copy snapshot** và **mã hóa bằng customer managed key khác** của account đích.
5. Tạo volume từ snapshot ở account đích.

---

## 2. Phân tích & tóm tắt kiến thức

### Symmetric vs Asymmetric

| | **Symmetric** | **Asymmetric** |
|---|---|---|
| Key | 1 key (AES-256) | **Public + Private** (RSA, ECC) |
| Thao tác | Encrypt / Decrypt | Encrypt/Decrypt, **Sign/Verify** |
| Truy cập key | ❌ Chỉ qua API | **Tải được public key**; private chỉ qua API |
| Dùng bởi dịch vụ AWS | ✅ | – |
| Use case | Mã hóa trong AWS | Mã hóa **bên ngoài AWS** bởi người không gọi được KMS API |

### Kiểu key & giá

| Kiểu | Ví dụ | Giá | Rotation |
|---|---|---|---|
| **AWS owned** | SSE-S3, DynamoDB owned | Miễn phí | AWS lo |
| **AWS managed** | `aws/rds`, `aws/ebs` | Miễn phí | **Tự động mỗi 1 năm** |
| **Customer managed** (tạo trong KMS) | `alias/tutorial` | **$1/tháng** | Bật auto (90 → 2.560 ngày) + **on-demand** |
| **Customer managed (imported)** | Key nhập từ ngoài | **$1/tháng** | **Chỉ thủ công** (qua alias) |
| API call | – | ~**$0.03 / 10.000** | – |

### Copy EBS mã hóa sang region khác
```text
EBS (KMS key A, eu-west-2) ─► Snapshot (key A) ─► Copy sang ap-southeast-2 (re-encrypt key B) ─► EBS (key B)
```

### Copy snapshot cross-account
```text
Account A: Snapshot (customer managed key) + Key policy cho phép Account B ─► Share snapshot
Account B: Copy snapshot (re-encrypt bằng CMK của B) ─► Create volume
```

### 💡 Mẹo thi SAA
- **"Ai đã dùng key / audit giải mã"** → **CloudTrail**.
- **Không có key policy = không ai dùng được key** (khác S3).
- **Cross-account** cần **customer managed key** + **custom key policy** (không dùng được AWS managed key).
- Copy dữ liệu mã hóa sang region khác → **re-encrypt bằng key ở region đích** (hoặc dùng **multi-region key**, bài 296).
