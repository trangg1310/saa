# Bài 092 – Thực hành Amazon Aurora

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

⚠️ Làm theo bài này **sẽ tốn tiền**. Quan trọng nhất là theo dõi các tùy chọn; không cần thực sự tạo nếu không có ngân sách.

### Tạo Aurora database
**Standard create**. Có hai lựa chọn: **Aurora MySQL-compatible** và **Aurora PostgreSQL-compatible** → chọn **MySQL**.

- **Version**: có bộ lọc để chỉ hiện version hỗ trợ **Global Database**, **Parallel Query**, hoặc **Serverless v2**. Giữ mặc định (vd. 3.04.1 – có thể khác với bạn).
- **Template**: **Production** (cho phép cấu hình mọi thứ).
- **DB cluster identifier**: `database-2`; master username `admin`, nhập password.
- **Cluster storage configuration**:
  - **Aurora Standard**: tiết kiệm chi phí cho workload không dùng nhiều I/O.
  - **Aurora I/O-Optimized**: khi có **nhiều thao tác đọc/ghi (I/O) cao**.
- **Instance configuration**: nhiều class – **memory optimized**, **burstable**, có thể bao gồm thế hệ cũ. Chọn **db.t3.medium**.
  - Nếu version hỗ trợ serverless sẽ thấy **Serverless v2**: không chọn instance type mà chọn **Aurora Capacity Unit (ACU)** – **min ACU** và **max ACU** → database tự scale giữa hai mức.
- **Availability & durability**: **Create an Aurora Replica** – tạo **reader node ở AZ khác** → tăng availability, đọc tốt hơn qua các AZ, **failover nhanh** (tốn thêm tiền nhưng thấy được sức mạnh Aurora).
- **Connectivity**:
  - Không kết nối EC2; network type **IPv4** (hoặc **dual-stack** nếu VPC có IPv6).
  - **Default VPC**, default subnet group; **Public access: Yes**.
  - Security group mới: **demo-database-aurora**.
  - Port **3306** (MySQL).
  - **Local write forwarding**: nếu ghi được gửi tới read replica thì **tự động chuyển** sang writer → quản lý kết nối dễ hơn.
- **Database authentication**: có **IAM database authentication** hoặc **Kerberos** (xác thực bằng cơ chế bên ngoài).
- **Enhanced monitoring**: tắt.
- **Additional configuration**: initial database `mydb`, **backup retention 1 ngày**, **encryption**, **Backtrack** (tua ngược database), **log exports**, **Deletion protection**.
- Có hiển thị **chi phí hàng tháng ước tính** – lưu ý.

→ **Create database**.

### Kết quả
Một **regional cluster** gồm **writer instance** và **reader instance** ở **AZ khác nhau** – sức mạnh của Aurora.

Vào `database-2` → **Connectivity**: có **2 endpoint**:
- **Writer endpoint** – luôn dẫn tới writer instance đúng.
- **Reader endpoint** – luôn dẫn tới reader instance.
→ Ứng dụng **nên dùng các endpoint này**. Mỗi instance cũng có **endpoint riêng**.

### Tính năng khác (Actions)
- **Add reader**: thêm reader để tăng năng lực.
- **Create cross-Region read replica**.
- **Restore to point in time**.
- **Add replica auto scaling**: tạo policy – dựa trên **CPU trung bình** hoặc **số kết nối trung bình** của Aurora replica. Ví dụ policy giữ **target 60%**, vượt thì tạo thêm replica; đặt thời gian scaling, **min 1 – max 15** replica. (Cancel.)
- **Add AWS Region**: chỉ khi chọn version hỗ trợ **Global Database** → tạo **Aurora toàn cầu**. Với cluster này chưa được vì cần **instance size tương thích** (vd. loại large).

Aurora: hiệu năng tuyệt vời, khả năng mở rộng lớn, global, serverless – một database rất hoàn chỉnh.

### Xóa
Không xóa cluster ngay được. Phải:
1. Xóa **reader instance** (gõ `delete me`).
2. Xóa **writer instance** (gõ `delete me`).
3. Khi cả hai đã xóa → xóa **cluster**.

---

## 2. Tóm tắt

| Thiết lập | Lựa chọn |
|---|---|
| Edition | Aurora **MySQL** / PostgreSQL compatible |
| Storage config | **Standard** (chi phí) / **I/O-Optimized** (I/O cao) |
| Instance | Provisioned (db.t3.medium…) hoặc **Serverless v2 (ACU min–max)** |
| HA | **Aurora Replica ở AZ khác** |
| Endpoint | **Writer** + **Reader** (+ endpoint riêng mỗi instance) |
| Tùy chọn thêm | Local write forwarding, IAM/Kerberos auth, Backtrack, encryption, deletion protection |

### Thao tác quan trọng
- **Replica auto scaling**: target CPU/connections, 1–15 replicas.
- **Global Database**: Actions → Add AWS Region (cần version & instance size phù hợp).
- Xóa: **reader → writer → cluster**.
