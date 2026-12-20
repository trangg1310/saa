# Bài 180 – Tổng quan AWS DataSync

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS DataSync** xuất hiện **khá nhiều trong đề thi** – đơn giản nhưng cần hiểu cốt lõi.

- Như tên gọi, dùng để **đồng bộ dữ liệu**: **di chuyển lượng lớn dữ liệu** giữa các nơi.
- Nguồn có thể là **on-premises** hoặc **cloud khác** → vào AWS, kết nối server qua **NFS, SMB, HDFS** hoặc giao thức khác → **cần một agent** chạy on-premises hoặc ở cloud kia.
- Cũng có thể chuyển dữ liệu **giữa các dịch vụ AWS** → **không cần agent**.

**Đích hỗ trợ:**
- **Amazon S3** – **mọi storage class**, **kể cả Glacier**.
- **Amazon EFS**.
- **Amazon FSx** (mọi loại).

**Lịch chạy:**
- Tác vụ replication **không liên tục** mà **theo lịch (scheduled)**: **hằng giờ, hằng ngày, hằng tuần** → có độ trễ, nhưng dữ liệu được đồng bộ theo lịch.

**Giữ quyền và metadata:**
- DataSync **giữ nguyên file permissions và metadata** → tương thích **NFS POSIX** và **SMB permissions**.
- **Rất quan trọng cho đề thi**: đây là **lựa chọn duy nhất giữ được metadata** của file khi di chuyển từ nơi này sang nơi khác.

**Hiệu năng:**
- Một DataSync agent khá mạnh: một task dùng được tới **10 Gbps**. Có thể đặt **giới hạn băng thông** nếu không muốn chiếm hết mạng.

### Sơ đồ 1 – On-premises → AWS
- On-premises có **NFS hoặc SMB server**; AWS Region có dịch vụ DataSync.
- Cài **AWS DataSync agent** on-premises, cấu hình kết nối tới server NFS/SMB.
- Agent kết nối **mã hóa** tới dịch vụ DataSync → ghi tới **S3 (mọi class)**, **EFS**, hoặc **FSx**.
- Đồng bộ **hai chiều**: on-prem → AWS, hoặc **AWS → on-prem** (vì thế gọi là DataSync). Cũng áp dụng cho **cloud khác → AWS**.

### Sơ đồ 2 – AWS → AWS
- Đồng bộ giữa các dịch vụ lưu trữ AWS: **S3 / EFS / FSx** ↔ **S3 / EFS / FSx**.
- Copy dữ liệu **và giữ metadata** – quan trọng, có thể ra thi. **Không cần agent**.

### Nhắc lại
- Đồng bộ **gần như mọi thứ**, nhưng **không liên tục** – **scheduled** (giờ/ngày/tuần).
- **Giữ metadata và file permissions**.
- Cần **agent** khi kết nối tới **NFS/SMB server**.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Chi tiết |
|---|---|
| Nguồn | On-prem / cloud khác (NFS, SMB, HDFS, S3 API…) – **cần agent**; AWS ↔ AWS – **không cần agent** |
| Đích | **S3 (mọi class, kể cả Glacier)**, **EFS**, **FSx** |
| Lịch | **Scheduled** (hourly/daily/weekly) – không realtime |
| Metadata | **Giữ permissions & metadata** (POSIX, SMB) ⭐ |
| Hiệu năng | **10 Gbps/task**, có thể giới hạn băng thông |
| Chiều | **Hai chiều** |

### Mẹo thi SAA
- "Di chuyển/đồng bộ dữ liệu NFS/SMB lên S3/EFS/FSx **theo lịch** và **giữ nguyên permissions/metadata**" → **DataSync**.
- "Sao chép EFS → EFS (khác Region) giữ metadata" → **DataSync**.
- Phân biệt: **Storage Gateway** = truy cập **liên tục** dữ liệu cloud từ on-prem; **DataSync** = **di chuyển/đồng bộ theo lịch**.
