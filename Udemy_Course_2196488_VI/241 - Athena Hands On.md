# Bài 241 – Amazon Athena: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Dùng Athena để query dữ liệu từ S3 bucket. Mở **Query editor**.

### Cấu hình nơi lưu kết quả
Trước khi chạy query đầu tiên, phải đặt **query result location** trong S3. **Edit settings** → nhập S3 bucket để lưu kết quả. Tôi tạo bucket mới (tên duy nhất, region eu-central-1), copy đường dẫn S3 dán vào – hoặc **Browse S3** để chọn cho chắc, khỏi gõ sai. **Save**.

### Tạo database và table
Ta sẽ query bucket chứa **S3 access logs** – các object nằm ở đây.

1. Trong editor, chạy lệnh tạo database **s3_access_logs_db**. Bên trái giờ có database **default** và **s3_access_logs_db** – chọn cái mới, đã tạo ngay trong Athena.
2. Chạy query **tạo table** đại diện cho access log. Query này lấy từ **tài liệu S3/Athena** của AWS; chỉ cần sửa **LOCATION**: điền **tên bucket đích** và **prefix**. Bucket của tôi có mọi object ở cấp gốc nên không cần prefix (nếu có thư mục thì thêm `/tên-prefix`). Cần **dấu `/` ở cuối**; chạy lại → table được tạo, bên trái thấy table và mọi trường.

### Query dữ liệu
- **Preview table** (dấu ba chấm) → query **10 hàng**: bucket owner, bucket, request date time, IP, requester, request ID… Dễ hơn nhiều so với mở từng file.
- Query nâng cao – **tổng hợp**: đếm request theo **HTTP status** và **operation**. Chạy lâu hơn vì quét toàn bộ dữ liệu (~30 MB). Kết quả: ví dụ **404** xuất hiện 142 lần – nếu ta không mong có lỗi not found thì có thể có vấn đề.
- Query **truy cập trái phép (403)**: xem các hàng 403 để kiểm tra có ai cố truy cập trái phép vào bucket không, có cố ý hay không.

Ta đã dùng Athena query dữ liệu S3 rất dễ, **không dựng server nào** – hoàn toàn serverless. Chỉ cần tạo **database**, rồi tạo **table** trong database, là dùng **SQL** query trực tiếp được. Một trong những dịch vụ dễ và tuyệt nhất của AWS.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước dùng Athena
```text
1. Đặt Query result location (S3 bucket)
2. CREATE DATABASE s3_access_logs_db;
3. CREATE EXTERNAL TABLE ... LOCATION 's3://<bucket>/<prefix>/';   ← nhớ "/" cuối
4. SELECT ...
```

### Query mẫu
```sql
-- Đếm request theo HTTP status và operation
SELECT requesturi_operation, httpstatus, COUNT(*) AS total
FROM s3_access_logs_db.mybucket_logs
GROUP BY requesturi_operation, httpstatus;

-- Tìm truy cập bị từ chối
SELECT * FROM s3_access_logs_db.mybucket_logs
WHERE httpstatus = '403';
```

### Ghi nhớ
- Athena dùng **schema-on-read**: table chỉ là **metadata** (lưu trong **Glue Data Catalog**), dữ liệu vẫn nằm ở S3.
- Mỗi query **tính tiền theo dữ liệu quét** – query tổng hợp quét toàn bộ.
- Use case kinh điển: phân tích **S3 access logs, ELB logs, VPC Flow Logs, CloudTrail**.
