# Bài 384 – AWS Trusted Advisor (Tổng quan + Thực hành)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Trusted Advisor** – **không cần cài đặt gì**. Dịch vụ cho bạn **đánh giá tổng quan account**, kiểm tra một số thứ và đưa ra lời khuyên. Ví dụ:
- Có **EBS snapshot công khai** không?
- Có **RDS snapshot công khai** không?
- Có đang **dùng root account** không?

### 6 nhóm kiểm tra
**Cost optimization**, **Performance**, **Security**, **Fault tolerance**, **Service limits**, **Operational excellence**.

### Core checks vs Full checks
- **Core checks**: bộ kiểm tra cơ bản.
- **Full checks**: cần gói hỗ trợ **Business** hoặc **Enterprise**.
- Với gói Business/Enterprise còn có **truy cập lập trình** Trusted Advisor qua **AWS Support API**.

### Demo
- **Recommendations**: 0 action recommended, **2 investigation** recommended – cả hai về **security**:
  - Một **bucket** cho phép **truy cập toàn cầu** → cần kiểm tra có đúng ý không.
  - **29/60 security group rule** cho phép **truy cập không giới hạn** tới một port cụ thể → nên xem lại; có thể cố ý, có thể là vấn đề.
- Liền bị nhắc **nâng cấp gói hỗ trợ** để có mọi check:
  - **Cost optimization**: không có check nào – phải trả tiền mới tối ưu chi phí được.
  - **Performance, Fault tolerance, Operational excellence**: không có gì.
  - Chỉ có **Security**: core checks – **Bucket Permissions**, **Security Group ports**, **EBS Public Snapshot**, **RDS Public Snapshot**… Các check bảo mật nâng cao hơn lại cần nâng cấp gói.
- **Service limits**: xem trực tiếp trong Trusted Advisor – Auto Scaling group, CloudFormation stack, DynamoDB read/write capacity…

Trusted Advisor không thú vị lắm khi không trả tiền gói hỗ trợ, nhưng ít nhất bạn biết cách dùng để trả lời câu hỏi trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Trusted Advisor trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Cài đặt | **Không cần** |
| 6 nhóm | Cost optimization, Performance, **Security**, Fault tolerance, **Service limits**, Operational excellence |
| Basic / Developer support | **Core checks**: một số check Security + **Service limits** |
| **Business / Enterprise** support | **Full checks** + **AWS Support API** (truy cập lập trình) |

### Ví dụ core checks
```text
- S3 Bucket Permissions (bucket public)
- Security Groups – Specific Ports Unrestricted (0.0.0.0/0)
- EBS Public Snapshots, RDS Public Snapshots
- IAM Use, MFA on Root Account
- Service Limits
```

### Trusted Advisor vs Well-Architected Tool

| | **Trusted Advisor** | **Well-Architected Tool** |
|---|---|---|
| Cách làm | **Tự động quét account** | **Bảng câu hỏi** về workload |
| Phạm vi | Tài nguyên thực tế (SG mở, snapshot public, limit…) | Thiết kế & quy trình theo 6 trụ cột |

### 💡 Mẹo thi SAA
- **"Kiểm tra tự động account: SG mở 0.0.0.0/0, snapshot public, sắp chạm service limit"** → **Trusted Advisor**.
- **"Toàn bộ check / truy cập qua API"** → cần **Business hoặc Enterprise Support**.
