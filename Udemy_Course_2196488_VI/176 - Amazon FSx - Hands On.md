# Bài 176 – Thực hành Amazon FSx

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Amazon FSx cung cấp **file system được quản lý** trên AWS. **Create file system** → chọn một trong nhiều loại; 4 loại cần biết cho thi (không cập nhật thêm trừ khi xuất hiện trong đề).

### FSx for Lustre
- Nhập chi tiết file system; chọn **deployment and storage type** (hiệu năng tổng thể tốt hơn), **throughput**…; đặt trong **VPC**; chọn mức **mã hóa**.
- Không cần biết quá chi tiết, chỉ cần nhớ có tùy chọn **Persistent** và **Scratch**.

### FSx for Windows File Server
- Có **Windows File Server** trên AWS, truy cập bằng **SMB (Server Message Block)**.
- Tùy chọn:
  - **Multi-AZ** hoặc **Single-AZ** (tốt cho dev; Multi-AZ cho production).
  - **Storage type**: **SSD** hoặc **HDD**.
  - **Throughput capacity** phụ thuộc **storage capacity** (vd. 10.000 GB sẽ có các mức throughput tương ứng).
  - Đặt trong **VPC**.
  - **Windows authentication** với **Active Directory**: **AWS Managed Microsoft AD** hoặc **Self-managed Microsoft AD**.
  - **Encryption**, và thêm: **auditing**, **access**, **backup & maintenance**…

### FSx for NetApp ONTAP
- Mang file system NetApp ONTAP phổ biến lên AWS; tương thích **Linux, Windows, macOS**, hiệu năng rất tốt.
- Tùy chọn: **Multi-AZ/Single-AZ**, **storage type/capacity**, **storage efficiency** – **deduplication, compression, compaction**.
- Có **Quick create** và **Standard create** (nhiều tùy chọn hơn).

### FSx for OpenZFS
- File system **ZFS** trên AWS, tương thích Linux, Windows, macOS.

Ở góc độ thi, cần biết **khác biệt giữa 4 loại** – chi tiết để chọn đúng đã có ở bài trước.

---

## 2. Tóm tắt

| Loại | Tùy chọn chính trong console |
|---|---|
| **Lustre** | Deployment **Scratch / Persistent**, throughput, VPC, encryption |
| **Windows** | Multi-AZ/Single-AZ, **SSD/HDD**, throughput, **Active Directory** (AWS Managed / Self-managed) |
| **NetApp ONTAP** | Multi-AZ/Single-AZ, **dedup, compression, compaction** |
| **OpenZFS** | NFS, đa OS |
