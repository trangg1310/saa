# Bài 355 – Migrate RDS & Aurora

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài ngắn mà tiếc là phải học cho đề – có thể chỉ một câu hỏi: các cách **migrate sang Aurora MySQL**.

### RDS MySQL → Aurora MySQL
- **Cách 1**: tạo **DB snapshot** từ RDS MySQL rồi **restore snapshot thành Aurora MySQL**. Có thể có **downtime** vì phải dừng thao tác trên MySQL trước khi migrate.
- **Cách 2** (liên tục hơn): tạo **Aurora Read Replica** từ RDS MySQL. Khi **replica lag = 0** (Aurora replica đã bắt kịp hoàn toàn), **promote** nó thành **DB cluster riêng**. Có thể **lâu hơn** cách snapshot và **tốn tiền** vì chi phí mạng cho replication.

### MySQL bên ngoài RDS → Aurora MySQL
- **Percona XtraBackup**: backup tạo file → đưa lên **S3** → Aurora có tùy chọn **import trực tiếp file backup** thành **Aurora MySQL DB cluster mới**. Chỉ hỗ trợ **Percona XtraBackup**.
- **mysqldump**: chạy với database MySQL, **pipe output** vào Aurora hiện có. **Rất lâu** và **không dùng S3**.
- **DMS**: nếu cả hai database đều chạy → **replication liên tục** giữa hai database.

### PostgreSQL – tương tự
**RDS PostgreSQL → Aurora PostgreSQL:**
- **Snapshot** → restore thành Aurora;
- Hoặc tạo **Aurora Read Replica** → đợi replication lag = 0 → **promote** thành cluster riêng.

**PostgreSQL bên ngoài:**
- Tạo backup → đưa lên **S3** → import bằng **extension `aws_s3` của Aurora** → tạo database mới.
- Hoặc dùng **DMS** migrate liên tục PostgreSQL → Aurora.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng tổng hợp

| Nguồn | Cách | Downtime | Ghi chú |
|---|---|---|---|
| **RDS MySQL/PostgreSQL** | **Snapshot → restore Aurora** | Có | Nhanh, đơn giản |
| **RDS MySQL/PostgreSQL** | **Aurora Read Replica → promote** | Gần 0 | Chậm hơn, phí mạng |
| **MySQL ngoài RDS** | **Percona XtraBackup → S3 → Aurora** | Có | Chỉ Percona |
| **MySQL ngoài RDS** | **mysqldump** → pipe vào Aurora | Có | Chậm, không dùng S3 |
| **PostgreSQL ngoài RDS** | Backup → **S3** → **`aws_s3` extension** | Có | |
| **Mọi nguồn đang chạy** | **DMS** (CDC) | Gần 0 | Liên tục |

### Luồng Aurora Read Replica
```text
RDS MySQL (primary) ──replication──► Aurora Read Replica
                                      replica lag = 0 → Promote → Aurora cluster độc lập → chuyển ứng dụng
```

### 💡 Mẹo thi SAA
- **"MySQL on-prem → Aurora, dùng file backup trên S3"** → **Percona XtraBackup**.
- **"RDS MySQL → Aurora, downtime tối thiểu"** → **Aurora Read Replica + promote** (hoặc DMS).
