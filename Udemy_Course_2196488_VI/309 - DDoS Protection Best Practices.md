# Bài 309 – Best practice chống DDoS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài thiên về **kiến trúc giải pháp**: **chống DDoS và best practice**.

### Kiến trúc tham chiếu
Auto Scaling group với EC2, phía trước là **Elastic Load Balancer**; ELB được expose qua **Global Accelerator** (IP cố định) hoặc **CloudFront**; CloudFront gắn **WAF**; **Route 53** định tuyến DNS. Hoặc kiến trúc khác: **CloudFront + API Gateway**. Các ký hiệu **BP1, BP2…** (best practice) cho biết tác động tới khả năng chống DDoS.

### Giảm thiểu tại Edge (BP1, BP3)
- **CloudFront (BP1)**: phân phối ứng dụng web **tại Edge** → được bảo vệ khỏi tấn công DDoS phổ biến (**SYN flood, UDP reflection**) nhờ **Shield**.
- **Global Accelerator (BP1)**: truy cập ứng dụng toàn cầu **tại Edge**, **tích hợp Shield**. Rất hữu ích khi backend **không tương thích CloudFront**.
→ Dù dùng CloudFront hay Global Accelerator, ứng dụng **phân tán tại Edge của AWS**, và Edge location **được bảo vệ DDoS**.
- **Route 53 (BP3)**: phân giải tên miền **global, tại Edge**, có cơ chế **chống DDoS cho DNS**.

### Phòng thủ tầng hạ tầng (BP1, BP3, BP6)
- Dùng **CloudFront, Global Accelerator, Route 53, ELB** để bảo vệ EC2 khỏi traffic cao – phần lớn traffic được các dịch vụ này xử lý **trước khi tới EC2**.
- **Auto Scaling (BP7)** cho EC2: nếu traffic tới được ASG thì **tự scale** để chịu tải lớn hơn.
- **Elastic Load Balancing (BP6)**: tự **phân tán traffic** trên nhiều EC2 → mỗi instance chịu lượng traffic vừa phải (miễn ASG đã scale).

### Phòng thủ tầng ứng dụng (BP1, BP2)
**Phát hiện và lọc request độc hại:**
- **CloudFront** phục vụ **nội dung tĩnh** từ Edge → bảo vệ backend.
- **WAF (BP2)** trên CloudFront hoặc ALB để **lọc và chặn** request theo **chữ ký request**: chặn IP cụ thể, loại request cụ thể…
- **WAF rate-based rule**: **tự chặn IP** của kẻ xấu.
- **Managed rule** của WAF: chặn IP theo **reputation**, chặn **IP ẩn danh**…
- **CloudFront**: chặn **theo vùng địa lý**.
- CloudFront và WAF là dịch vụ managed, lọc giúp bạn.
- **Shield Advanced**: nếu bật, **tự tạo WAF rule** để giảm thiểu tấn công **Layer 7**.

### Giảm bề mặt tấn công (BP1, BP4, BP6)
- **Che giấu tài nguyên backend**: dùng **CloudFront, API Gateway, ELB** để giấu backend – kẻ tấn công không biết đó là Lambda, EC2 hay ECS task.
- **Security Group và Network ACL** lọc traffic theo IP cụ thể; **Elastic IP** được bảo vệ bởi **Shield Advanced**.
- **Bảo vệ API endpoint (BP4)**: API Gateway giấu backend (EC2, Lambda…). Mode **Edge-optimized** đã là global; hoặc **CloudFront + Regional** để kiểm soát chống DDoS nhiều hơn. **WAF trên API Gateway** lọc mọi HTTP request. Cấu hình API Gateway đúng: **burst limit**, **lọc header**, **bắt buộc API key**.

Đề sẽ yêu cầu bạn tư duy đúng như vậy.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng best practice

| BP | Dịch vụ | Vai trò |
|---|---|---|
| **BP1** | **CloudFront** | Edge, cache static, Shield, geo blocking |
| **BP1** | **Global Accelerator** | Edge cho backend không dùng được CloudFront |
| **BP2** | **WAF** | Lọc Layer 7, rate-based, IP reputation |
| **BP3** | **Route 53** | DNS tại Edge, chống DDoS DNS |
| **BP4** | **API Gateway** | Giấu backend, throttling, API key |
| **BP5** | **Security Group / NACL** | Lọc theo IP |
| **BP6** | **ELB** | Phân tán tải, giấu backend |
| **BP7** | **Auto Scaling** | Hấp thụ tải tăng |

### Ba lớp phòng thủ
```text
Edge (CloudFront / Global Accelerator / Route 53 + Shield)
  └─ Application layer (WAF: rate-based, managed rules, geo; Shield Advanced auto WAF rules)
       └─ Infrastructure (ELB phân tải + ASG scale; SG/NACL; backend bị giấu)
```

### 💡 Mẹo thi SAA
- **"Kiến trúc chống DDoS"** → **CloudFront/Global Accelerator + Route 53 + Shield + WAF + ELB + ASG**.
- **"Giảm bề mặt tấn công"** → **giấu backend** sau CloudFront/API Gateway/ELB, chỉ mở SG cho LB.
