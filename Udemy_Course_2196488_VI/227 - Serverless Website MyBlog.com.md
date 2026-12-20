# Bài 227 – Kiến trúc: Website serverless MyBlog.com

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về một website **serverless**, tên **MyBlog.com**.

### Yêu cầu
- Website phải **scale toàn cầu**;
- **Hiếm khi viết** blog, **thường xuyên đọc**: hàng trăm nghìn người đọc, chỉ thêm bài một lần/ngày hay một lần/tuần;
- Phần lớn website là **file tĩnh**, một phần nhỏ là **REST API động**;
- **Cache** ở mọi nơi có thể để **tiết kiệm chi phí và độ trễ**, trải nghiệm người dùng tốt;
- Người dùng mới đăng ký phải nhận **email chào mừng** – **serverless**;
- Mọi ảnh upload lên blog phải được **tạo thumbnail** – cũng **serverless**.

### 1. Phục vụ nội dung tĩnh, toàn cầu
Nội dung tĩnh lưu trong **Amazon S3**. S3 bucket ở một region cụ thể – làm sao expose toàn cầu? Dùng **Amazon CloudFront** – **CDN** phân phối toàn cầu. Client tương tác với **edge location** của CloudFront, CloudFront **cache** dữ liệu lấy từ S3. Kiến trúc **CloudFront + S3** cổ điển.

### 2. Bảo mật S3
Câu hỏi cũng rất phổ biến. Thêm **Origin Access Control (OAC)** để đảm bảo S3 bucket **chỉ được CloudFront truy cập**. Thêm **bucket policy** chỉ cho phép **CloudFront distribution**. Người dùng truy cập S3 trực tiếp sẽ **bị từ chối** → S3 đã được bảo mật.

### 3. REST API public serverless
**REST HTTPS → API Gateway → Lambda → DynamoDB** (truy vấn, đọc). Vì đọc rất nhiều, **DAX** là lớp cache tốt. Nếu đi toàn cầu, có thể dùng **DynamoDB Global Tables** để giảm độ trễ ở các khu vực trên thế giới – cách tốt để tăng tốc kiến trúc.

### 4. Luồng email chào mừng
Khi người dùng đăng ký, muốn gửi email chào. Bật **DynamoDB Streams** trên table → stream **gọi Lambda**. Lambda này đặc biệt: có **IAM role cho phép dùng Amazon SES**. **SES – Simple Email Service** – rất đơn giản, cho phép **gửi email**. Lambda dùng **AWS SDK** gửi email qua SES. Luồng email chào mừng **serverless**, không hạ tầng nào phải quản lý, scale rất tốt.

### 5. Tạo thumbnail
Người dùng upload ảnh **trực tiếp lên S3**, hoặc qua **CloudFront** (với OAC) – CloudFront chuyển tiếp vào S3; cách này gọi là **S3 Transfer Acceleration**. Khi có file mới trong S3 → **kích hoạt Lambda** → Lambda tạo thumbnail và lưu vào S3 bucket (có thể là bucket khác).

Ngoài ra, S3 còn có trigger tới **SQS** và **SNS** (tùy chọn) – bạn rất tự do thiết kế. S3 có thể gọi **Lambda, SQS hoặc SNS**.

### Tổng kết
Một kiến trúc khá đầy đủ, **hoàn toàn serverless**, **scale toàn cầu**:
- Nội dung tĩnh phân phối bằng **CloudFront + S3**;
- REST API serverless; **không cần Cognito** vì là API **public**;
- **DynamoDB Global Table** phục vụ dữ liệu toàn cầu. Cũng có thể dùng **Aurora Global Database**, nhưng khi đó **không serverless** (là Aurora provisioned);
- **DynamoDB Streams** báo thay đổi trên bảng user → kích hoạt Lambda có IAM role dùng **SES** để gửi email serverless;
- **S3** có thể kích hoạt **SQS, SNS, Lambda** để thông báo sự kiện.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc tổng thể
```text
Static:   Users ──► CloudFront (edge cache) ──OAC──► S3 (bucket policy chỉ cho CloudFront)

API:      Users ──HTTPS──► API Gateway ──► Lambda ──► DAX ──► DynamoDB Global Table

Welcome:  DynamoDB (users table) ──Streams──► Lambda (IAM role: ses:SendEmail) ──► Amazon SES ──► Email

Thumbnail: Users ──upload──► S3 (trực tiếp hoặc Transfer Acceleration)
                   S3 Event ──► Lambda ──► S3 (thumbnails)
                            └─► (tùy chọn) SQS / SNS
```

### Ánh xạ yêu cầu → dịch vụ

| Yêu cầu | Giải pháp |
|---|---|
| Nội dung tĩnh, toàn cầu | **CloudFront + S3** |
| Chỉ CloudFront được đọc S3 | **OAC + bucket policy** |
| API động, serverless | **API Gateway + Lambda + DynamoDB** |
| Đọc nhiều | **DAX** (+ CloudFront/API Gateway cache) |
| Độ trễ thấp toàn cầu cho dữ liệu | **DynamoDB Global Tables** (serverless) |
| Email khi có user mới | **DynamoDB Streams → Lambda → SES** |
| Thumbnail khi upload ảnh | **S3 Event → Lambda** |

### 💡 Mẹo thi SAA
- **"Bảo đảm người dùng chỉ truy cập S3 qua CloudFront"** → **Origin Access Control (OAC)** (thay cho OAI cũ).
- **"Gửi email từ ứng dụng serverless"** → **Amazon SES**.
- **"Phản ứng khi có bản ghi mới trong DynamoDB"** → **DynamoDB Streams + Lambda**.
- **Aurora Global Database** cũng đa vùng nhưng **không serverless** → nếu đề nhấn mạnh serverless thì chọn **DynamoDB Global Tables**.
- 📝 Chính xác hơn: **S3 Transfer Acceleration** dùng mạng edge của CloudFront nhưng được **bật trên bucket** (endpoint `bucket.s3-accelerate.amazonaws.com`), không phải upload qua một CloudFront distribution có OAC.
