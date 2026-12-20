# Bài 181 – So sánh tất cả lựa chọn lưu trữ trên AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

AWS có rất nhiều lựa chọn lưu trữ với use case khác nhau. Bài tóm tắt lại những gì đã học và khác biệt giữa chúng:

- **Amazon S3**: **Object Storage**, có API riêng, rất tốt cho mọi thứ liên quan tới AWS.
- **S3 Glacier**: **archive** object.
- **EBS volumes**: gắn vào **một EC2 tại một thời điểm**; có **Multi-Attach** cho **io1/io2**; nhiều loại volume (**gp3, io2**…).
- **EC2 Instance Store**: **lưu trữ vật lý** cho EC2, **IOPS rất cao** – không phải lưu trữ mạng.
- **Amazon EFS**: **Network File System** cho **Linux**, mount qua **nhiều AZ**, **POSIX**.
- **Amazon FSx for Windows**: **Windows Server file system**.
- **Amazon FSx for Lustre**: file system Linux cho **High Performance Computing**, tương thích **Lustre client**.
- **Amazon FSx for NetApp ONTAP**: network file system **tương thích hệ điều hành rất cao**.
- **Amazon FSx for OpenZFS**: **ZFS** được quản lý.

**Cầu nối on-premises ↔ AWS:**
- **Storage Gateway**:
  - **S3 File Gateway** (và FSx File Gateway): đồng bộ file giữa on-prem và **S3** (hoặc FSx).
  - **Volume Gateway**: mount volume trên server on-prem, **backup lên cloud**.
  - **Tape Gateway**: backup dạng **tape**.
- **AWS Transfer Family**: giao diện **FTP, FTPS, SFTP** trên **S3 hoặc EFS**.
- **AWS DataSync**: đồng bộ dữ liệu **theo lịch** từ on-prem → AWS, hoặc **AWS → AWS**.
- **Snow Family** (Snowcone, Snowball, Snowmobile): khi **không đủ năng lực mạng**, di chuyển **lượng lớn dữ liệu vật lý**. **Snowcone** có **sẵn DataSync agent**.

**Database** cũng là nơi lưu dữ liệu, nhưng dành cho workload đặc thù cần **indexing và querying** – sẽ có section riêng.

Vai trò của Solutions Architect: hiểu khác biệt giữa mọi loại lưu trữ và **chọn đúng cho kiến trúc**.

---

## 2. Bảng tổng hợp lưu trữ (ôn thi)

| Dịch vụ | Loại | Dùng khi |
|---|---|---|
| **S3** | Object | Lưu trữ đa dụng, website tĩnh, data lake |
| **S3 Glacier** | Object (archive) | Lưu trữ lâu dài, rẻ |
| **EBS** | Block (network) | Gắn 1 EC2 (io1/io2 Multi-Attach), DB, boot volume |
| **Instance Store** | Block (vật lý) | IOPS cực cao, dữ liệu tạm |
| **EFS** | File (NFS) | **Linux**, chia sẻ nhiều EC2 **nhiều AZ**, POSIX |
| **FSx for Windows** | File (SMB) | **Windows**, Active Directory |
| **FSx for Lustre** | File | **HPC, ML**, tích hợp S3 |
| **FSx for NetApp ONTAP** | File (NFS/SMB/iSCSI) | Tương thích OS rộng, dedup |
| **FSx for OpenZFS** | File (NFS) | Workload ZFS |
| **Storage Gateway** | Hybrid | File (NFS/SMB→S3), Volume (iSCSI), Tape (VTL) |
| **Transfer Family** | Giao thức | **FTP/FTPS/SFTP** → S3/EFS |
| **DataSync** | Di chuyển dữ liệu | Đồng bộ **theo lịch**, **giữ metadata** |
| **Snow Family** | Thiết bị vật lý | Dữ liệu lớn, mạng yếu, edge computing |

### Sơ đồ chọn nhanh
- Cần **object storage** → S3 (archive → Glacier).
- Cần **block storage** cho 1 EC2 → EBS (cực nhanh, tạm thời → Instance Store).
- Cần **file share**: Linux → **EFS**; Windows → **FSx Windows**; HPC → **FSx Lustre**; ONTAP/ZFS → **FSx ONTAP/OpenZFS**.
- **Hybrid** truy cập liên tục → **Storage Gateway**; di chuyển theo lịch → **DataSync**; **offline** → **Snowball**; **SFTP** → **Transfer Family**.
