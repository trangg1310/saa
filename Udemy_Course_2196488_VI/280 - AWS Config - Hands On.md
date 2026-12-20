# Bài 280 – AWS Config: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào dịch vụ **Config** và **Get started**.

### Thiết lập
- **Ghi lại mọi tài nguyên được hỗ trợ trong region** (hoặc chỉ một số **resource type** cụ thể).
- **Include global resources**: IAM user, group, role, customer managed policy.
- Lưu ý: Config **không có free tier** – càng ghi nhiều tài nguyên càng tốn tiền. Nếu không muốn mất tiền trong khóa học, **đừng làm theo**.
- Tạo **Config service-linked role**.
- **Delivery**: dữ liệu gửi vào một **S3 bucket** (tạo mới, tên điền sẵn), prefix tùy chọn.
- **Notification**: có thể stream mọi thay đổi cấu hình và thông báo vào **một SNS topic** – không bật.
- **AWS Managed Rules**: rất nhiều – bỏ qua, định nghĩa sau.
- Review → **Confirm**: role được tạo, bucket được tạo, Config bắt đầu. Mất một lúc để Config quét toàn bộ account.

### Khám phá tài nguyên
**Resources** bên trái: đã phát hiện route table, subnet, VPC… Lọc **resource type = EC2 SecurityGroup** → các security group hiện ra, **chưa có compliance status** vì chưa có rule.

Chọn một security group:
- **Rules** áp dụng: chưa có;
- **Configuration** của security group;
- **Resource timeline**: mọi sự kiện liên quan – **configuration change** ban đầu, **CloudTrail events** liên quan (vd **AuthorizeSecurityGroupIngress**, **CreateLaunchConfiguration**, **CreateSecurityGroup**), link sang CloudTrail.

### Thêm rule
**Rules → Add rule**: AWS managed rule hoặc **custom rule với Lambda**.
- Ví dụ xem rule **approved-amis-by-id**: kiểm tra EC2 đang chạy có dùng **AMI được chỉ định** không; trigger khi tài nguyên thay đổi; cần **tham số** là danh sách AMI ID được duyệt. Không dùng vì chưa có nhiều EC2.
- Dùng rule **restricted-ssh** cho security group: đảm bảo **không cho phép SSH từ mọi nơi**. Trigger: **khi cấu hình thay đổi** (rule khác có thể chạy **định kỳ**), phạm vi: **EC2 SecurityGroup**, không có tham số. **Add rule**.

Đợi đánh giá tự động → có **6 security group non-compliant**. Vào Resources lọc EC2 SecurityGroup: một số **compliant**, một số **non-compliant**.
- Group **compliant**: inbound rule không có port 22.
- Group **non-compliant** (vd **launch-wizard-3**): inbound có **port 22 IPv4 từ mọi nơi (0.0.0.0/0)** → vấn đề lớn.

**Sửa:** xóa inbound rule đó, Save → kích hoạt đánh giá lại. Xem **Resource timeline**: có **CloudTrail event RevokeSecurityGroupIngress** (vì đã xóa rule), một **configuration change** (rule port 22 bị xóa), rồi Config chạy lại rule **restricted-ssh** → tài nguyên **compliant**. Đã sửa được.

### Remediation
Trên rule: **Actions → Manage remediation**:
- **Manual** hoặc **Automatic** remediation; với automatic, đặt **số lần retry** và **khoảng giây** giữa các lần.
- Chọn **remediation action** – là **SSM Automation document** do AWS định nghĩa hoặc tự tạo: ví dụ xóa snapshot, xóa image… Phải chọn action **hợp lý với rule** (ví dụ "attach EBS volume" thì vô nghĩa ở đây).
- Truyền **Resource ID parameter** và tham số khác cho document.

### Khác
- **Aggregators**: tích hợp **nhiều account**.
- **Settings**: xem lại cài đặt, ví dụ gửi mọi dữ liệu vào **SNS topic**; hoặc dùng **EventBridge (CloudWatch Events) rules** để bắt **chỉ các sự kiện non-compliant** của rule cụ thể.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước thiết lập Config
```text
1. Recording: all resources (+ global: IAM)
2. Service-linked role
3. Delivery: S3 bucket (+ SNS tùy chọn)
4. Rules: managed (vd restricted-ssh, approved-amis-by-id) / custom (Lambda)
5. Remediation: SSM Automation (manual / automatic + retries)
6. Aggregator cho multi-account
```

### Vòng đời compliance trong lab
```text
SG mở 22/0.0.0.0/0 ─► restricted-ssh ─► NON_COMPLIANT
Xóa rule (CloudTrail: RevokeSecurityGroupIngress) ─► Config ghi configuration change
─► đánh giá lại ─► COMPLIANT
```

### 💡 Mẹo thi SAA
- **Resource timeline** của Config = lịch sử cấu hình + **CloudTrail events** liên quan.
- Rule **restricted-ssh** (managed) phát hiện SG mở SSH ra Internet.
- Remediation **automatic** + **retries** để tự sửa.
