# Bài 310 – Amazon GuardDuty

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon GuardDuty** – **phát hiện mối đe dọa thông minh** để bảo vệ AWS account.

### Cách hoạt động
- Dùng **thuật toán machine learning**, **phát hiện bất thường (anomaly detection)** và **dữ liệu bên thứ ba** để tìm mối đe dọa.
- **Bật bằng một click**, **dùng thử 30 ngày**, **không cần cài phần mềm**.

### Dữ liệu đầu vào
- **CloudTrail event logs**: tìm **API call bất thường**, **triển khai trái phép**:
  - **Management events**: ví dụ tạo VPC subnet…;
  - **S3 data events**: GetObject, ListObjects, DeleteObject…
- **VPC Flow Logs**: **traffic Internet bất thường**, **IP bất thường**.
- **DNS logs**: EC2 gửi **dữ liệu mã hóa trong truy vấn DNS** → nghĩa là instance **bị xâm nhập**.
- **Tính năng tùy chọn**: **EKS audit logs**, **RDS & Aurora login events**, **EBS**, **Lambda**, **S3 data events**…

### Thông báo
Thiết lập **EventBridge rule** để tự động được báo khi có **finding**; rule nhắm tới bất kỳ đích nào EventBridge hỗ trợ: **Lambda**, **SNS topic**…

**Có thể ra đề:** GuardDuty rất tốt để **chống tấn công cryptocurrency** – có **finding chuyên biệt** cho việc này.

### Tóm tắt
- Đầu vào **luôn có**: **VPC Flow Logs, CloudTrail logs, DNS logs**.
- **Tùy chọn**: S3 logs, EBS volumes, Lambda network activity, RDS & Aurora login activity, EKS logs và runtime monitoring… (và thêm theo thời gian).
- Từ đó GuardDuty sinh **findings** → tạo **sự kiện EventBridge** → rule kích hoạt **tự động hóa** (Lambda) hoặc **thông báo** (SNS).

---

## 2. Phân tích & tóm tắt kiến thức

### GuardDuty trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **Phát hiện mối đe dọa** (ML, anomaly detection, threat intel) |
| Bật | **1 click**, dùng thử 30 ngày, **không agent** (với nguồn cơ bản) |
| Nguồn cơ bản | **CloudTrail** (management events), **VPC Flow Logs**, **DNS logs** |
| Nguồn tùy chọn | S3 data events, **EKS** audit & runtime, **RDS/Aurora login**, **EBS** (malware scan), **Lambda** network |
| Đầu ra | **Findings** → **EventBridge** → Lambda / SNS |
| Nổi bật | Finding chuyên biệt cho **crypto mining** |

### Luồng
```text
CloudTrail + VPC Flow Logs + DNS logs (+ optional) ─► GuardDuty (ML) ─► Findings ─► EventBridge ─► Lambda / SNS
```

### 💡 Mẹo thi SAA
- **"Phát hiện hoạt động độc hại / account bị xâm nhập / đào tiền ảo"** → **GuardDuty**.
- GuardDuty **phát hiện**, không chặn – muốn phản ứng tự động → **EventBridge + Lambda**.
