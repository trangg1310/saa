# Bài 226 – Kiến trúc: Ứng dụng mobile MyTodoList

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ bàn về **kiến trúc serverless**: tạo một ứng dụng mobile tên **MyTodoList**.

### Yêu cầu
- Expose **REST API** với endpoint **HTTPS**;
- **Kiến trúc serverless**;
- Người dùng có thể **tương tác trực tiếp với thư mục riêng trong S3** để quản lý dữ liệu;
- Người dùng **xác thực** qua một dịch vụ **managed serverless**;
- Người dùng đọc và ghi to-do, nhưng **chủ yếu là đọc** → có lẽ cần làm gì đó về hiệu năng;
- Tầng database phải **scale** và có **throughput đọc rất cao**.

### Bước 1: REST API serverless cổ điển
- Client mobile, cần REST HTTPS → dùng **Amazon API Gateway**.
- Theo kiểu serverless API cổ điển, API Gateway gọi **Lambda** → scale và dùng hạ tầng serverless.
- Lambda cần lưu và đọc to-do từ database scale tốt và serverless → **DynamoDB**.
- Lớp xác thực: dùng **Amazon Cognito**. Client mobile kết nối và xác thực với Cognito, rồi **API Gateway xác minh xác thực với Cognito**.
→ Một **serverless API rất cổ điển**. Không có gì mới, nhưng tốt để xem lại.

### Bước 2: Cho người dùng truy cập S3
Client mobile xác thực với Cognito → Cognito **sinh credential tạm thời** và trả cho client → credential cho phép client **lưu và lấy file trong S3**, truy cập **khoảng không gian riêng** của mình.

Đây là **câu hỏi rất cổ điển**. **Câu trả lời sai** là **lưu AWS user credential trên client mobile** – tuyệt đối không làm vậy. Cách đúng: dùng **Amazon Cognito** để có **credential tạm thời** truy cập S3.

### Bước 3: Tăng throughput đọc, giảm chi phí
Ứng dụng bắt đầu scale, nhiều người dùng hơn. Phân tích thấy **throughput đọc rất cao** – nhiều RCU, mà to-do ít thay đổi, ít bị sửa. Làm sao tăng throughput đọc và có thể giảm chi phí tổng?

→ Dùng **DAX** làm lớp cache trước DynamoDB. Rất nhiều lượt đọc giờ được **cache trong DAX** → DynamoDB **không cần nhiều RCU** → scale tốt hơn, **chi phí thấp hơn**. Cách tuyệt vời để tiếp tục cải thiện kiến trúc kiểu serverless.

### Bước 4: Cache ở API Gateway
Một cách cache khác: ngoài DAX, **cache response ở cấp API Gateway**. Rất tốt nếu câu trả lời **gần như không đổi** và có thể cache cho vài route.

### Tổng kết
Trong kiến trúc này **không có gì do ta quản lý** – trả theo mức dùng, không nghĩ tới quản lý database.
- REST API serverless cổ điển: **HTTPS, API Gateway, Lambda, DynamoDB**.
- **Cognito** sinh **credential tạm thời** để truy cập **S3** với **policy bị giới hạn**. Cùng pattern này, app có thể truy cập trực tiếp DynamoDB hay Lambda… Pattern rất phổ biến.
- **Cache đọc DynamoDB** bằng **DAX** – dễ bật, cải thiện hiệu năng **và giảm chi phí**.
- **Cache REST request** ở **API Gateway** nếu response rất tĩnh.
- **Bảo mật** toàn hệ thống bằng **Cognito**, tích hợp trực tiếp với API Gateway.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc cuối cùng
```text
                    ┌──────── Cognito (User Pool + Identity Pool)
                    │ auth                    │ temp credentials
Mobile client ──HTTPS──► API Gateway (cache) ─► Lambda ─► DAX ─► DynamoDB
      │                     ▲ verify token
      │                     └── Cognito
      └── temp credentials ──► S3 (s3://bucket/${cognito-identity.amazonaws.com:sub}/*)
```

### Ánh xạ yêu cầu → dịch vụ

| Yêu cầu | Giải pháp |
|---|---|
| REST API HTTPS, serverless | **API Gateway + Lambda** |
| DB scale, serverless | **DynamoDB** |
| Xác thực managed | **Cognito User Pools** (tích hợp API Gateway) |
| User truy cập **thư mục S3 riêng** | **Cognito Identity Pool → credential tạm thời** + policy theo user |
| Đọc nhiều, ít thay đổi | **DAX** (cache DynamoDB) |
| Response gần như tĩnh | **API Gateway caching** |

### Policy S3 theo từng user (ví dụ)
```json
{
  "Effect": "Allow",
  "Action": ["s3:GetObject", "s3:PutObject"],
  "Resource": "arn:aws:s3:::mytodolist-bucket/${cognito-identity.amazonaws.com:sub}/*"
}
```

### 💡 Mẹo thi SAA
- ❌ **Không bao giờ** nhúng **IAM access key** vào app mobile → ✅ **Cognito + credential tạm thời**.
- Đọc nhiều trên DynamoDB → **DAX** (vừa nhanh vừa **giảm RCU**).
- Có **hai tầng cache** khả dĩ: **API Gateway** (response) và **DAX** (dữ liệu DB).
