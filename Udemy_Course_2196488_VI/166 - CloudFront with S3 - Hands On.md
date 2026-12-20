# Bài 166 – Thực hành CloudFront với S3

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Chuẩn bị S3
Tạo bucket `demo-cloudfront-stephane-v4` với thiết lập mặc định (**private**) → Create. Upload `beach.jpg`, `coffee.jpg`, `index.html`.

Nhắc lại: mở `index.html` bằng **Object URL** → **Access Denied** (không public). Bấm **Open** → dùng **pre-signed URL** → thấy "I love coffee / Hello world" nhưng **không thấy ảnh** (ảnh cũng không public).

→ Dùng **CloudFront** để truy cập các file này **mà không làm chúng public**.

### Tạo distribution
CloudFront console (đóng popup giá) → **Create distribution**:
- **Chọn plan**: có nhiều plan với tính năng khác nhau. **Free plan** đủ dùng: đủ request/dung lượng mỗi tháng, **DDoS protection luôn bật**, **chặn traffic theo địa lý**, CDN toàn cầu, DNS, **chứng chỉ TLS miễn phí**. Các plan cao hơn có: **edge key-value store**, **DDoS nâng cao**, **SLA uptime**, bảo vệ WordPress… Ngoài ra có **Pay as you go** (trả theo traffic, tính năng thêm phải trả phí). → Chọn **Free**.
- Tên: `demo-new-cloudfront`; loại: **Single website or app**; không cần domain (có thể thêm domain và cấp chứng chỉ TLS) → Next.
- **Origin type**: **Amazon S3**, **Elastic Load Balancer**, **API Gateway**, **Elemental MediaPackage**, **Other**. **VPC origin** (kết nối trực tiếp EC2/ALB private) **chỉ có ở Business plan**. → Chọn **Amazon S3** → Browse → `demo-cloudfront-stephane-v4`.
- **Allow private S3 bucket access to CloudFront**: **Yes**; dùng **origin settings** và **cache settings** **khuyến nghị** cho nội dung S3.
- **Security**: có thể bật **WAF** (không cần); bảo vệ **Layer 7** chỉ có ở Business plan → không chọn. Đảm bảo vẫn ở **Free plan** (UI hơi khó hiểu).
- Review → **Create distribution**.

### Bucket policy tự động
S3 → bucket → **Permissions → Bucket policy**: đã có policy **cho phép CloudFront distribution** truy cập bucket (giảng viên thấy 2 statement vì có một cái test cũ). Policy được nền tảng **tự thêm** khi triển khai → CloudFront **truy cập bucket private**.

### Kiểm tra
Distribution sẵn sàng → mở **domain name**:
- Gốc `/` → **Access Denied** – không sao, phải nhập **đường dẫn cụ thể**.
- `/coffee.jpg` → ảnh coffee hiển thị; `/beach.jpg` → ảnh beach hiển thị.
- `/index.html` → trang đầy đủ "I love coffee", "Hello world" **kèm ảnh**.

→ Dù mọi object trong bucket là **private**, nhờ bucket policy cho phép CloudFront, ta xem được qua CloudFront.

**Lợi ích thêm:** quay lại `beach.jpg` → ảnh **đã được cache**, tải **gần như tức thì**.

---

## 2. Tóm tắt

| Bước | Thiết lập |
|---|---|
| Bucket | **Private** (không bật public) |
| Plan | **Free** (Business: VPC origin, L7 protection…; Pay-as-you-go) |
| Origin | **Amazon S3**, allow private bucket access (**OAC**) |
| Cache/origin settings | Recommended |
| Kết quả | Bucket policy tự thêm, cho phép `cloudfront.amazonaws.com` với điều kiện `AWS:SourceArn` = distribution |

### Bài học
- Truy cập `https://<id>.cloudfront.net/<key>` – nên đặt **Default root object** = `index.html` để `/` không bị Access Denied.
- Lần tải sau **nhanh hơn** nhờ cache tại edge.
