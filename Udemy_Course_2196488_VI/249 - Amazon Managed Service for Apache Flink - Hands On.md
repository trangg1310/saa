# Bài 249 – Managed Service for Apache Flink: Thực hành (tổng quan console)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đây là dịch vụ **Amazon Kinesis**, tôi muốn cho bạn xem các tùy chọn của **Kinesis Data Analytics**. Có hai thứ:

### 1. Streaming application
Hoàn toàn dựa trên **Apache Flink** – đây là Kinesis Data Analytics for Apache Flink. Bạn chọn **phiên bản runtime Apache Flink** được hỗ trợ, đặt **tên ứng dụng**, nhập thông tin cấu hình production… → tạo ra **streaming application** dùng trên AWS. Sau đó phải **upload ứng dụng** của mình (ta không có ứng dụng Flink sẵn vì khá phức tạp). Có thể chạy và **giám sát bằng Apache Flink dashboard**.

### 2. Studio notebook
Nếu chỉ muốn làm **phân tích một lần**, mở **Studio notebook** – tạo nhanh một notebook để bắt đầu chạy ứng dụng streaming, vẫn dựa trên Apache Flink. Tôi sẽ không làm.

### 3. SQL applications (legacy)
Kinesis Data Analytics for **SQL applications** nằm ở bên trái, mục **SQL applications (legacy)**. AWS giờ khuyến nghị luôn dùng **Studio và Apache Flink**. Nhưng nếu muốn, ví dụ, **đọc từ Kinesis Data Firehose**, bạn tạo SQL application kiểu legacy: đặt tên, rồi vào **real-time analytics** viết SQL cho ứng dụng.

Bài này chỉ là tổng quan – **bạn không cần biết gì về Kinesis Data Analytics cho đề này**, tôi chỉ muốn giới thiệu nhanh các tùy chọn.

---

## 2. Phân tích & tóm tắt kiến thức

### Các tùy chọn trong console

| Tùy chọn | Mô tả |
|---|---|
| **Streaming application** | Upload app Apache Flink (JAR), chạy & giám sát qua **Flink dashboard** |
| **Studio notebook** | Notebook (Zeppelin) để phân tích **tương tác / một lần** bằng Flink SQL, Python, Scala |
| **SQL applications (legacy)** | Phân tích bằng SQL; đọc được từ **KDS và Firehose** |

> 📝 Ghi chú: **Kinesis Data Analytics for SQL Applications** đã bị AWS **ngừng** (không tạo ứng dụng mới từ cuối 2025, kết thúc hoàn toàn đầu 2026). Dùng **Managed Service for Apache Flink** thay thế.

### 💡 Ghi nhớ
- Bài này **không thi**; chỉ cần nhớ ý của bài 248: Flink xử lý **stream real-time** từ **KDS/MSK**.
