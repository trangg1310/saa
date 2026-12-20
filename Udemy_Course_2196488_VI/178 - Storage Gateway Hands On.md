# Bài 178 – Thực hành Storage Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào **Storage Gateway** → **Create gateway**, tên **Demo Gateway**, xem các tùy chọn:

### Gateway types
- **Amazon S3 File Gateway**: truy cập file trong S3 trực tiếp qua **NFS hoặc SMB**, có **local caching**.
- **Amazon FSx File Gateway**: **bị làm mờ** vì **sắp ngừng** – bỏ qua.
- **Tape Gateway**.
- **Volume Gateway**.

### Host platform (S3 File Gateway)
Host được trên:
- **VMware**, **Microsoft Hyper-V**, **Linux KVM** → đặt gateway **trực tiếp on-premises** trong data center → dữ liệu S3 nằm **gần server hơn**.
- **Amazon EC2** → cache và gateway nằm **trong tài khoản AWS** – có thể mong muốn hoặc không tùy use case.

### Tape Gateway
Cũng có nhiều platform; tạo **tape archive** dùng **iSCSI VTL**, lưu tape trên **Amazon S3 Glacier**.

### Volume Gateway
**Block storage volume** **backed by S3**, hai tùy chọn:
- **Cached volume**: **dữ liệu chính lưu trên S3**, dữ liệu **truy cập thường xuyên** giữ **cache cục bộ** để truy cập độ trễ thấp.
- **Stored volume**: **toàn bộ dataset lưu cục bộ**, **đồng bộ bất đồng bộ** lên S3.

---

## 2. Tóm tắt

| Gateway | Platform | Ghi chú |
|---|---|---|
| S3 File Gateway | VMware, Hyper-V, KVM, **EC2** | NFS/SMB + local cache |
| FSx File Gateway | — | **Đang ngừng** |
| Tape Gateway | Nhiều platform | iSCSI VTL → S3 Glacier |
| Volume Gateway | Nhiều platform | **Cached** (primary S3) / **Stored** (primary local) |

💡 Còn có **Storage Gateway Hardware Appliance** – thiết bị phần cứng mua từ AWS khi on-prem **không có hạ tầng ảo hóa** để chạy VM.
