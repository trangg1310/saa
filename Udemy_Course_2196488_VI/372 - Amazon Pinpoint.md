# Bài 372 – Amazon Pinpoint

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon Pinpoint** là dịch vụ **truyền thông marketing hai chiều** (inbound và outbound) có khả năng scale.

- Gửi **email, SMS, push notification, voice** và **in-app messaging**.
- Use case chính: **SMS** – khách hàng nhận SMS gửi từ Pinpoint.
- **Phân khúc (segment)** và **cá nhân hóa** tin nhắn với nội dung phù hợp cho từng khách hàng – tạo nhóm, segment…
- **Nhận được phản hồi**.
- Scale tới **hàng tỷ tin nhắn mỗi ngày**.

**Use case:** chạy **chiến dịch** gửi email marketing hàng loạt, hoặc gửi **SMS giao dịch**.

Mọi sự kiện như gửi thành công, đã giao, phản hồi… được gửi tới **SNS, Kinesis Data Firehose, CloudWatch Logs** → dễ xây tự động hóa trên Pinpoint.

### Pinpoint khác SNS/SES thế nào?
Có phần chồng lấn:
- Với **SNS hoặc SES**: phải **tự quản lý đối tượng nhận, nội dung, lịch gửi** của **từng tin nhắn** – trách nhiệm của **ứng dụng**. Nhiều việc, có thể khó scale.
- Với **Pinpoint**: tạo **message template**, **lịch gửi**, **segment nhắm mục tiêu cao**, và **chiến dịch hoàn chỉnh** – tất cả **do Pinpoint quản lý**.

→ Xem Pinpoint là **bước tiến hóa tiếp theo của SNS và SES** khi cần dịch vụ truyền thông marketing đầy đủ.

---

## 2. Phân tích & tóm tắt kiến thức

### SNS vs SES vs Pinpoint

| | **SNS** | **SES** | **Pinpoint** |
|---|---|---|---|
| Kênh | Pub/sub, SMS, email, push | **Email** | **Email, SMS, push, voice, in-app** |
| Segment, campaign, template | ❌ (app tự làm) | Template email | ✅ **managed** |
| Hai chiều | ❌ | ✅ email | ✅ (SMS reply) |
| Sự kiện | – | – | → SNS, Firehose, CloudWatch Logs |

### 💡 Mẹo thi SAA
- **"Chiến dịch marketing đa kênh, phân khúc khách hàng, nhận SMS trả lời"** → **Pinpoint**.

> 📝 Ghi chú: AWS đã thông báo **kết thúc hỗ trợ các tính năng engagement của Amazon Pinpoint (segments, campaigns, journeys…) vào 30/10/2026**. Gửi SMS/voice/push chuyển sang **AWS End User Messaging**, email dùng **SES**, chiến dịch đa kênh hướng sang **Amazon Connect** (outbound campaigns). Đề thi có thể vẫn còn câu về Pinpoint, nhưng thực tế không nên dùng cho dự án mới.
