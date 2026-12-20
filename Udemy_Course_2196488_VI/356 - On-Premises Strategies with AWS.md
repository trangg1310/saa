# Bài 356 – Chiến lược on-premises với AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thêm một bài lý thuyết, nhưng rất quan trọng cho đề: cần biết **ở mức rất tổng quan** các dịch vụ AWS cho **chiến lược on-premises với cloud** – nghe tên một lần là đủ.

### Amazon Linux 2 trên on-prem
Tải **Amazon Linux 2 AMI** dưới dạng **máy ảo**, định dạng **ISO**. Nạp ISO vào phần mềm tạo VM phổ biến: **VMware, KVM, VirtualBox (Oracle VM), Microsoft Hyper-V** → chạy **Amazon Linux 2 trên hạ tầng on-prem**, hoạt động được với user data… Khá hay.

### VM Import/Export
- **Migrate VM và ứng dụng hiện có** vào **EC2** trực tiếp.
- Tạo **chiến lược DR repository** nếu có nhiều VM on-prem muốn backup lên cloud.
- Vì là import **và export** → có thể **xuất VM ngược** từ EC2 về on-prem.

### AWS Application Discovery Service
- **Thu thập thông tin** về server on-prem để **lập kế hoạch migration**.
- Cung cấp **mức sử dụng server** và **dependency mapping** – hữu ích cho migration lớn.
- Theo dõi toàn bộ migration bằng **AWS Migration Hub**.

### AWS Database Migration Service (DMS)
- Replicate **on-prem → AWS**, **AWS → AWS**, **AWS → on-prem**.
- Ví dụ MySQL/PostgreSQL on-prem: dùng DMS replicate trong khi chuyển workload sang AWS; khi sẵn sàng, chuyển hoàn toàn sang AWS.
- Hỗ trợ nhiều công nghệ: Oracle, MySQL, DynamoDB… → use case như **MySQL → DynamoDB**.

### AWS Application Migration Service (MGN)
**Replication tăng dần (incremental)** các **server đang chạy** từ on-prem lên AWS.

Nhiều dịch vụ, nhưng chỉ cần nhớ tên ở mức tổng quan, để thấy tên trong đề thì biết **liên quan tới on-prem**.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng dịch vụ

| Dịch vụ | Mục đích |
|---|---|
| **Amazon Linux 2 ISO** | Chạy Amazon Linux trên VMware/KVM/VirtualBox/Hyper-V on-prem |
| **VM Import/Export** | Đưa VM vào **EC2** và xuất ngược ra |
| **Application Discovery Service** | Thu thập **utilization + dependency** để lập kế hoạch |
| **Migration Hub** | **Theo dõi** tiến độ migration tập trung |
| **DMS** | Migrate/replicate **database** |
| **MGN** | **Lift-and-shift server** (replication liên tục) |

### Lộ trình migration điển hình
```text
Discover (Application Discovery Service) → Plan (Migration Hub)
   → Migrate server (MGN) + database (DMS/SCT) → Theo dõi (Migration Hub)
```

> 📝 Ghi chú: Bài giảng có nhắc **Server Migration Service (SMS)** – dịch vụ này **đã bị AWS ngừng (2022)**, được thay bằng **MGN**. Amazon Linux 2 cũng sắp hết hỗ trợ (2026); bản kế nhiệm là **Amazon Linux 2023**.
