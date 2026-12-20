# Bài 091 – Amazon Aurora

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đề thi ngày càng hỏi nhiều về **Amazon Aurora**. Không cần hiểu sâu, nhưng cần đủ tổng quan để hiểu cách nó hoạt động.

### Đặc điểm chính
- **Công nghệ độc quyền của AWS**, **không mã nguồn mở**.
- **Tương thích PostgreSQL và MySQL** – có driver tương thích: kết nối như với PostgreSQL/MySQL là chạy.
- **Tối ưu cho cloud**: hiệu năng **gấp 5 lần MySQL trên RDS**, **gấp 3 lần PostgreSQL trên RDS**, cùng nhiều cải tiến khác.
- **Storage tự động tăng**: bắt đầu **10 GB**, tự tăng tới **256 TB** khi đưa thêm dữ liệu → DBA/SysOps không cần lo giám sát dung lượng đĩa.
- **Tới 15 read replicas**, sao chép **nhanh hơn MySQL** – **độ trễ replica dưới 10 ms**.
- **Failover gần như tức thì** – nhanh hơn nhiều so với Multi-AZ trên MySQL RDS. Vì cloud-native nên **mặc định có high availability**.
- **Chi phí cao hơn RDS khoảng 20%**, nhưng hiệu quả hơn nhiều nên ở quy mô lớn lại **tiết kiệm hơn**.

### High Availability & Read Scaling
- Mỗi lần ghi, Aurora lưu **6 bản sao dữ liệu trên 3 AZ**.
- **Ghi cần 4/6 bản sao** → mất một AZ vẫn ổn.
- **Đọc cần 3/6 bản sao** → sẵn sàng cao cho đọc.
- **Tự phục hồi (self-healing)**: dữ liệu hỏng được sửa qua **peer-to-peer replication** phía sau.
- Không phụ thuộc vào một volume mà **hàng trăm volume** → giảm rủi ro rất nhiều (bạn không cần quản lý).

**Sơ đồ storage:** 3 AZ, một **shared storage volume** (logical) – có replication, self-healing, auto-expanding. Ghi dữ liệu xanh → 6 bản ở 3 AZ; ghi dữ liệu cam → 6 bản ở 3 AZ… dữ liệu được **chia khối (striped)** trên nhiều volume. Bạn không tương tác trực tiếp với storage.

### Master & Replicas
- Giống Multi-AZ của RDS: **chỉ một instance nhận ghi – master**.
- Master lỗi → **failover dưới 30 giây** trung bình.
- Trên master có **tới 15 read replica** phục vụ đọc → mở rộng workload đọc.
- **Bất kỳ read replica nào cũng có thể thành master** khi master lỗi (khác cách RDS hoạt động).
- Read replica hỗ trợ **cross-region replication**.

→ Nhớ: **một master, nhiều replica, storage được sao chép, tự phục hồi, tự mở rộng** theo từng khối nhỏ.

### Aurora DB Cluster – cách client kết nối
- **Shared storage volume** tự mở rộng; **chỉ master ghi** vào storage.
- Vì master có thể đổi khi failover, Aurora cung cấp **Writer Endpoint** – một DNS name **luôn trỏ tới master**. Dù failover, client vẫn kết nối writer endpoint và được chuyển đúng instance.
- Read replicas có thể bật **Auto Scaling** (1–15 replica) để luôn có đúng số lượng.
- Vì auto scaling, ứng dụng khó theo dõi replica ở đâu, URL nào → **Reader Endpoint** (phải nhớ cho kỳ thi): giống writer endpoint, giúp **cân bằng tải kết nối** và tự kết nối tới **mọi read replica**. Client kết nối reader endpoint sẽ được nối tới một replica.
- ⚠️ Cân bằng tải ở **cấp kết nối (connection level)**, **không phải cấp câu lệnh (statement level)**.

### Tính năng
- Automatic failover, backup & recovery, isolation & security, tuân thủ ngành (industry compliance), **push-button scaling** (auto scaling).
- **Automated patching với zero downtime**.
- Advanced monitoring, routine maintenance.
- **Backtrack**: khôi phục dữ liệu về **bất kỳ thời điểm nào** – **không dựa vào backup** mà cơ chế khác. Có thể nói "quay về 4 giờ chiều hôm qua", rồi "à không, 5 giờ chiều hôm qua" – vẫn được.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Aurora |
|---|---|
| Tương thích | **MySQL, PostgreSQL** |
| Hiệu năng | **5× MySQL RDS**, **3× PostgreSQL RDS** |
| Storage | **10 GB → 256 TB**, tự động tăng |
| Bản sao | **6 bản / 3 AZ** – ghi cần 4, đọc cần 3, self-healing |
| Read replicas | Tới **15**, lag < 10 ms, **auto scaling**, cross-region |
| Failover | **< 30 giây**, replica nào cũng thành master được |
| Giá | ~**+20%** so với RDS |
| Endpoint | **Writer endpoint** (master), **Reader endpoint** (load balance replicas, cấp connection) |
| Đặc biệt | **Backtrack** (rewind không cần backup) |

### Mẹo thi SAA
- "Endpoint luôn trỏ tới master sau failover" → **Writer Endpoint**.
- "Phân phối kết nối đọc tới các replica (kể cả auto-scaled)" → **Reader Endpoint**.
- "Quay database về thời điểm X mà không restore từ backup" → **Aurora Backtrack**.
- "Storage tự tăng, không lo dung lượng" → Aurora (tới 256 TB).
