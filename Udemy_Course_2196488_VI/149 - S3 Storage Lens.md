# Bài 149 – S3 Storage Lens

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**S3 Storage Lens** giúp **hiểu, phân tích và tối ưu** lưu trữ trên **toàn bộ AWS Organization**.
- **Phát hiện bất thường (anomalies)**, **tìm cơ hội tiết kiệm chi phí**, áp dụng **best practice bảo vệ dữ liệu** trên toàn Organization.
- Có **metric sử dụng và hoạt động 30 ngày**.
- **Tổng hợp** dữ liệu ở cấp **Organization**, hoặc theo **tài khoản, Region, bucket, thậm chí prefix**.
- Tạo **dashboard riêng** hoặc dùng **dashboard mặc định**.
- **Xuất metric/báo cáo** vào S3 bucket dạng **CSV** hoặc **Parquet**.

→ Tổng hợp dữ liệu từ organization, account, region, bucket → báo cáo → cho **summary insights**, **data protection**, **cost efficiency**.

### Default dashboard
- Hiển thị **insights và xu hướng** cho cả metric **free** và **advanced**.
- Dữ liệu **trên nhiều Region và nhiều tài khoản** – không cần thiết lập filter, **được S3 cấu hình sẵn**.
- **Không xóa được**, nhưng **có thể tắt (disable)**.
- Chọn Region, account, bucket, storage class… → xem **tổng dung lượng**, **số object**, **kích thước object trung bình**, **số bucket**, **số tài khoản**, chi tiết theo tài khoản/Region.

### Các nhóm metric
- **Summary metrics**: insights chung – `StorageBytes`, `ObjectCount`. Use case: tìm bucket/prefix **tăng nhanh nhất** hoặc **không được dùng** (dung lượng/số object không đổi).
- **Cost-optimization metrics**: `NonCurrentVersionStorageBytes` (dung lượng version không hiện hành), `IncompleteMultipartUploadStorageBytes` (dung lượng multi-part upload dở dang). Use case: tìm bucket có **multi-part upload thất bại**, object có thể chuyển sang **class rẻ hơn**.
- **Data-protection metrics**: `VersioningEnabledBucketCount`, `MFADeleteEnabledBucketCount`, `SSEKMSEnabledBucketCount`, `CrossRegionReplicationRuleCount`… Use case: tìm bucket **không tuân thủ best practice** bảo vệ dữ liệu.
- **Access-management metrics**: insights về **Object Ownership** của bucket.
- **Event metrics**: bao nhiêu bucket cấu hình **S3 Event Notifications**.
- **Performance metrics**: bao nhiêu bucket bật **Transfer Acceleration**.
- **Activity metrics**: `AllRequests`, `GetRequests`, `PutRequests`, `BytesDownloaded`…
- **Detailed status code metrics**: `200 OK`, `403 Forbidden`… để hiểu kiểu truy cập.

### Free vs Advanced (trả phí)
- **Free metrics**: tự động có cho mọi khách hàng, khoảng **28 usage metrics**, dữ liệu truy vấn được **14 ngày**.
- **Advanced metrics and recommendations** (trả phí): thêm **Activity**, **Advanced Cost Optimization**, **Advanced Data Protection**, **Status Code**; **publish lên CloudWatch** (không tốn thêm phí); thu thập metric ở **cấp prefix**; dữ liệu lưu **15 tháng**.

---

## 2. Tóm tắt kiến thức

| | **Free** | **Advanced (paid)** |
|---|---|---|
| Số metric | ~28 usage metrics | + Activity, Advanced Cost, Advanced Data Protection, Status Codes |
| Lưu dữ liệu | **14 ngày** | **15 tháng** |
| CloudWatch | ❌ | ✅ |
| Prefix-level | ❌ | ✅ |

| Đặc điểm | Chi tiết |
|---|---|
| Phạm vi | **Organization**, account, Region, bucket, prefix |
| Default dashboard | **Multi-Region, multi-account**, không xóa được (chỉ disable) |
| Export | S3 – **CSV / Parquet** |

### Mẹo thi SAA
- "Phân tích lưu trữ S3 **toàn Organization**, tìm bucket chưa bật versioning/mã hóa, tối ưu chi phí" → **S3 Storage Lens**.
- Phân biệt: **S3 Analytics** = khuyến nghị lifecycle Standard → IA cho **một bucket**.
