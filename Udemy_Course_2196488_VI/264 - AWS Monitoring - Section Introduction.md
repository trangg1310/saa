# Bài 264 – Giới thiệu section AWS Monitoring

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ứng dụng của ta đã lên cloud và đang chạy. Rồi **2 giờ sáng** sếp gọi: "Ứng dụng không chạy nữa. Chuyện gì xảy ra vậy?" Ta đã deploy ứng dụng nhưng **quên bật giám sát (monitoring)**.

Monitoring **cực kỳ quan trọng**, đảm bảo ứng dụng chạy đúng: bạn thấy được chuyện gì xảy ra qua **log**, **metric**, **tracing**, và **audit** – ai đã làm gì trong hạ tầng AWS.

Section này rất quan trọng vì, với tư cách developer, tôi **chưa bao giờ deploy ứng dụng lên AWS mà không bật một dạng monitoring nào đó**. Bắt đầu thôi!

---

## 2. Phân tích & tóm tắt kiến thức

### Các trụ cột giám sát trên AWS

| Trụ cột | Dịch vụ |
|---|---|
| **Metrics** | CloudWatch Metrics |
| **Logs** | CloudWatch Logs |
| **Alarms / Events** | CloudWatch Alarms, **EventBridge** |
| **Tracing** | AWS X-Ray |
| **Audit API** | **CloudTrail** |
| **Cấu hình & tuân thủ** | **AWS Config** |

### Nội dung section (bài 265–281)
CloudWatch Metrics → Logs → Agent → Alarms → Network Synthetic Monitor → EventBridge → CloudWatch Insights → CloudTrail → Config → **So sánh CloudWatch / CloudTrail / Config**.
