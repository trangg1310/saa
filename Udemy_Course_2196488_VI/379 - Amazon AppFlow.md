# Bài 379 – Amazon AppFlow

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon AppFlow** là dịch vụ **tích hợp fully managed**, cho phép **chuyển dữ liệu giữa các ứng dụng SaaS và AWS**. Viết các tích hợp này khá khó; với AppFlow thì rất dễ.

- **Nguồn**: **Salesforce, SAP, Zendesk, Slack, ServiceNow**… – **Salesforce** có thể xuất hiện trong đề.
- **Đích**: **Amazon S3, Amazon Redshift**, hoặc đích ngoài AWS như **Snowflake** và **Salesforce**.
- Chạy tích hợp **theo lịch**, **khi có sự kiện**, hoặc **on-demand**.
- **Biến đổi dữ liệu** ngay trong AppFlow: **lọc (filtering)**, **kiểm tra (validation)**.
- Dữ liệu được **mã hóa khi đi qua Internet công cộng**, hoặc chuyển **riêng tư** bằng **PrivateLink**.

Ý tưởng: không tốn thời gian viết tích hợp, chỉ cần dùng ngay các API và có dữ liệu trong account của mình.

---

## 2. Phân tích & tóm tắt kiến thức

### Luồng
```text
SaaS (Salesforce, SAP, Zendesk, Slack, ServiceNow...)
   │ trigger: schedule | event | on-demand
   ▼
AppFlow (filter, validate, map, mask) ── mã hóa / PrivateLink
   ▼
S3 | Redshift | Snowflake | Salesforce ...
```

### 💡 Mẹo thi SAA
- **"Đưa dữ liệu Salesforce vào S3/Redshift định kỳ, không viết code"** → **Amazon AppFlow**.
