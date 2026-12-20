# Bài 279 – Tổng quan AWS Config

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem **AWS Config** – dịch vụ giúp **audit** và **ghi nhận mức tuân thủ (compliance)** của tài nguyên AWS dựa trên **rule** bạn đặt. Cũng **ghi lại cấu hình và thay đổi** theo thời gian để nhanh chóng **rollback** và biết chuyện gì đã xảy ra trong hạ tầng.

### Câu hỏi Config trả lời được
- Có **SSH không bị giới hạn** trong security group không?
- Bucket có **truy cập public** không?
- Cấu hình **ALB** có thay đổi theo thời gian không?

Dựa trên việc rule tuân thủ hay không, nhận **cảnh báo / thông báo SNS** khi có thay đổi.

### Đặc điểm
- Config là dịch vụ **theo region** → cấu hình cho mọi region nếu cần; có thể **gom (aggregate)** dữ liệu **qua nhiều region và account** về một chỗ.
- Lưu cấu hình mọi tài nguyên vào **S3** để phân tích sau, ví dụ bằng **Athena**.

### Config Rules
- **AWS managed rules**: hơn **75 rule** dựng sẵn.
- **Custom rules**: tự định nghĩa bằng **Lambda function**. Ví dụ: mỗi EBS disk có phải **gp2**? Mỗi EC2 trong account dev có phải **t2.micro**?
- Rule được đánh giá **khi cấu hình thay đổi** (ví dụ EBS có cấu hình mới → đánh giá loại EBS), hoặc **định kỳ** (ví dụ mỗi 2 giờ kiểm tra mọi EBS là gp2).
- **Config Rules chỉ để tuân thủ**, **không ngăn hành động** – không deny gì cả, **không thay thế** cơ chế bảo mật như **IAM**. Nhưng cho bạn **cái nhìn tổng quan** về cấu hình và mức tuân thủ.

### Giá
**Không có free tier**, có thể **đắt rất nhanh**: khoảng **$0.003 cho mỗi configuration item** ghi nhận mỗi region, và **$0.001 cho mỗi lần đánh giá rule** mỗi region.

### Xem tài nguyên
- Xem **compliance của tài nguyên theo thời gian** (ví dụ security group từng non-compliant).
- Xem **cấu hình theo thời gian**: khi nào đổi, ai đổi…
- **Liên kết với CloudTrail** để xem API call trên tài nguyên → bức tranh đầy đủ.

### Remediation (khắc phục)
Dù **không chặn** được hành động, có thể **khắc phục** tài nguyên non-compliant bằng **SSM Automation Documents**.
- Ví dụ: giám sát **IAM access key hết hạn** (cũ hơn 90 ngày) → đánh dấu **non-compliant**. Khi non-compliant → kích hoạt **remediation action**, ví dụ SSM document **AWSConfigRemediation-RevokeUnusedIAMUserCredentials** → **vô hiệu hóa access key**.
- Dùng **AWS-managed document** hoặc **tự tạo** automation document; muốn viết script tùy ý thì tạo document **gọi Lambda function**.
- Remediation có **retry**: nếu sau auto-remediation tài nguyên vẫn non-compliant, có thể thử lại, ví dụ **tới 5 lần**.

### Notifications
- Dùng **EventBridge** để thông báo khi tài nguyên **non-compliant** (ví dụ security group thành non-compliant → sự kiện EventBridge → đích tùy ý).
- Hoặc gửi **mọi thay đổi cấu hình và thông báo compliance** tới **SNS** từ Config. Muốn lọc chỉ một số sự kiện → **SNS filtering**, gửi tới **email admin**, **Slack**…

---

## 2. Phân tích & tóm tắt kiến thức

### Config trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Mục đích | **Ghi cấu hình** + **đánh giá compliance** theo rule |
| Phạm vi | **Theo region**; **Aggregator** gom đa region/đa account |
| Rules | **75+ managed**, **custom (Lambda)** |
| Trigger | **Configuration change** hoặc **Periodic** |
| Ngăn chặn? | ❌ **Không** (chỉ phát hiện) |
| Remediation | **SSM Automation Documents** (managed/custom, có thể gọi Lambda), **auto-retry** |
| Thông báo | **EventBridge**, **SNS** |
| Lưu trữ | **S3** (+ Athena) |
| Giá | Theo **configuration item** + **rule evaluation** |

### Luồng remediation
```text
Tài nguyên thay đổi ─► Config Rule đánh giá ─► NON_COMPLIANT
                                               ├─► Remediation: SSM Automation (vd RevokeUnusedIAMUserCredentials), retry ≤ 5
                                               └─► EventBridge / SNS ─► Email, Slack, Lambda
```

### 💡 Mẹo thi SAA
- **"Kiểm tra liên tục tài nguyên có tuân thủ quy tắc (SSH mở, bucket public, EBS mã hóa...)"** → **AWS Config Rules**.
- **"Tự động sửa tài nguyên sai cấu hình"** → **Config + SSM Automation remediation**.
- **"Xem lịch sử cấu hình của một tài nguyên"** → **Config**.
- Config **không chặn** hành động; muốn chặn → **IAM / SCP**.
