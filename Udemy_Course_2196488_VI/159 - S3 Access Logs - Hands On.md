# Bài 159 – Thực hành S3 Access Logs

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo logging bucket
Tạo bucket `stephane-access-logs-v3` → Create. Đây là **logging bucket**.

### Bật server access logging cho bucket cần giám sát
Mở một bucket bất kỳ đã có → **Properties** → kéo xuống **Server access logging** → **Edit** → **Enable**. Lưu ý: **bucket policy** của bucket đích sẽ **được cập nhật** để cho phép ghi dữ liệu.
- **Destination**: chọn bucket `stephane-access-logs-v3`.
- **Destination Region**: eu-west-1.
- **Destination bucket name prefix** (tùy chọn): vd. `logs/` – không dùng.
- **Log object key format**: có định dạng mặc định (kèm ví dụ), hoặc định dạng thứ hai cho phép chọn **S3 event time** hoặc **log file delivery time** (thay đổi key cuối cùng). Giữ **mặc định**.
- **Save changes** → server access logging được bật.

### Tạo hoạt động
Mở object, upload file (vd. `.jpg`)… mọi hoạt động sẽ được ghi vào logging bucket. Refresh logging bucket → **chưa có gì** – log cần **một thời gian** để tới.

### Kiểm tra bucket policy
Logging bucket → **Permissions** → **Bucket policy**: đã được cập nhật để cho phép **dịch vụ logging của S3** (`logging.s3.amazonaws.com`) **PutObject** vào bucket.

### Xem log
Sau **vài giờ**, refresh → có **nhiều file log**. Mở một file → khá khó đọc, nhưng có: **API call**, **kết quả (success/fail)**, **ai truy cập**, **bucket nào**, **thời điểm**… và nhiều thông tin khác.

---

## 2. Tóm tắt

| Bước | Thao tác |
|---|---|
| 1 | Tạo **logging bucket** (cùng Region) |
| 2 | Bucket nguồn → Properties → **Server access logging → Enable** |
| 3 | Chọn destination (prefix tùy chọn), log key format |
| 4 | Bucket policy của logging bucket **tự cập nhật** cho `logging.s3.amazonaws.com` |
| 5 | Đợi (có thể **vài giờ**) → xem file log |

💡 Log không thời gian thực – best-effort delivery, có thể chậm vài giờ.
