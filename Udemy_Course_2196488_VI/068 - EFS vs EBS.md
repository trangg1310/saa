# Bài 068 – So sánh EFS và EBS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### EBS volumes
- **Gắn vào một instance tại một thời điểm**, trừ trường hợp đặc biệt dùng **Multi-Attach** của **io1/io2** (cho use case rất cụ thể).
- **Bị khóa ở cấp AZ**: EC2 ở AZ 1 có EBS volume gắn vào; volume đó **không gắn được** vào EC2 ở AZ 2.
- **gp2**: IO **tăng khi dung lượng đĩa tăng**. **gp3** và **io1**: tăng IO **độc lập** với dung lượng.
- **Di chuyển EBS qua AZ**: chụp **snapshot** → **restore** snapshot ở AZ khác.
- **Backup EBS tiêu tốn IO** → **không nên chạy backup khi ứng dụng đang chịu nhiều tải**, vì có thể ảnh hưởng hiệu năng.
- **Root EBS volume** của instance **bị terminate theo mặc định** khi EC2 bị terminate – nhưng có thể tắt hành vi này.

### EFS
- Là **network file system**, mục tiêu là gắn vào **hàng trăm instance qua nhiều AZ** – khác biệt rõ ràng.
- Một EFS file system có **mount target ở nhiều AZ**, nhiều instance **chia sẻ cùng một file system**.
- Rất hữu ích, ví dụ với **WordPress**.
- **Chỉ dùng cho Linux instance** vì dùng **POSIX**.
- **Giá cao hơn EBS**, nhưng có thể dùng **storage tiers** để tiết kiệm.

### Instance Store
- **Gắn vật lý** vào EC2 instance → **mất EC2 instance thì mất luôn dữ liệu**.

---

## 2. Bảng so sánh tổng hợp

| | **EBS** | **EFS** | **Instance Store** |
|---|---|---|---|
| Loại | Block (network drive) | File (NFS) | Block (vật lý) |
| Gắn vào | **1 instance** (io1/io2 Multi-Attach: tới 16, cùng AZ) | **Hàng trăm instance** | 1 instance (của chính host) |
| Phạm vi | **1 AZ** | **Nhiều AZ** (Regional) hoặc One Zone | Host vật lý |
| Di chuyển AZ | Qua **snapshot** | Không cần | Không thể |
| OS | Linux & Windows | **Chỉ Linux** (POSIX) | Linux & Windows |
| Dung lượng | Cấp phát trước | **Tự mở rộng**, pay-per-use | Cố định theo instance type |
| Giá | Thấp hơn | **Cao hơn** (~3× gp2), giảm bằng storage tiers | Đã gồm trong giá instance |
| Bền vững | Bền vững (root mặc định xóa khi terminate) | Bền vững | **Ephemeral** |
| Use case | Boot volume, DB | WordPress, CMS, chia sẻ file | Cache, buffer, scratch |

### Mẹo thi SAA
- "Shared storage cho nhiều EC2 ở nhiều AZ" → **EFS**.
- "Block storage cho 1 instance, DB" → **EBS**.
- "Hiệu năng IO cao nhất, dữ liệu tạm" → **Instance Store**.
- "Backup EBS gây chậm" → lên lịch backup ngoài giờ cao điểm.
