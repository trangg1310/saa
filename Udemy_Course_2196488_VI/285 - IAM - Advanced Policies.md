# Bài 285 – IAM: Policy nâng cao (Conditions)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **IAM conditions** và ý nghĩa của chúng với policy. Chúng áp dụng cho policy trong IAM: **policy của user**, **resource policy** (vd S3 bucket), **endpoint policy**… nói chung là mọi nơi.

### aws:SourceIp
**Giới hạn IP client** gọi API. Ví dụ: **Deny `*`** trên mọi thứ **nếu không phải** (NotIpAddress) hai dải CIDR được liệt kê → trừ khi client gọi từ các IP này, API call bị từ chối. Dùng để giới hạn việc dùng AWS **chỉ từ mạng công ty**.

### aws:RequestedRegion
**Giới hạn region** API call được gửi tới. Ví dụ: **deny EC2, RDS, DynamoDB** nếu region là **eu-central-1** hoặc **eu-west-1**. Có thể áp rộng hơn qua **SCP** của organization để **chặn/chỉ cho phép một số region**.

### ec2:ResourceTag & aws:PrincipalTag
- **`ec2:ResourceTag`** (tiền tố EC2) áp lên **tag của EC2 instance**. Ví dụ: cho phép **start/stop instance** nếu `ResourceTag/Project = DataAnalytics`.
- **`aws:PrincipalTag`** áp lên **tag của user**: user cũng phải thuộc **Department = Data** mới thực hiện được.

### aws:MultiFactorAuthPresent
**Bắt buộc MFA**: user làm được mọi thứ trên EC2, nhưng **chỉ stop và terminate instance khi có MFA** (deny khi `MultiFactorAuthPresent = false`).

### Bucket-level vs Object-level trong S3
Bucket policy có hai statement:
- **`s3:ListBucket`** áp lên ARN **`arn:aws:s3:::test`** – vì là quyền **cấp bucket**, phải chỉ định chính bucket.
- **`GetObject`, `PutObject`, `DeleteObject`** áp lên **object trong bucket** → ARN là **`arn:aws:s3:::test/*`**.
Vì vậy ARN khác nhau – đây là điều **có thể ra trong đề**.

### aws:PrincipalOrgID
Dùng trong **resource policy** để **chỉ cho phép account thuộc một AWS Organization**. Ví dụ S3 bucket policy: cho phép `PutObject`/`GetObject` chỉ khi API call đến từ account có **PrincipalOrgID** đúng → chỉ **member account** của organization truy cập được; mọi user ngoài organization bị từ chối.

Các condition này cho phép xây dựng **use case bảo mật nâng cao**.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng condition key

| Condition | Áp lên | Use case |
|---|---|---|
| **`aws:SourceIp`** | IP client | Chỉ cho phép từ **mạng công ty** |
| **`aws:RequestedRegion`** | Region của API | **Chặn/cho phép region** (thường qua SCP) |
| **`ec2:ResourceTag/<key>`** | **Tag của tài nguyên EC2** | Chỉ thao tác instance có tag đúng |
| **`aws:PrincipalTag/<key>`** | **Tag của user/role** | ABAC theo phòng ban |
| **`aws:MultiFactorAuthPresent`** | Phiên có MFA | Bắt buộc MFA cho hành động nguy hiểm |
| **`aws:PrincipalOrgID`** | Organization của principal | Resource policy chỉ cho **account trong org** |

### Ví dụ
```json
{ "Effect": "Deny", "Action": "*", "Resource": "*",
  "Condition": { "NotIpAddress": { "aws:SourceIp": ["192.0.2.0/24", "203.0.113.0/24"] } } }
```
```json
{ "Effect": "Deny", "Action": ["ec2:StopInstances", "ec2:TerminateInstances"], "Resource": "*",
  "Condition": { "BoolIfExists": { "aws:MultiFactorAuthPresent": "false" } } }
```
```json
{ "Effect": "Allow", "Principal": "*", "Action": ["s3:GetObject", "s3:PutObject"],
  "Resource": "arn:aws:s3:::2021-bucket/*",
  "Condition": { "StringEquals": { "aws:PrincipalOrgID": ["o-yyyyyyyyyy"] } } }
```

### S3 ARN

| Quyền | Cấp | ARN |
|---|---|---|
| `s3:ListBucket` | **Bucket** | `arn:aws:s3:::test` |
| `s3:GetObject/PutObject/DeleteObject` | **Object** | `arn:aws:s3:::test/*` |

### 💡 Mẹo thi SAA
- **"Chỉ cho phép truy cập AWS từ IP công ty"** → **`aws:SourceIp`**.
- **"Chỉ cho account trong organization truy cập bucket"** → **`aws:PrincipalOrgID`**.
- Policy S3 lỗi vì dùng sai ARN (thiếu `/*` cho object hoặc thừa `/*` cho ListBucket) – bẫy kinh điển.
