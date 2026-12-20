# Bài 152 – Thực hành mã hóa S3

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo bucket với default encryption
Tạo bucket `demo-encryption-stephane-v2`, giữ các thiết lập mặc định, **bật versioning**. Ở **Default encryption** có 3 lựa chọn, **bắt buộc** phải chọn một mã hóa mặc định → chọn **SSE-S3** (SSE-KMS và DSSE-KMS xem sau) → Create.

Upload `coffee.jpg` → mở object → **Server-side encryption settings**: **SSE-S3 (Amazon S3 managed keys)** → đúng như mặc định.

### Đổi mã hóa của một object
Object → Server-side encryption → **Edit**. Sửa mã hóa sẽ **tạo version mới** của object với thiết lập mới (lý do bật versioning để thấy điều này).
- Chọn **Override bucket settings for default encryption**.
- Lựa chọn **SSE-KMS** hoặc **DSSE-KMS**:
  - **DSSE-KMS** (Dual-layer SSE-KMS): **mã hóa hai lớp** với KMS – mạnh hơn. Không đi sâu.
  - Dùng **SSE-KMS** – đơn giản và **không tốn tiền**.
- **KMS key**: nhập **KMS key ARN** hoặc **chọn từ key của bạn**. Mặc định chỉ có **`aws/s3`** – **KMS key mặc định của dịch vụ S3** → **miễn phí**. Nếu tự tạo KMS key (customer managed) thì **tốn phí hằng tháng**.
- Save.

Tab **Versions**: object có **2 version**. Version hiện tại → **SSE-KMS** với key **aws/s3**.

### Chọn mã hóa khi upload
Upload `beach.jpg` → **Properties** → **Server-side encryption**: dùng **mặc định của bucket**, hoặc **ghi đè** bằng **SSE-S3, SSE-KMS, DSSE-KMS**.

### Sửa default encryption của bucket
**Properties** → **Default encryption** → **Edit**: chọn **SSE-S3**, **SSE-KMS**, hoặc **DSSE-KMS**.
- Với **SSE-KMS** có tùy chọn **Bucket Key** – **giảm chi phí** bằng cách **giảm số lời gọi API tới KMS**; **bật mặc định**.
- Với SSE-S3 thì Bucket Key không có ý nghĩa.

### Vì sao không thấy SSE-C và Client-side?
- **SSE-C**: **chỉ dùng được từ CLI**, **không** từ console.
- **Client-side encryption**: tự mã hóa phía client rồi upload, giải mã phía client → **không cần báo AWS** dữ liệu đã được mã hóa.
- → Console chỉ có **SSE-S3, SSE-KMS, DSSE-KMS**.

---

## 2. Tóm tắt

| Tùy chọn trong console | Ghi chú |
|---|---|
| **SSE-S3** | Mặc định, key do S3 quản lý |
| **SSE-KMS** | Key `aws/s3` (miễn phí) hoặc customer managed key (có phí); **Bucket Key** giảm số call KMS |
| **DSSE-KMS** | Mã hóa **2 lớp** bằng KMS |
| SSE-C | **Chỉ qua CLI/API** |
| Client-side | Tự làm ở client, AWS không biết |

### Ghi nhớ
- Đổi mã hóa của object có sẵn → tạo **version mới**.
- **S3 Bucket Key** giúp tránh **KMS throttling** và giảm chi phí.
