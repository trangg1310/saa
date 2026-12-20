# Bài 281 – So sánh CloudTrail vs CloudWatch vs Config

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một câu hỏi **rất phổ biến** trong đề là **phân biệt CloudWatch, CloudTrail và Config**. Nhờ các bài thực hành, hy vọng bạn đã thấy rõ khác biệt – khá hiển nhiên theo tôi – nhưng đi qua một ví dụ vẫn tốt.

### Từng dịch vụ
- **CloudWatch**: **metric hiệu năng** (CPU, network…) và **dashboard**; **sự kiện và cảnh báo**; công cụ **gom và phân tích log**.
- **CloudTrail**: **ghi lại API call** trong account **bởi mọi người và mọi thứ**; định nghĩa **trail** cho tài nguyên cụ thể (vd chỉ EC2); là **dịch vụ global**.
- **Config**: **ghi thay đổi cấu hình** và **đánh giá cấu hình tài nguyên theo rule tuân thủ**; có **timeline thay đổi và compliance** với UI đẹp.

### Ví dụ: Elastic Load Balancer
**CloudWatch:**
- Giám sát **số kết nối đến**;
- Trực quan hóa **mã lỗi (error code)** theo **phần trăm** theo thời gian;
- **Dashboard** để nắm hiệu năng load balancer – thậm chí dashboard **toàn cầu** nếu có nhiều load balancer cho ứng dụng toàn cầu.

**Config:**
- Theo dõi **rule security group** của load balancer, đảm bảo không ai làm gì mờ ám;
- Theo dõi **thay đổi cấu hình** của load balancer, ví dụ ai đó sửa **SSL certificate**;
- **Rule tuân thủ**: luôn phải có **SSL certificate** gắn vào load balancer; **không cho phép traffic không mã hóa** vào load balancer.

**CloudTrail:**
- Theo dõi **ai đã thay đổi** load balancer qua **API call**: nếu ai đó đổi rule security group, đổi hoặc gỡ SSL certificate… thì CloudTrail cho biết **ai** đã làm.

Các công cụ này **bổ sung cho nhau**. Hiểu cách chúng được dùng cho một load balancer (ví dụ rất tốt) thì bạn sẽ xử lý tốt mọi câu hỏi trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng so sánh (học thuộc)

| | **CloudWatch** | **CloudTrail** | **Config** |
|---|---|---|---|
| Câu hỏi trả lời | **"Hệ thống đang chạy thế nào?"** | **"Ai đã làm gì, khi nào?"** | **"Tài nguyên cấu hình ra sao, có tuân thủ không?"** |
| Dữ liệu | **Metric, log, alarm, event** | **API calls** | **Cấu hình & lịch sử thay đổi** |
| Tính năng chính | Dashboard, alarm, Logs Insights | Trail, Event history 90 ngày, Insights | Rules, compliance timeline, remediation |
| Phạm vi | Region | **Global** (trail đa region) | Region (+ aggregator) |

### Ví dụ ELB

| Dịch vụ | Dùng cho ELB |
|---|---|
| **CloudWatch** | Số kết nối, % lỗi 4xx/5xx, latency, dashboard |
| **Config** | Theo dõi SG & SSL cert; rule "phải có SSL", "không cho HTTP" |
| **CloudTrail** | **Ai** đã sửa SG / gỡ SSL cert |

### Mẹo nhớ
```text
CloudWatch  → Performance  (metrics/logs/alarms)
CloudTrail  → Who did what (API audit)
Config      → What changed & is it compliant (configuration)
```

### 💡 Mẹo thi SAA
- **"CPU cao, latency, lỗi, dashboard"** → **CloudWatch**.
- **"Ai đã xóa/sửa tài nguyên"** → **CloudTrail**.
- **"Tài nguyên có tuân thủ quy định không / lịch sử cấu hình"** → **Config**.
