# Bài 352 – AWS Elastic Disaster Recovery (DRS)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Elastic Disaster Recovery (DRS)** trước đây tên là **CloudEndure Disaster Recovery** – được AWS mua lại rồi đổi tên thành dịch vụ AWS chính thức.

DRS cho phép **phục hồi nhanh và dễ dàng** các **server vật lý, ảo và trên cloud** **vào AWS** – để làm disaster recovery.

### Use case
- Bảo vệ **database quan trọng nhất**: Oracle, MySQL, SQL Server;
- Ứng dụng doanh nghiệp như **SAP**;
- Bảo vệ dữ liệu khi bị **tấn công ransomware**.

### Cách hoạt động
- **Replication liên tục ở cấp block** (continuous block-level replication) các server từ data center công ty lên cloud bằng DRS.
- Hệ điều hành, ứng dụng, database… đều ghi xuống đĩa. Nhờ **AWS Replication Agent** cài ở data center, các đĩa được **replicate liên tục** vào **môi trường staging** trên AWS, dùng **EC2 và EBS chi phí thấp**.
- Khi thảm họa xảy ra: **failover trong vài phút** từ staging sang **production** bằng cách tạo **EC2 lớn hơn, EBS tốt hơn** → đã thực hiện xong DR.
- Khi data center (hoặc nơi khác) hoạt động lại: thực hiện **failback** – hệ thống quay về data center, vận hành bình thường.

---

## 2. Phân tích & tóm tắt kiến thức

### Luồng DRS
```text
On-prem servers (agent) ══ block-level replication liên tục ══► Staging area (EC2 nhỏ + EBS rẻ)
                                                                     │ Disaster
                                                                     ▼ (vài phút)
                                                          Recovery instances (EC2/EBS production)
                                                                     │ DC phục hồi
                                                                     ▼
                                                               Failback về on-prem
```

### DRS trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Tên cũ | **CloudEndure Disaster Recovery** |
| Nguồn | Server **vật lý, ảo, cloud** (kể cả region AWS khác) |
| Cơ chế | **Agent**, replication **block-level liên tục** |
| Staging | EC2 + EBS chi phí thấp |
| RPO / RTO | **Giây** / **phút** |
| Đặc biệt | **Failover** và **failback** |

### DRS vs MGN (bài 359)

| | **DRS** | **MGN** |
|---|---|---|
| Mục đích | **Disaster recovery** (liên tục, failback) | **Migration** (lift-and-shift, một lần) |
| Tên cũ | CloudEndure DR | CloudEndure Migration |

### 💡 Mẹo thi SAA
- **"DR cho server on-prem lên AWS, RPO giây, RTO phút, chi phí thấp, có failback"** → **Elastic Disaster Recovery (DRS)**.
