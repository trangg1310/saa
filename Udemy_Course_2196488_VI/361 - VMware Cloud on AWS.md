# Bài 361 – VMware Cloud on AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Bối cảnh
Có data center on-prem, đôi khi dùng **VMware Cloud** để quản lý: môi trường dựa trên **vSphere** và các VM đều quản lý từ VMware Cloud.

Khách hàng có data center VMware muốn **mở rộng capacity** sang cloud, đặc biệt là AWS, nhưng **vẫn muốn quản lý mọi thứ** – cả data center lẫn cloud – bằng **phần mềm VMware Cloud**. Đó là ý tưởng của **VMware Cloud on AWS**: mở rộng toàn bộ hạ tầng VMware Cloud lên AWS, chạy **vSphere, vSAN, NSX**… (không cần biết, đây là các dịch vụ con của VMware).

### Use case
- **Mở rộng compute** hoặc **storage** từ data center lên cloud → bắt đầu **migrate workload VMware** lên AWS.
- Chạy **workload production trên nhiều data center**, chọn môi trường **private, public, hoặc hybrid cloud**.
- **Chiến lược disaster recovery**: lên cloud nhanh bằng **cùng bộ phần mềm** đã quen.
- Vì đã ở trên AWS → truy cập và dùng các dịch vụ AWS: **EC2, FSx, S3, RDS, Direct Connect, Redshift**…

Chỉ cần biết ở mức tổng quan.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
On-prem DC (vSphere, vSAN, NSX)  ◄── quản lý chung bằng VMware tools ──►  VMware Cloud on AWS (bare metal trong AWS)
                                                                            └─ truy cập native: EC2, S3, RDS, FSx, Redshift...
```

### 💡 Mẹo thi SAA
- **"Khách hàng dùng VMware, muốn mở rộng/migrate/DR lên AWS mà vẫn dùng công cụ VMware"** → **VMware Cloud on AWS**.

> 📝 Ghi chú: Sau khi Broadcom mua VMware, **AWS không còn bán lại VMware Cloud on AWS** (từ 2024; khách mua qua Broadcom). AWS hiện cũng có **Amazon Elastic VMware Service (EVS)** chạy VMware Cloud Foundation trong VPC.
