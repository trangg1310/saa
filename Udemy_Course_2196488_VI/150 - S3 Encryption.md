# Bài 150 – Mã hóa S3 (S3 Encryption)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Có **4 phương pháp** mã hóa object trong S3:
- **Server-Side Encryption (SSE)**:
  - **SSE-S3**: key do **Amazon S3 quản lý** – **bật mặc định** cho bucket và object mới.
  - **SSE-KMS**: key do **KMS** quản lý.
  - **SSE-C**: **khách hàng cung cấp key**.
- **Client-Side Encryption**: mã hóa mọi thứ phía client rồi mới upload lên S3.

Đi thi cần hiểu **phương pháp nào cho tình huống nào**.

### SSE-S3
- Mã hóa bằng key **do AWS xử lý, quản lý và sở hữu** – bạn **không bao giờ** truy cập được key này.
- Object được mã hóa **phía server** bởi AWS, chuẩn **AES-256**.
- Header: **`"x-amz-server-side-encryption": "AES256"`**.
- **Bật mặc định** cho bucket và object mới.
- Cơ chế: user upload file kèm header → S3 ghép object với **S3-owned key** → mã hóa → lưu vào bucket.

### SSE-KMS
- Thay vì dùng key của AWS/S3, bạn **tự quản lý key** bằng **KMS (Key Management Service)**.
- **Ưu điểm**:
  - **User kiểm soát** key – tự tạo key trong KMS.
  - **Audit việc dùng key** bằng **CloudTrail** – mỗi lần ai đó dùng key KMS đều được ghi log.
- Header: **`"x-amz-server-side-encryption": "aws:kms"`**; mã hóa phía server.
- Cơ chế: upload object kèm header **chỉ định KMS key** → S3 dùng key từ **AWS KMS** → mã hóa → lưu vào bucket.
- **Đọc file**: cần quyền truy cập **object** VÀ **KMS key** đã dùng để mã hóa → **thêm một lớp bảo mật**.

**Giới hạn của SSE-KMS:**
- Upload/download phải dùng KMS key → gọi **API KMS**: **GenerateDataKey** khi upload, **Decrypt** khi download.
- Mỗi lời gọi **tính vào KMS quota** (request/giây): **5.500, 10.000 hoặc 30.000 req/s tùy Region**; có thể xin tăng qua **Service Quotas Console**.
- Bucket **throughput rất cao** mà mọi thứ mã hóa bằng KMS → có thể bị **throttling**. → **Đề thi có thể hỏi**.

### SSE-C
- Key **quản lý bên ngoài AWS**, nhưng vẫn là mã hóa **phía server** vì ta **gửi key** cho AWS.
- S3 **không bao giờ lưu** key bạn cung cấp – dùng xong là **bỏ**.
- Vì truyền key tới S3 → **bắt buộc dùng HTTPS**, và key phải gửi trong **HTTP headers** của **mọi request**.
- Cơ chế: upload file + key (quản lý ngoài AWS) → S3 dùng key để mã hóa → lưu. Đọc file → phải **cung cấp lại đúng key** đó.

### Client-Side Encryption
- Dễ triển khai hơn nếu dùng thư viện như **Amazon S3 Client-Side Encryption Library**.
- **Client tự mã hóa** dữ liệu **trước khi** gửi lên S3; khi lấy về, **client tự giải mã** bên ngoài S3.
- Client **quản lý hoàn toàn** key và chu trình mã hóa.

### Encryption in transit (SSL/TLS)
- S3 có hai endpoint: **HTTP** (không mã hóa) và **HTTPS** (mã hóa khi truyền).
- Thấy ổ khóa trên trình duyệt → kết nối được mã hóa.
- **Khuyến nghị dùng HTTPS**; với **SSE-C thì bắt buộc HTTPS**.
- Thực tế hầu hết client mặc định dùng HTTPS.

**Bắt buộc mã hóa khi truyền** bằng **bucket policy**:
```json
{
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::my-bucket/*",
  "Condition": { "Bool": { "aws:SecureTransport": "false" } }
}
```
`aws:SecureTransport` = **true** khi dùng HTTPS, **false** khi không mã hóa → user dùng **HTTP bị chặn**, HTTPS được phép.

---

## 2. Bảng so sánh (rất quan trọng)

| | **SSE-S3** | **SSE-KMS** | **SSE-C** | **Client-Side** |
|---|---|---|---|---|
| Ai quản lý key | **AWS (S3)** | **Bạn qua KMS** | **Bạn (ngoài AWS)** | **Bạn (ngoài AWS)** |
| Mã hóa ở đâu | Server | Server | Server | **Client** |
| Header | `AES256` | `aws:kms` | Key trong header mỗi request | — |
| Audit | — | **CloudTrail** | — | — |
| HTTPS bắt buộc | Không | Không | **Có** | Không |
| Mặc định | **✅** | | | |
| Lưu ý | Đơn giản nhất | **KMS quota → throttling** | S3 **không lưu key** | Client tự mã hóa/giải mã |

### Mẹo thi SAA
- "Cần **audit** việc dùng key / tự kiểm soát key" → **SSE-KMS**.
- "Tải S3 rất cao bị throttling khi dùng KMS" → **KMS request quota** (tăng quota / dùng **S3 Bucket Key**).
- "Key phải nằm ngoài AWS, S3 mã hóa giúp" → **SSE-C** (bắt buộc HTTPS).
- "Dữ liệu phải được mã hóa trước khi rời client" → **Client-side encryption**.
- "Bắt buộc HTTPS" → bucket policy **Deny khi `aws:SecureTransport` = false**.
