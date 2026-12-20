# Bài 371 – Amazon SES (Simple Email Service)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon SES – Simple Email Service** là dịch vụ **fully managed** để **gửi email an toàn, toàn cầu, ở quy mô lớn**.

- Ứng dụng dùng **SES API** hoặc **SMTP server**, rồi SES **gửi email hàng loạt** tới người dùng.
- Hỗ trợ email **outbound và inbound** → **nhận được phản hồi**.
- **Reputation dashboard**: email có được mở không, **performance insights**, **phản hồi anti-spam** (người nhận đánh dấu spam hay không).
- **Thống kê email**: số gửi thành công, **bounce**, kết quả **feedback loop**, email có được mở không.
- Hỗ trợ chuẩn bảo mật gửi email hiện nay: **DKIM** và **SPF**.
- **Triển khai linh hoạt**: **IP dùng chung**, **IP riêng (dedicated)**, hoặc **IP của khách hàng** – để gửi email từ một IP cụ thể.
- API truy cập qua **console**, **AWS API**, hoặc giao thức **SMTP**.

**Use case:** **email giao dịch (transactional)**, **email marketing**, **email số lượng lớn (bulk)**.

---

## 2. Phân tích & tóm tắt kiến thức

### SES trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Giao diện | **SES API** / **SMTP** |
| Hướng | **Outbound + inbound** |
| Bảo mật | **DKIM, SPF** (và DMARC) |
| IP | Shared / **Dedicated** / BYOIP |
| Giám sát | Reputation dashboard, bounce, complaint, open |
| Use case | Transactional, marketing, bulk |

### SNS vs SES

| | **SNS** | **SES** |
|---|---|---|
| Mục đích | Pub/sub thông báo (email đơn giản, SMS, push, SQS, Lambda) | **Email chuyên nghiệp** quy mô lớn |
| Nội dung email | Văn bản thô | **HTML**, template, tùy biến đầy đủ |

### 💡 Mẹo thi SAA
- **"Ứng dụng gửi email xác nhận đơn hàng/marketing hàng loạt"** → **Amazon SES**.
