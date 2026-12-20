# Bài 087 – Tổng quan Amazon RDS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**RDS (Relational Database Service)** là **dịch vụ cơ sở dữ liệu được quản lý (managed)** cho các database dùng **SQL** làm ngôn ngữ truy vấn. SQL là ngôn ngữ có cấu trúc để truy vấn database, rất phổ biến và chạy trên nhiều engine. RDS cho phép tạo database trên cloud, được AWS quản lý, với nhiều lợi ích.

### Các engine được hỗ trợ (cần nhớ)
- **PostgreSQL**
- **MySQL**
- **MariaDB**
- **Oracle**
- **Microsoft SQL Server**
- **IBM DB2**
- **Aurora** – database độc quyền của AWS (sẽ học kỹ)

### Vì sao dùng RDS thay vì tự cài database trên EC2?
RDS là managed service nên AWS cung cấp nhiều thứ ngoài việc "cho một database":
- **Tự động cấp phát** database và **vá (patch) hệ điều hành** bên dưới.
- **Backup liên tục** và khôi phục tới một thời điểm cụ thể – **Point in Time Restore**.
- **Dashboard giám sát** hiệu năng.
- **Read replicas** để tăng hiệu năng đọc (có bài riêng).
- **Multi-AZ** cho disaster recovery (có bài riêng).
- **Maintenance windows** cho việc nâng cấp.
- **Khả năng mở rộng**: **dọc** (tăng instance type) và **ngang** (thêm read replica).
- Lưu trữ dựa trên **EBS**.

**Điều không có:** **không thể SSH** vào RDS instance. Vì là managed service, ta không truy cập được EC2 bên dưới. Nhưng không sao, vì ta được tất cả những thứ trên mà nếu tự cài trên EC2 thì phải tự làm.

### RDS Storage Auto Scaling (có thể ra thi)
Khi tạo RDS phải khai báo dung lượng (vd. **20 GB**). Nếu dùng nhiều và sắp hết dung lượng, khi bật **Storage Auto Scaling**, RDS sẽ **phát hiện và tự động tăng dung lượng** – không cần thao tác như dừng database để tăng storage.
- Tránh việc phải **scale storage thủ công**.
- Phải đặt **Maximum Storage Threshold** – giới hạn tối đa (không muốn tăng vô hạn).
- Tự động tăng khi:
  - **Dung lượng trống < 10%** dung lượng đã cấp phát,
  - Tình trạng thiếu dung lượng **kéo dài hơn 5 phút**,
  - Đã qua **6 giờ** kể từ lần thay đổi trước.
- Rất hữu ích cho ứng dụng có **workload khó đoán**.
- Hỗ trợ **mọi engine** RDS.

---

## 2. Tóm tắt kiến thức

| Lợi ích RDS | Chi tiết |
|---|---|
| Managed | Provisioning, OS patching tự động |
| Backup | Liên tục, **Point-in-Time Restore** |
| Scale | Dọc (instance type), Ngang (read replicas) |
| HA / DR | **Multi-AZ** |
| Storage | EBS, **Storage Auto Scaling** |
| Giới hạn | **Không SSH** (trừ RDS Custom – bài 090) |

### Storage Auto Scaling – điều kiện
Free < **10%** · kéo dài > **5 phút** · cách lần sửa trước > **6 giờ** · cần **Max Storage Threshold**.

### Mẹo thi SAA
- Thuộc 7 engine: **PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, DB2, Aurora**.
- "Workload khó đoán, tránh hết dung lượng, không thao tác thủ công" → **RDS Storage Auto Scaling**.
- "Cần truy cập OS của database" → RDS thường **không được** → RDS Custom hoặc EC2.
