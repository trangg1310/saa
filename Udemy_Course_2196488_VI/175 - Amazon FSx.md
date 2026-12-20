# Bài 175 – Amazon FSx

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon FSx** cho phép khởi chạy **file system hiệu năng cao của bên thứ ba** trên AWS dưới dạng **dịch vụ được quản lý hoàn toàn**. Giống **RDS** (chạy MySQL, PostgreSQL…), nhưng cho **file system**:
- **FSx for Lustre**
- **FSx for Windows File Server**
- **FSx for NetApp ONTAP**
- **FSx for OpenZFS**

(Có thể có thêm loại khác, nhưng cần biết 4 loại này cho kỳ thi.)

### 1. FSx for Windows File Server
- **Windows File Server share drive** được quản lý hoàn toàn.
- Hỗ trợ giao thức **SMB** và **Windows NTFS**.
- Tích hợp **Microsoft Active Directory** để bảo mật user; dùng **ACLs** và **user quotas**.
- ⚠️ Dù dành cho Windows, **mount được lên EC2 Linux** – cần nhớ.
- Có Windows File Server on-premises → dùng **Microsoft DFS (Distributed File System) Namespaces** để **gom các file system**, kết nối FSx với file server on-premises.
- **Hiệu năng**: tới **hàng chục GB/s**, **hàng triệu IOPS**, **hàng trăm PB** dữ liệu.
- **Storage**:
  - **SSD**: workload **nhạy độ trễ** – database, xử lý media, phân tích dữ liệu.
  - **HDD**: rẻ hơn, phổ rộng workload – **home directory**, **CMS**.
- Truy cập từ **on-premises** qua kết nối private.
- Cấu hình **Multi-AZ** cho **high availability**.
- Dữ liệu **backup hằng ngày lên S3** cho DR.

### 2. FSx for Lustre
- **Lustre** = **Linux + cluster** – **file system phân tán** cho **tính toán quy mô lớn**.
- Dùng cho **Machine Learning** và **HPC (High Performance Computing)** → **từ khóa** để chọn FSx for Lustre.
- Ứng dụng: **xử lý video**, **mô hình tài chính**, **thiết kế tự động hóa điện tử (EDA)**.
- **Quy mô khổng lồ**: tới **hàng trăm GB/s**, **hàng triệu IOPS**, **độ trễ dưới mili-giây**.
- **Storage**:
  - **SSD**: độ trễ thấp, nhiều IOPS, thao tác file **nhỏ, ngẫu nhiên** (đắt hơn).
  - **HDD**: nặng **throughput**, thao tác file **lớn, tuần tự**.
- **Tích hợp liền mạch với S3**: **đọc S3 như file system** qua FSx, và **ghi kết quả tính toán** từ FSx **ngược về S3** → có thể ra thi.
- Dùng được từ **on-premises** qua **VPN** hoặc **Direct Connect**.

**Deployment options của FSx for Lustre:**
- **Scratch File System**:
  - **Lưu trữ tạm thời**, **dữ liệu không được replicate** → server bên dưới hỏng là **mất file**.
  - Đổi lại có **burst rất cao**: **gấp 6 lần** persistent, vd. **200 MB/s mỗi TiB** throughput.
  - Use case: **xử lý ngắn hạn**, **tối ưu chi phí** (không replicate).
  - Sơ đồ: compute ở AZ1, AZ2 kết nối tới FSx scratch chỉ có **một bản dữ liệu**; có thể có **S3 bucket** làm data repository.
- **Persistent File System**:
  - **Lưu trữ dài hạn**, dữ liệu **replicate trong cùng một AZ** (không qua AZ khác).
  - Server bên dưới hỏng → file **được thay thế trong suốt trong vài phút**.
  - Use case: **xử lý dài hạn**, **lưu dữ liệu nhạy cảm**.
  - FSx for Lustre **chỉ sống trong một AZ**; ở persistent mode có **2 bản sao** dữ liệu.

### 3. FSx for NetApp ONTAP
- **NetApp ONTAP** được quản lý trên AWS.
- Tương thích giao thức **NFS, SMB, iSCSI**.
- Use case: **chuyển workload đang chạy trên ONTAP hoặc NAS** on-premises lên AWS.
- **Tương thích rất rộng**: Linux, Windows, macOS, **VMware Cloud on AWS**, **WorkSpaces**, **AppStream**, **EC2, ECS, EKS**.
- Storage **tự động co giãn** (auto-scaling).
- **Snapshots**, **replication**, **chi phí thấp**, **nén dữ liệu (compression)**, **khử trùng lặp dữ liệu (deduplication)**.
- **Point-in-time instantaneous cloning** – rất hữu ích để **test workload mới** (clone nhanh thành file system staging).

### 4. FSx for OpenZFS
- **OpenZFS** được quản lý trên AWS, **chỉ hỗ trợ NFS** (nhiều phiên bản).
- Use case: **chuyển workload đang chạy trên ZFS** lên AWS.
- Tương thích rộng: Linux, Mac, Windows…
- **Hiệu năng cao**: tới **1 triệu IOPS**, độ trễ **< 0,5 ms**.
- **Snapshots, compression, chi phí thấp** – nhưng **không có deduplication**.
- **Point-in-time instantaneous cloning** như ONTAP.

---

## 2. Bảng so sánh (rất quan trọng)

| | **Windows File Server** | **Lustre** | **NetApp ONTAP** | **OpenZFS** |
|---|---|---|---|---|
| Giao thức | **SMB**, NTFS | Lustre (POSIX) | **NFS, SMB, iSCSI** | **NFS** |
| Từ khóa | Windows, **Active Directory**, DFS | **HPC, ML**, video, tài chính, EDA | Di chuyển **ONTAP/NAS**, đa OS | Di chuyển **ZFS** |
| Đặc biệt | Mount được trên Linux, Multi-AZ, backup S3 | **Tích hợp S3**, Scratch/Persistent | **Dedup**, compression, auto-scaling, **clone** | 1M IOPS, < 0,5 ms, **clone**, ❌ dedup |
| Storage | SSD/HDD | SSD/HDD | — | — |

### Lustre: Scratch vs Persistent
| | **Scratch** | **Persistent** |
|---|---|---|
| Replication | ❌ | ✅ (cùng AZ) |
| Hiệu năng | **6×**, 200 MB/s/TiB | Thấp hơn |
| Use case | Ngắn hạn, rẻ | Dài hạn, dữ liệu nhạy cảm |

### Mẹo thi SAA
- "Windows file share, SMB, Active Directory" → **FSx for Windows**.
- "HPC / ML / đọc dữ liệu từ S3 như file system" → **FSx for Lustre**.
- "NFS + SMB + iSCSI, đa hệ điều hành, deduplication" → **FSx for NetApp ONTAP**.
- "Đang dùng ZFS" → **FSx for OpenZFS**.
