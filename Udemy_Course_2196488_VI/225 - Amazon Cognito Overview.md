# Bài 225 – Tổng quan Amazon Cognito

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Cognito**. Mục tiêu: **cấp danh tính (identity) cho người dùng** để tương tác với ứng dụng **web và mobile**. Những người dùng này thường **nằm ngoài AWS account** của ta – vì thế mới gọi là Cognito, vì nó cấp danh tính cho người dùng **ta chưa biết**.

Cognito có hai dịch vụ con:
- **Cognito User Pools**: cung cấp **chức năng đăng nhập** cho người dùng ứng dụng, **tích hợp rất tốt với API Gateway và Application Load Balancer**.
- **Cognito Identity Pools** (trước đây gọi là **Federated Identity**): cung cấp **AWS credential tạm thời** cho người dùng đã đăng ký với ứng dụng, để họ **truy cập trực tiếp** một số tài nguyên AWS. Tích hợp tốt với Cognito User Pools.

**"Ta đã có người dùng trong IAM rồi?"** Đúng, nhưng Cognito dành cho **người dùng ứng dụng web và mobile**, nằm **ngoài AWS**. Để ý từ khóa: **hàng trăm người dùng**, **người dùng mobile**, **xác thực bằng SAML**…

### Cognito User Pools (CUP)
**Database người dùng serverless** cho ứng dụng web/mobile:
- Đăng nhập đơn giản: **username hoặc email + password**;
- **Đặt lại mật khẩu**;
- **Xác minh email và số điện thoại**;
- **MFA** cho người dùng;
- **Đăng nhập bằng Facebook, Google**… (federation).

**Tích hợp với API Gateway:** người dùng đăng nhập vào User Pool, nhận **token**, gửi token cho API Gateway. API Gateway **xác minh token**; nếu hợp lệ, chuyển thành **danh tính người dùng** truyền cho **Lambda** backend. Lambda biết đang xử lý cho người dùng cụ thể nào, đã được xác thực đàng hoàng.

**Tích hợp với ALB:** tương tự, ứng dụng đăng nhập với User Pool, rồi qua ALB; ALB đảm bảo đăng nhập hợp lệ, nếu đúng thì chuyển request tới backend kèm **header chứa danh tính người dùng**.

→ Ở **một chỗ** (API Gateway hoặc ALB) bạn chắc chắn xác minh được đăng nhập. Trách nhiệm được **chuyển từ backend** sang thành phần cân bằng tải.

### Cognito Identity Pools (Federated Identities)
Cấp danh tính cho người dùng, nhưng lần này họ **không** đi qua API Gateway hay ALB mà **truy cập trực tiếp AWS account** bằng **AWS credential tạm thời**.
- Nguồn người dùng: người dùng trong **Cognito User Pools**, hoặc **đăng nhập bên thứ ba** (social, SAML, OpenID Connect…).
- Họ truy cập dịch vụ AWS **trực tiếp** hoặc qua API Gateway.
- **IAM policy** áp cho credential được định nghĩa trong Identity Pool, có thể **tùy biến theo user ID** để kiểm soát chi tiết.
- Có thể có **IAM role mặc định** cho **guest** hoặc người dùng đã xác thực chưa có role riêng.

**Sơ đồ:** ứng dụng web/mobile muốn truy cập trực tiếp **S3 bucket** hoặc **DynamoDB table**:
1. Ứng dụng **đăng nhập** và lấy **token** – từ Cognito User Pools, social IdP, SAML, OIDC…
2. Gửi token cho **Cognito Identity Pool** để **đổi lấy AWS credential tạm thời**.
3. Identity Pool **kiểm tra token hợp lệ**, rồi **tạo IAM policy riêng** cho người dùng đó.
4. Với credential tạm thời + policy, ứng dụng truy cập **S3 / DynamoDB trực tiếp**, không qua API Gateway hay ALB.

### Row-level security trong DynamoDB
Policy từ Identity Pool có **condition**: **leading key** của DynamoDB phải **bằng Cognito identity user ID**. Nhờ vậy người dùng **không đọc/ghi được toàn bộ table** (quá nhiều quyền), mà **chỉ các item của mình**.

### Tóm tắt
Cognito phức tạp, nhưng chỉ cần biết ở mức cao:
- Tạo **cơ sở người dùng** cho ứng dụng web/mobile;
- Bật **row-level security** trong DynamoDB để kiểm soát chi tiết;
- Nhớ tích hợp **Cognito User Pools với API Gateway hoặc ALB**.

---

## 2. Phân tích & tóm tắt kiến thức

### User Pools vs Identity Pools

| | **Cognito User Pools (CUP)** | **Cognito Identity Pools** |
|---|---|---|
| Mục đích | **Xác thực** (authentication) – "bạn là ai" | **Cấp quyền AWS** – "bạn được làm gì trên AWS" |
| Kết quả | **JWT token** | **AWS credential tạm thời** (STS) |
| Tính năng | Sign-up/sign-in, reset password, xác minh email/SĐT, **MFA**, social login | IAM role theo user, **guest access**, row-level security |
| Tích hợp | **API Gateway**, **ALB** | Truy cập **trực tiếp S3, DynamoDB**… |
| Nguồn danh tính | Chính nó + Facebook, Google, SAML, OIDC | CUP, social, SAML, OIDC, developer-auth |

### Luồng User Pool + API Gateway
```text
App ──login──► Cognito User Pool ──token──► App
App ──request + token──► API Gateway (Cognito authorizer: verify) ──identity──► Lambda
```

### Luồng Identity Pool
```text
App ──login──► CUP / Google / SAML ──token──► App
App ──token──► Cognito Identity Pool ──(verify + IAM policy)──► temp AWS credentials
App ──credentials──► S3 / DynamoDB (trực tiếp)
```

### Row-level security (DynamoDB)
```json
{
  "Effect": "Allow",
  "Action": ["dynamodb:GetItem", "dynamodb:PutItem", "dynamodb:Query"],
  "Resource": "arn:aws:dynamodb:us-east-1:123456789012:table/UserData",
  "Condition": {
    "ForAllValues:StringEquals": {
      "dynamodb:LeadingKeys": ["${cognito-identity.amazonaws.com:sub}"]
    }
  }
}
```

### IAM vs Cognito

| | **IAM** | **Cognito** |
|---|---|---|
| Người dùng | Nhân viên, hệ thống **trong** AWS | Người dùng **ứng dụng web/mobile** bên ngoài |
| Quy mô | Ít | **Hàng triệu** |

### 💡 Mẹo thi SAA
- **"Đăng nhập cho người dùng mobile/web, hàng nghìn/triệu người"** → **Cognito User Pools**.
- **"Bảo vệ API Gateway / ALB bằng đăng nhập người dùng"** → **CUP + API Gateway/ALB**.
- **"Người dùng mobile upload thẳng lên S3 / truy cập DynamoDB với quyền tạm thời"** → **Cognito Identity Pools**.
- **"Mỗi người dùng chỉ thấy dữ liệu của mình trong DynamoDB"** → **Identity Pool + `dynamodb:LeadingKeys`**.
