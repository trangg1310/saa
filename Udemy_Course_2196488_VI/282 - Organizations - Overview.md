# Bài 282 – Tổng quan AWS Organizations

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Organizations** – dịch vụ **global**, cho phép **quản lý nhiều AWS account cùng lúc**.

### Khái niệm
- Tạo một **organization**; account chính gọi là **management account**, các account khác tham gia hoặc được tạo từ organization gọi là **member account**.
- Mỗi account **chỉ thuộc một organization**.

### Lợi ích về chi phí
- **Hóa đơn hợp nhất (consolidated billing)**: **một phương thức thanh toán** ở management account, trả cho chi phí của cả organization.
- **Giá ưu đãi nhờ gộp mức dùng**: dùng nhiều EC2 hay S3 trên mọi account → được **giảm giá lớn** vì mức dùng được cộng dồn.
- **Chia sẻ Reserved Instances và Savings Plans** giữa các account: RI không dùng ở account này thì account khác được hưởng → giảm giá áp cho toàn organization.
- Có **API để tự động tạo account** trong organization.

### Cấu trúc
- **Root OU** (organizational unit) là OU ngoài cùng; management account nằm trong đó.
- Tạo **sub-OU**: ví dụ OU **Dev** chứa các member account dev; OU **Prod** chứa account prod; trong Prod có thể có OU **HR** và OU **Finance**… Tự do tổ chức.
- Ví dụ cách tổ chức: theo **business unit** (Sales, Retail, Finance), theo **môi trường** (Prod, Test, Dev), theo **dự án**… hoặc kết hợp.

### Ưu điểm
- **Bảo mật tốt hơn** nhờ nhiều account (account tách biệt hơn so với một account có nhiều VPC).
- **Bắt buộc chuẩn tagging** cho mục đích tính tiền.
- **Bật CloudTrail cho mọi account một lần**, gửi log vào **S3 account trung tâm**; gửi **CloudWatch Logs** vào **account logging trung tâm**.
- Tự động thiết lập **cross-account role** cho quản trị → quản trị mọi account từ management account.

### Service Control Policies (SCP)
- SCP là **IAM policy áp lên OU hoặc account**, để **giới hạn những gì user và role** trong account được làm.
- SCP **áp cho mọi thứ trừ management account** – management account **luôn có toàn quyền admin**, nếu không bạn có thể mắc lỗi và không quay lại được.
- Đặc điểm: để biết một account được làm gì, phải đảm bảo **mỗi OU trên đường đi, kể cả root, đều có explicit allow** cho hành động đó.

### Ví dụ
- Root OU gắn **FullAWSAccess**. Management account nằm dưới root; các OU **Sandbox, Workloads (Test, Prod)**…
- SCP **Deny Athena** gắn vào **management account** → management account **vẫn làm được mọi thứ** (SCP không bao giờ áp lên management account – để an toàn).
- **Sandbox OU**: FullAWSAccess + **Deny S3**. Vẫn cần FullAWSAccess để **allow tường minh**, nếu không thì không có gì được phép trong OU → **explicit allow cần ở mọi tầng**.
- **Account A** (trong Sandbox): FullAWSAccess + **Deny EC2** → làm được mọi thứ **trừ S3 và EC2** (hai explicit deny: S3 từ Sandbox, EC2 từ chính account).
- **Account B, C** (trong Sandbox, không có SCP riêng) → làm được mọi thứ **trừ S3**.
- **Workloads OU**: FullAWSAccess; **Test OU**: chỉ **Allow EC2** → **Account D chỉ dùng được EC2**.
- **Prod OU**: phải gắn FullAWSAccess → **Account E, F** làm được mọi thứ.

### Hai kiểu SCP mẫu
- **Blocklist (chặn dịch vụ cụ thể)**: allow mọi action, rồi **deny DynamoDB**.
- **Allowlist**: chỉ **allow EC2 và CloudWatch**, không allow gì khác.

---

## 2. Phân tích & tóm tắt kiến thức

### Organizations trong một bảng

| Chủ đề | Điểm cần nhớ |
|---|---|
| Phạm vi | **Global** |
| Account | **Management** (1) + **Member**; mỗi account thuộc **1 org** |
| Billing | **Consolidated billing**, **volume discount**, **chia sẻ RI & Savings Plans** |
| Cấu trúc | **Root OU** → OU lồng nhau → account |
| Tự động | API tạo account, **CloudTrail org trail**, cross-account role |
| Bảo mật | **SCP** – giới hạn quyền **tối đa** cho user/role trong account |

### Logic SCP
```text
Quyền hiệu lực của account = giao (∩) của SCP mọi tầng: Root ∩ OU ∩ ... ∩ Account
- Cần explicit ALLOW ở mọi tầng
- Explicit DENY ở bất kỳ tầng nào → bị chặn
- SCP KHÔNG áp cho management account
- SCP KHÔNG cấp quyền; vẫn cần IAM policy cho phép
```

### Ví dụ SCP
```json
// Blocklist: chặn DynamoDB
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": "*", "Resource": "*" },
    { "Effect": "Deny",  "Action": "dynamodb:*", "Resource": "*" }
  ]
}
```
```json
// Allowlist: chỉ EC2 và CloudWatch
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": ["ec2:*", "cloudwatch:*"], "Resource": "*" }
  ]
}
```

### Kết quả ví dụ trong bài

| Account | SCP hiệu lực | Quyền |
|---|---|---|
| Management | (không áp SCP) | **Tất cả** |
| A (Sandbox) | Full − S3 − EC2 | Tất cả trừ **S3, EC2** |
| B, C (Sandbox) | Full − S3 | Tất cả trừ **S3** |
| D (Workloads/Test) | Chỉ Allow EC2 | **Chỉ EC2** |
| E, F (Prod) | Full | **Tất cả** |

> 📝 Ghi chú: Từ cuối 2024, Organizations có thêm **Resource Control Policies (RCP)** – giới hạn quyền ở phía **tài nguyên** (S3, KMS, SQS, STS, Secrets Manager) cho toàn org.

### 💡 Mẹo thi SAA
- **"Một hóa đơn cho nhiều account, chia sẻ RI"** → **Organizations consolidated billing**.
- **"Chặn mọi account dùng một dịch vụ / region"** → **SCP**.
- **SCP không áp cho management account** – đáp án "dùng SCP để giới hạn management account" là sai.
- SCP ảnh hưởng **cả root user** của member account.
