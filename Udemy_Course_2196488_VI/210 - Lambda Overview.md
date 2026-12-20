# Bài 210 – Tổng quan AWS Lambda

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

AWS Lambda là gì và tại sao hữu ích?

### Từ EC2 sang Lambda
**Amazon EC2**: server ảo trên cloud, phải **provision**, nên **bị giới hạn** bởi lượng RAM và CPU đã provision. Chúng phải **chạy liên tục** – có thể tối ưu bằng cách start/stop hợp lý, nhưng nhìn chung chúng chạy liên tục dù có việc gì xảy ra hay không. Muốn scale thì dùng **Auto Scaling Group**, nghĩa là phải làm gì đó để tự động thêm/bớt server.

**AWS Lambda**:
- Là **function ảo** – **không có server để quản lý**. Chỉ cần đưa code lên là function chạy.
- **Giới hạn thời gian**: lần thực thi ngắn, **tối đa 15 phút** (theo tôi thì không ngắn lắm).
- **Chạy theo nhu cầu (on-demand)**: khi không dùng, function **không chạy** và bạn **chỉ trả tiền khi function chạy**; nó chạy khi được **gọi (invoke)** – thay đổi rất lớn so với EC2.
- **Scale tự động**: cần thêm instance function/concurrency thì AWS tự provision thêm. Như phép màu.

### Lợi ích của Lambda
- **Giá rất dễ hiểu**: trả theo **số request** (số lần invoke) và **thời gian compute** (Lambda chạy bao lâu).
- **Free tier rất hào phóng**: **1 triệu request** và **400.000 GB-giây** compute.
- **Tích hợp rất nhiều dịch vụ AWS**.
- Dùng được **nhiều ngôn ngữ lập trình**.
- **Giám sát dễ** qua **CloudWatch**.
- Có thể cấp tới **10 GB RAM mỗi function**. Cần biết: **tăng RAM thì CPU và network cũng tốt hơn**.

### Ngôn ngữ
**Node.js (JavaScript), Python, Java, C# (.NET Core / PowerShell), Ruby**, và nhiều ngôn ngữ khác qua **Custom Runtime API** – ví dụ **Rust**, **Golang**.

Cũng có thể dùng **container image** trên Lambda – image phải **implement Lambda Runtime API**. Có thể hơi quá sâu cho đề thi, nhưng cần nhớ: có **ECS/Fargate**, và để chạy container image (đặc biệt Docker image), **đề thi luôn ưu tiên ECS hoặc Fargate hơn Lambda**, dù Lambda hỗ trợ một mức độ Docker image tùy biến.

Không cần nhớ hết ngôn ngữ, quan trọng nhất là **Node.js và Python**.

### Tích hợp chính
- **API Gateway**: tạo REST API gọi Lambda;
- **Kinesis**: Lambda biến đổi dữ liệu tức thời;
- **DynamoDB**: tạo **trigger** – có gì xảy ra trong DB thì Lambda được kích hoạt;
- **S3**: Lambda chạy khi, ví dụ, có file được tạo trong S3;
- **CloudFront**: **Lambda@Edge** (có bài riêng);
- **CloudWatch Events / EventBridge**: phản ứng khi có gì xảy ra trong hạ tầng AWS, ví dụ CodePipeline đổi trạng thái thì chạy tự động hóa;
- **CloudWatch Logs**: stream log tới nơi bạn muốn;
- **SNS**: phản ứng với thông báo trong SNS topic;
- **SQS**: xử lý message từ SQS queue;
- **Cognito**: phản ứng khi, ví dụ, người dùng đăng nhập.

### Ví dụ 1: Tạo thumbnail serverless
Có S3 bucket, muốn **tạo thumbnail tức thời**. Ảnh mới được upload vào S3 → **S3 event notification** kích hoạt Lambda → Lambda chạy code tạo thumbnail → upload thumbnail (bản nhỏ của ảnh) vào S3 bucket khác hoặc cùng bucket → và có thể **insert metadata** của ảnh (tên, kích thước, ngày tạo…) vào **DynamoDB**. Nhờ Lambda, ta có kiến trúc **tự động, phản ứng theo sự kiện** ảnh mới trong S3.

### Ví dụ 2: Serverless CRON job
**CRON** là cách tạo job trên EC2, ví dụ mỗi 5 phút hay mỗi thứ Hai 10h sáng. Nhưng phải chạy CRON trên server ảo (EC2), và khi CRON không làm gì thì thời gian instance bị lãng phí. Thay vào đó, tạo **CloudWatch Events rule / EventBridge rule** kích hoạt **mỗi 1 giờ**, tích hợp với Lambda để thực hiện tác vụ. Đây là **CRON serverless** vì cả EventBridge và Lambda đều serverless.

### Ví dụ về giá (tham khảo, xem website để cập nhật)
- **Theo số lần gọi**: **1 triệu request đầu tiên miễn phí**, sau đó **$0,20 / 1 triệu request**. Rất rẻ.
- **Theo thời lượng**, tăng theo bước **1 ms**:
  - **400.000 GB-giây** đầu tiên mỗi tháng miễn phí – tức **400.000 giây** chạy nếu function có **1 GB RAM**; RAM ít hơn 8 lần (**128 MB**) thì được nhiều hơn 8 lần số giây (**3,2 triệu giây**).
  - Sau đó **$1 cho 600.000 GB-giây**.
Chạy code trên Lambda thường **rất, rất rẻ**, nên là lựa chọn rất phổ biến.

---

## 2. Phân tích & tóm tắt kiến thức

### EC2 vs Lambda

| | **EC2** | **Lambda** |
|---|---|---|
| Quản lý | Provision server | **Không có server** |
| Thời gian chạy | Liên tục | **Tối đa 15 phút / lần** |
| Tính tiền | Theo giờ/giây instance chạy | **Theo request + GB-giây** |
| Scale | ASG (phải cấu hình) | **Tự động** |
| RAM | Theo loại instance | **128 MB → 10 GB** (CPU, network tăng theo RAM) |

### Tính giá Lambda
```text
Request:   1 triệu đầu miễn phí, sau đó $0,20 / 1 triệu
Duration:  400.000 GB-s đầu miễn phí/tháng, sau đó ~$1 / 600.000 GB-s
GB-s = (RAM GB) × (thời gian chạy giây)
  vd: 1 GB × 400.000 s = 400.000 GB-s
      0,125 GB × 3.200.000 s = 400.000 GB-s
```
> 📝 Ghi chú: Giá trong bài mang tính minh họa. Giá thực tế ~**$0,0000166667 / GB-s** (x86), tức ~$1 cho 60.000 GB-s. Đề SAA không yêu cầu tính giá chính xác.

### Hai kiến trúc kinh điển

| Kiến trúc | Luồng |
|---|---|
| **Thumbnail serverless** | S3 upload → S3 Event → Lambda → S3 (thumbnail) + DynamoDB (metadata) |
| **Serverless CRON** | EventBridge rule (schedule, vd mỗi 1h) → Lambda |

### 💡 Mẹo thi SAA
- **"Chạy code theo sự kiện, ngắn, không quản lý server"** → **Lambda**.
- **"CRON job không muốn duy trì EC2"** → **EventBridge schedule + Lambda**.
- **Chạy Docker image** → ưu tiên **ECS/Fargate**, không phải Lambda.
- Cần thêm CPU cho Lambda → **tăng RAM** (không có tùy chọn CPU riêng).
