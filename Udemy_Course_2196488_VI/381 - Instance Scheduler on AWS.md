# Bài 381 – Instance Scheduler on AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Instance Scheduler on AWS** hơi lạ: **không phải dịch vụ**, mà là một **AWS Solution** được **triển khai bằng CloudFormation**.

### Ý tưởng
- Kiến trúc khá đầy đủ và phức tạp, nhưng: triển khai bằng CloudFormation → account có khả năng **tự động bật và tắt** dịch vụ AWS để **giảm chi phí, có thể tới 70%**.
- Use case: **tắt EC2 của công ty ngoài giờ làm việc**.
- Hỗ trợ **EC2 instance**, **EC2 Auto Scaling group**, **RDS instance**.
- Mọi **lịch (schedule)** được quản lý trong **bảng DynamoDB**.
- Cách hoạt động: một **Lambda** đọc lịch trong DynamoDB rồi kích hoạt các **Lambda khác** để **dừng hoặc khởi động** instance cần thiết.
- Giải pháp hoàn chỉnh, hỗ trợ tài nguyên **cross-account** và **cross-region**, **sẵn sàng production**. Đề có thể hỏi **ý tưởng** của giải pháp này.

### Xem cách triển khai
Tìm "Instance Scheduler AWS" → trang solution: *stop and start EC2 and RDS instances to manage cost*. Có lợi ích, phiên bản, **implementation guide** (tải được), **source code**, **CloudFormation template**, **developer guide**, **operator guide**, và sơ đồ kiến trúc 7 bước. Dùng chi tiết nằm ngoài phạm vi khóa học.

**Launch solution** → mở thẳng **CloudFormation**, tự điền template và S3 URL → Next → tên stack **InstanceScheduler** (không có dấu cách). Các tham số:
- **Tag key**: `Schedule`;
- **Tần suất**: mỗi **5 phút** kiểm tra có cần tắt gì không;
- **Default time zone**;
- **Enable scheduling**: yes/no;
- **Dịch vụ**: bật lập lịch cho **EC2**, **RDS**, **RDS cluster**, **Neptune**, **DocumentDB**, **Auto Scaling** – có thể thêm dịch vụ theo thời gian, nhưng chính là **EC2 và RDS (instance + cluster)**;
- **Tagging**: khi instance được bật/tắt, **tự thêm tag** mô tả hành động của Instance Scheduler, ngày, múi giờ;
- Tùy chọn riêng: có **snapshot RDS khi stop** không, cấu hình ASG, monitoring…

Next → xác nhận → tạo stack.

### Kết quả
Tab **Resources**: rất nhiều tài nguyên. Quan trọng là **DynamoDB**: ba bảng, quan trọng nhất là **bảng config** – nơi **đặt lịch**. Item gồm **name, begin time, end time, description**… Ví dụ: **giờ hành chính**, **ngày trong tuần**, **ngày làm việc**, **thứ Hai đầu tiên mỗi quý**.

Trong **Lambda console**: một loạt Lambda function làm toàn bộ việc lập lịch. Không cần đi sâu kiến trúc, chỉ cần hiểu ý tưởng. Xóa stack là xong.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
CloudFormation stack (AWS Solution)
 ├─ DynamoDB config table: schedules & periods (office-hours, weekdays...)
 ├─ EventBridge rule (mỗi 5 phút) ─► Lambda orchestrator
 │                                     └─► Lambda scheduler ─► Stop/Start EC2, ASG, RDS (theo tag Schedule=...)
 └─ Hỗ trợ cross-account, cross-region
```

### Ví dụ gắn tag
```text
EC2 instance tag:  Schedule = office-hours
Period "office-hours": begintime 09:00, endtime 18:00, weekdays mon-fri, timezone Asia/Ho_Chi_Minh
→ Tắt 18:00, bật 09:00 ngày làm việc
```

### Ước tính tiết kiệm
```text
Chạy 24/7: 168 giờ/tuần
Giờ hành chính 9h × 5 ngày = 45 giờ/tuần
Tiết kiệm ≈ (168 − 45)/168 ≈ 73% chi phí compute
```

### 💡 Mẹo thi SAA
- **"Tự động tắt EC2/RDS ngoài giờ làm việc để giảm chi phí"** → **Instance Scheduler on AWS** (giải pháp dựng bằng CloudFormation, lịch trong DynamoDB, Lambda thực thi).
- Lựa chọn đơn giản hơn: **EventBridge Scheduler + Lambda/SSM Automation** để stop/start.
