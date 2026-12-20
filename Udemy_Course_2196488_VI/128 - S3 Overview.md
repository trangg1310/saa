# Bài 128 – Tổng quan Amazon S3

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Section này rất quan trọng vì **Amazon S3** là một trong những **khối xây dựng chính** của AWS. S3 được quảng bá là **lưu trữ mở rộng vô hạn (infinitely scaling storage)**. Rất nhiều website dùng S3 làm xương sống, và nhiều dịch vụ AWS cũng tích hợp với S3.

### Use cases
Vì cốt lõi là **lưu trữ**, S3 có rất nhiều use case:
- **Backup và lưu trữ** (file, đĩa…).
- **Disaster recovery** – chuyển dữ liệu sang Region khác; Region sập thì dữ liệu vẫn được sao lưu nơi khác.
- **Lưu trữ lâu dài (archive)** – lưu và truy xuất sau với chi phí **rẻ hơn nhiều**.
- **Hybrid cloud storage** – mở rộng storage on-premises lên cloud.
- **Host ứng dụng**, **host media** (video, ảnh…).
- **Data lake** và **phân tích big data**.
- **Phân phối bản cập nhật phần mềm**.
- **Host website tĩnh**.

Ví dụ: **Nasdaq** lưu **7 năm dữ liệu** trong **S3 Glacier** (dịch vụ lưu trữ lâu dài của S3); **Sysco** chạy phân tích trên dữ liệu S3 để có business insights.

### Buckets
- S3 cho phép lưu **objects (file)** trong **buckets** – như "thư mục" trên cloud.
- **Bucket được định nghĩa ở cấp Region** – tạo bucket cho một Region cụ thể. Dù S3 có **giao diện toàn cầu** (xem được bucket của mọi Region), mỗi bucket vẫn **gắn với một Region**.

**Đặt tên bucket:**
- Trước đây tên bucket phải **duy nhất toàn cầu** – trên mọi Region, mọi tài khoản.
- Tính năng mới: **Account Regional Namespace** – dùng lại cùng tên bucket qua các Region/tài khoản, vì AWS **thêm hậu tố (suffix)** đảm bảo vẫn duy nhất.
- **Quy tắc đặt tên**: **không chữ hoa**, **không dấu gạch dưới**, **không phải địa chỉ IP**, phải **bắt đầu bằng chữ thường hoặc số**, **không bắt đầu bằng `xn--`**, **không kết thúc bằng `-s3alias`**. Dùng chữ và số đơn giản là ổn.

### Objects
- Object (file) có một **key** – là **đường dẫn đầy đủ** của file:
  - `s3://my-bucket/my_file.txt` → key là `my_file.txt`.
  - `s3://my-bucket/my_folder1/another_folder/my_file.txt` → key là toàn bộ đường dẫn.
- Key = **prefix** + **object name**: prefix `my_folder1/another_folder/`, object name `my_file.txt`.
- S3 **không có khái niệm thư mục thực sự** (dù console hiển thị như có thư mục). Mọi thứ chỉ là **key** – những cái tên rất dài chứa dấu `/`.

**Nội dung object:**
- **Value** = nội dung (body) – upload gì cũng được.
- **Kích thước tối đa 50 TB** (giảng viên nói; xem ghi chú bên dưới).
- File **> 5 GB** phải dùng **multi-part upload** để chia thành nhiều phần (vd. file 5 TB → ít nhất 1.000 phần 5 GB).
- **Metadata**: danh sách cặp key-value (do hệ thống hoặc user đặt) mô tả file.
- **Tags**: cặp key-value Unicode, **tối đa 10** – hữu ích cho **bảo mật** và **lifecycle**.
- **Version ID** – nếu bật **versioning**.

---

## 2. Tóm tắt kiến thức

| Khái niệm | Chi tiết |
|---|---|
| Bucket | Gắn với **Region**; tên duy nhất toàn cầu (hoặc **Account Regional Namespace**) |
| Tên bucket | Chữ thường/số, 3–63 ký tự, không `_`, không IP, không `xn--`, không `-s3alias` |
| Object key | **Đường dẫn đầy đủ** = prefix + object name (không có thư mục thật) |
| Kích thước object | Tối đa **5 TB** theo giới hạn truyền thống (giảng viên nhắc 50 TB theo cập nhật mới) |
| Multi-part upload | **Bắt buộc > 5 GB**, khuyến nghị > 100 MB |
| Metadata | Key-value (system/user) |
| Tags | Tối đa **10** – dùng cho security, lifecycle |
| Version ID | Khi bật versioning |

> 📝 Ghi chú: giới hạn object S3 lâu nay là **5 TB**. Bản ghi bài giảng nói 50 TB – khi đi thi, hãy dựa theo tài liệu AWS hiện hành.

### Mẹo thi SAA
- "File > 5 GB không upload được bằng PUT" → **multi-part upload**.
- S3 là **object storage** (không phải block như EBS hay file như EFS).
