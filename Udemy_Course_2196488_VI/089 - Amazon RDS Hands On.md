# Bài 089 – Thực hành Amazon RDS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo database
**Aurora and RDS console → Databases → Create database**. Có **Easy create** hoặc **Full configuration** → chọn Full configuration để xem các tùy chọn.

- **Engine options**: Aurora (MySQL / PostgreSQL-compatible), MySQL, PostgreSQL, và các engine khác → chọn **MySQL** cho đơn giản; engine version để mặc định.
- **Templates**: **Production** (nhiều thiết lập hơn), **Dev/Test**, **Free tier**.
  - Với Production có: **Multi-AZ DB instance deployment** (2 instance) hoặc **Multi-AZ DB cluster deployment** (3 instance) – cho production qua nhiều AZ.
  - Chọn **Free tier** → chỉ có **Single-AZ DB instance deployment** (1 instance).
- **DB identifier**: mặc định; **Master username**: `admin`.
- **Credentials management**:
  - Tự tạo password và để RDS quản lý (**self-managed**), hoặc
  - Để **AWS Secrets Manager** quản lý – **an toàn nhất** nhưng **có phí**.
  - Chọn self-managed, password `password` (rất yếu, chỉ để demo).
- **Database authentication**: chọn **password authentication**; có tùy chọn **IAM database authentication**.
- **Instance configuration**: dùng loại free tier, vd. **db.t4g.micro** hoặc **db.t3.micro** – chọn mặc định.
- **Storage**: **20 GB**. Trong **Additional storage configuration** có **Enable storage autoscaling**, vd. tự tăng tới **1000 GB**.
- **Connectivity**:
  - **Don't connect to an EC2 compute resource**, **default VPC**, subnet group mặc định.
  - **Public access: Yes** – để truy cập database qua public IP.
  - **VPC security group**: **Create new**, tên **demo-rds**.
  - AZ: no preference; không dùng **RDS Proxy**.
  - **Port 3306** (port MySQL).
- **Monitoring**: Database Insights **standard**; có thể bật **Enhanced monitoring** và **export logs**.
- **Additional configuration → Initial database name**: `mydb`.
- **Estimated monthly cost**: thông tin **RDS Free Tier** – miễn phí **12 tháng** với các instance type này.

→ **Create database**.

### Cài SQL client
Trong lúc chờ, tải **SQLECTRON** (GUI SQL client) – chọn bản cho hệ điều hành (Windows, Mac .dmg) và cài.

### Kết nối database
Khi database **Available**:
- Có **Endpoint** và **port 3306**, gắn với security group. Security group có inbound **TCP 3306** **từ IP của bạn**. Nếu kết nối gặp vấn đề, có thể sửa thành **Anywhere (IPv4)**.
- Trong SQLECTRON: **Add** connection tên `RDSDemo`, loại **MySQL**, server address = endpoint, port 3306, user `admin`, password `password`, initial database `mydb` → **Test** → thành công. Nếu thất bại: kiểm tra (1) database có **public** không, (2) **security group** có cho phép IP của bạn không.
- **Save → Connect** → vào `mydb`.

**Thử SQL** (ngoài phạm vi đề thi):
```sql
CREATE TABLE mytable (name VARCHAR(20), first_name VARCHAR(20));
INSERT INTO mytable VALUES ('maarek', 'stephane');
SELECT * FROM mytable;
```

### Các tính năng khác
- **Create read replica**: tăng năng lực đọc; có thể chọn replica có **Multi-AZ** hay không (cancel, không tạo).
- **Monitoring**: **CPU Utilization**, **Database connections**… – dùng để quyết định scale.
- **Snapshots**: chụp snapshot, **restore** ở bất cứ đâu; **Restore to point in time**; **copy/migrate snapshot** sang Region khác.

Sức mạnh của RDS: database được quản lý giúp – có replica, Multi-AZ, tăng instance type khi cần…

### Xóa database
1. **Modify** → kéo xuống cuối → **tắt Deletion protection** → Continue → **Apply immediately**.
2. **Delete** → bỏ chọn **Create final snapshot**, xác nhận mọi dữ liệu sẽ mất, gõ `delete me` → Delete.

---

## 2. Tóm tắt

| Thiết lập | Giá trị trong bài |
|---|---|
| Engine | MySQL |
| Template | Free tier (Single-AZ) |
| Credentials | Self-managed (Secrets Manager: an toàn hơn, có phí) |
| Auth | Password (có IAM DB auth) |
| Instance | db.t4g.micro / db.t3.micro |
| Storage | 20 GB + **storage autoscaling** (max 1000 GB) |
| Public access | Yes |
| SG | `demo-rds`, inbound **TCP 3306** từ My IP |
| Initial DB | `mydb` |

### Lưu ý
- Kết nối thất bại → kiểm tra **Public access** & **Security group 3306**.
- Muốn xóa phải **tắt Deletion protection** trước.
- Template **Production** mở ra Multi-AZ instance (2 node) / Multi-AZ cluster (3 node).
