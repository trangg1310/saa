# Bài 303 – AWS Certificate Manager (ACM)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Certificate Manager (ACM)** – dễ dàng **provision, quản lý và triển khai TLS certificate** trên AWS.

**TLS certificate** (đôi khi gọi SSL) dùng để **mã hóa in-flight** cho website – khi thấy **HTTPS** (S = secure) là có TLS certificate trong giao dịch.

**Ví dụ:** ALB nối với Auto Scaling group, muốn expose ALB thành **endpoint HTTPS** → tích hợp với ACM để **provision và duy trì TLS certificate** ngay trên ALB; người dùng truy cập website/API bằng HTTPS.

### Đặc điểm
- Hỗ trợ **public** và **private** TLS certificate; **miễn phí** với public certificate.
- **Tự động gia hạn (auto renewal)** certificate.
- Tích hợp nhiều dịch vụ: **Elastic Load Balancer** (CLB, **ALB**, **NLB**), **CloudFront distribution**, **API Gateway**.

### Quy trình yêu cầu public certificate
1. **Liệt kê domain** đưa vào certificate: **FQDN** (vd `corp.example.com`) hoặc **wildcard** (vd `*.example.com`) – bao nhiêu cũng được.
2. **Chọn phương thức xác thực**: **DNS validation** hoặc **Email validation**.
   - Để **tự động gia hạn**, **DNS validation được ưu tiên**.
   - Email: ACM gửi email tới địa chỉ liên hệ trong **registrar** của domain để xác minh bạn đã yêu cầu.
   - DNS: tạo **CNAME record** trong cấu hình DNS để chứng minh sở hữu domain. Nếu dùng **Route 53**, ACM **tự động tích hợp** làm việc này.
3. Đợi **vài giờ** để xác minh → certificate được cấp.
4. Public certificate được **đăng ký tự động gia hạn**: ACM **tự gia hạn mọi certificate do ACM tạo 60 ngày trước khi hết hạn**.

### Import public certificate
- Có thể **tạo certificate ngoài ACM** rồi **import** vào ACM.
- Nhưng vì tạo bên ngoài nên **không tự động gia hạn** → phải **import certificate mới** trước khi cái cũ hết hạn.
- Làm sao biết sắp hết hạn?
  - ACM gửi **sự kiện hết hạn hằng ngày** vào **EventBridge**, bắt đầu **45 ngày trước** khi hết hạn (cấu hình được: 45, 30…). Từ EventBridge kích hoạt **Lambda, SNS, SQS**.
  - Hoặc dùng **AWS Config**: managed rule **`acm-certificate-expiration-check`** kiểm tra certificate sắp hết hạn (số ngày cấu hình được); certificate không tuân thủ → sự kiện vào **EventBridge** → Lambda, SNS, SQS.

### ACM + ALB
ALB với Auto Scaling group phía sau, certificate TLS từ ACM. Đặc biệt: trên ALB có thể đặt **redirect rule từ HTTP sang HTTPS** – user truy cập bằng HTTP, ALB trả về redirect sang HTTPS; user quay lại bằng HTTPS, dùng TLS certificate từ ACM; rồi request đi vào Auto Scaling group.

### ACM + API Gateway
Nhắc lại endpoint type:
- **Edge-optimized**: client toàn cầu, request đi qua **CloudFront edge** rồi tới API Gateway ở một region.
- **Regional**: client cùng region; không có CloudFront nhưng có thể **tự tạo** CloudFront distribution để kiểm soát cache.
- **Private**: chỉ truy cập trong VPC qua **interface VPC endpoint**, dùng **resource policy**.

ACM có ý nghĩa với **edge-optimized** và **regional**. Tạo resource **custom domain name** trong API Gateway rồi cấu hình:
- **Edge-optimized**: request đi qua CloudFront → TLS certificate gắn vào **CloudFront distribution** → certificate **phải tạo ở us-east-1** (nơi CloudFront được quản lý). Sau đó đặt **CNAME hoặc Alias record** trong Route 53.
- **Regional**: certificate phải **import vào API Gateway ở cùng region với API Stage** (ví dụ ap-southeast-2). Đặt **CNAME hoặc Alias** trong Route 53.

---

## 2. Phân tích & tóm tắt kiến thức

### ACM trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Loại | Public (**miễn phí**) / Private |
| Tích hợp | **ELB (ALB, NLB, CLB)**, **CloudFront**, **API Gateway** (❌ không cài trực tiếp lên EC2) |
| Validation | **DNS** (ưu tiên, tự gia hạn; Route 53 tự tạo CNAME) / Email |
| Auto renewal | Cert do ACM tạo: **60 ngày trước hạn** |
| Imported cert | **Không tự gia hạn** → cảnh báo qua **EventBridge (45 ngày)** hoặc **Config rule** |

### Vị trí certificate

| Dịch vụ | Region của cert |
|---|---|
| **CloudFront** / API Gateway **Edge-optimized** | **us-east-1** |
| API Gateway **Regional** / ALB / NLB | **Cùng region** với tài nguyên |

### 💡 Mẹo thi SAA
- **"HTTPS cho ALB/CloudFront, tự gia hạn, miễn phí"** → **ACM** (public cert, DNS validation).
- **"Cert import sắp hết hạn, cần cảnh báo"** → **EventBridge (ACM expiration event)** hoặc **Config `acm-certificate-expiration-check`**.
- **Cert cho CloudFront phải ở us-east-1**.
- **Bắt buộc HTTPS** → ALB **redirect HTTP → HTTPS**.
