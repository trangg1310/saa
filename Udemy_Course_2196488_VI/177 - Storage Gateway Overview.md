# Bài 177 – Tổng quan AWS Storage Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Hybrid Cloud
AWS đang thúc đẩy **hybrid cloud**: một phần hạ tầng trên **AWS**, một phần **ở on-premises**. Lý do:
- Quá trình **di chuyển lên cloud dài**,
- **Yêu cầu bảo mật** hoặc **tuân thủ**,
- **Chiến lược**: chỉ dùng cloud cho workload co giãn, giữ nhiều thứ on-premises.

**S3** là công nghệ lưu trữ **độc quyền** (khác EFS là file system chuẩn NFS) → làm sao **expose dữ liệu S3 cho on-premises**? → Cầu nối là **AWS Storage Gateway**.

### Các loại storage native trên AWS
- **Block**: Amazon **EBS**, **EC2 Instance Store**.
- **File**: Amazon **EFS**, Amazon **FSx**.
- **Object**: Amazon **S3**, **Glacier**.

### Storage Gateway là gì?
**Cầu nối** giữa **dữ liệu on-premises** và **dữ liệu trên cloud**.

**Use cases:**
- **Disaster recovery** – backup dữ liệu on-premises lên cloud.
- **Backup & restore**.
- **Tiered storage**: on-premises giữ dữ liệu "nóng" (dùng thường xuyên), cloud giữ dữ liệu "lạnh".
- **On-premises cache & truy cập file độ trễ thấp**: phần lớn dữ liệu lưu trên AWS, Storage Gateway làm **cache cục bộ**.

### Các loại Storage Gateway
**1. S3 File Gateway**
- S3 bucket có thể dùng class **S3 Standard, Standard-IA, One Zone-IA, Intelligent-Tiering** – **không phải Glacier**.
- Muốn kết nối bucket tới **application server on-premises** bằng **file system mạng chuẩn**.
- File Gateway cho phép server dùng giao thức **NFS** hoặc **SMB**; phía sau, gateway **dịch** sang **request HTTPS** tới S3.
- Với server, trông như **file share thông thường**, nhưng thực chất là S3 bucket.
- Muốn **archive** → **lifecycle policy** chuyển object sang **Glacier**.
- **Dữ liệu dùng gần đây nhất được cache** trong File Gateway để truy cập nhanh (không phải cả bucket).
- Cần **IAM role** cho mỗi File Gateway để truy cập bucket.
- Dùng **SMB** → tích hợp **Active Directory** để **xác thực user**.

**2. Volume Gateway**
- **Block storage** qua giao thức **iSCSI**, **backed by S3**.
- Volume được backup bằng **EBS snapshots** → giúp **khôi phục volume on-premises** khi cần.
- Hai loại:
  - **Cached volumes**: truy cập **độ trễ thấp** tới dữ liệu volume **gần đây nhất** (dữ liệu chính ở S3).
  - **Stored volumes**: **toàn bộ dataset ở on-premises**, **backup định kỳ** lên S3.
- Mục tiêu: **backup volume** của server on-premises.

**3. Tape Gateway**
- Một số công ty có hệ thống **backup bằng băng từ vật lý (tape)**.
- Tape Gateway: cùng quy trình nhưng tape được backup **lên cloud** → **Virtual Tape Library (VTL)** backed by **S3 và Glacier**.
- Backup dữ liệu bằng quy trình **tape-based** sẵn có, giao diện **iSCSI**; tương thích các **phần mềm backup hàng đầu**.

### Gateway phải chạy ở đâu?
Gateway phải **cài và chạy trong data center** của công ty (dạng **VM**).

### Tóm tắt kiến trúc
- On-premises: deploy **Storage Gateway VM** → **Storage Gateway service** → AWS.
- **File share** (NFS/SMB) cho nhóm user → **S3 File Gateway** (có cache cục bộ) → **S3** (mọi class trừ Glacier/Deep Archive; dùng lifecycle để sang Glacier).
- **Application server** mount volume qua **iSCSI** → **Volume Gateway** → **S3** → có thể chuyển thành **EBS volume** để khôi phục trên AWS.
- **Backup application** qua **iSCSI VTL** → **Tape Gateway** → **S3 (tape library)** → chuyển tape sang **Glacier/Deep Archive** (tape archive).

---

## 2. Tóm tắt kiến thức

| Loại | Giao thức | Backend | Use case |
|---|---|---|---|
| **S3 File Gateway** | **NFS / SMB** | S3 (Standard, IA, One Zone-IA, Intelligent) | File share on-prem trên S3, **cache** dữ liệu gần đây, SMB + AD |
| **Volume Gateway – Cached** | **iSCSI** | S3 (+ EBS snapshots) | Dữ liệu chính trên S3, cache cục bộ |
| **Volume Gateway – Stored** | **iSCSI** | S3 (+ EBS snapshots) | Toàn bộ dữ liệu on-prem, backup async lên S3 |
| **Tape Gateway** | **iSCSI VTL** | S3 + **Glacier/Deep Archive** | Thay **tape vật lý** bằng virtual tape |

### Mẹo thi SAA
- "On-prem truy cập S3 qua NFS/SMB" → **S3 File Gateway**.
- "Backup volume iSCSI on-prem, khôi phục thành EBS" → **Volume Gateway**.
- "Thay thế hệ thống backup tape" → **Tape Gateway**.
- "Cache dữ liệu S3 thường dùng tại on-prem, độ trễ thấp" → **File Gateway** / **Volume Gateway Cached**.
