# Bài 107 – Route 53: CNAME vs Alias

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tài nguyên AWS (vd. **Load Balancer**, **CloudFront**) cung cấp một **hostname**. Ta muốn ánh xạ hostname đó tới **domain của mình**, vd. `myapp.mydomain.com`. Có hai lựa chọn:

### CNAME
- Trỏ **hostname tới bất kỳ hostname nào khác** – vd. `app.mydomain.com` → `blabla.anything.com`.
- **Chỉ dùng cho tên miền không phải root (non-root)** – vd. `something.mydomain.com`. **Không** dùng cho `mydomain.com`.

### Alias
- **Đặc thù của Route 53**, trỏ hostname tới **tài nguyên AWS** cụ thể – vd. `app.mydomain.com` → `blabla.amazonaws.com`.
- Dùng được cho **cả root domain và non-root domain** → `mydomain.com` có thể là alias tới tài nguyên AWS. → **Đề thi có thể hỏi**.
- **Miễn phí** (truy vấn alias không tính tiền).
- **Có sẵn khả năng health check**.

### Chi tiết Alias record
- **Chỉ ánh xạ tới tài nguyên AWS**. Ví dụ: `example.com` là alias record **loại A**, giá trị là **DNS name của load balancer**.
- Là **phần mở rộng** chức năng DNS của Route 53 (không phải chuẩn DNS chung).
- Nếu **IP của ALB bên dưới thay đổi**, alias record **tự nhận biết**.
- Khác CNAME, alias **dùng được cho Zone Apex** (top node của namespace) – vd. `example.com`.
- Alias luôn là **loại A hoặc AAAA** (IPv4/IPv6).
- **Không đặt được TTL** – Route 53 tự đặt.

### Các target của Alias
- **Elastic Load Balancers**
- **CloudFront Distributions**
- **API Gateway**
- **Elastic Beanstalk environments**
- **S3 Websites** (không phải S3 bucket, mà bucket **bật website hosting**)
- **VPC Interface Endpoints**
- **Global Accelerator**
- **Route 53 record trong cùng hosted zone**

⚠️ **Không thể** đặt alias cho **DNS name của EC2** – cần nhớ.

### Demo
**CNAME:**
- Tạo record `myapp.stephanetheteacher.com`, loại **CNAME**, giá trị = **DNS name của ALB** → Create.
- Mở trong Chrome → "Hello World from … eu-central-1c" → domain đi qua ALB tới EC2. Chạy được nhưng **không phải AWS-native**.

**Alias:**
- Tạo record `myalias.stephanetheteacher.com`, loại **A** (ALB chỉ có IPv4), bật **Alias** → **Route traffic to: Alias to Application and Classic Load Balancer** → Region **eu-central-1** → chọn load balancer. **Evaluate target health: Yes** (vì là alias) → Create.
- Truy vấn record này **miễn phí**. Mở → cùng kết quả Hello World.

**Zone Apex:**
- Tạo record với **tên để trống** (tức `stephanetheteacher.com`), loại **CNAME** trỏ tới ALB → **lỗi**: *"Bad request. CNAME is not permitted at apex of this zone"* – vì zone là `stephanetheteacher.com` và apex chính là nó.
- Giải pháp duy nhất: tạo **Alias loại A** trỏ tới ALB ở eu-central-1 → **được chấp nhận** (điều đề thi có thể hỏi).
- Mở `stephanetheteacher.com` → Hello World từ load balancer.

---

## 2. Bảng so sánh

| | **CNAME** | **Alias** |
|---|---|---|
| Trỏ tới | **Bất kỳ hostname** nào | **Tài nguyên AWS** |
| Zone Apex (`example.com`) | ❌ | ✅ |
| Loại record | CNAME | **A / AAAA** |
| TTL | Tự đặt | **Không đặt được** (Route 53 quản lý) |
| Phí truy vấn | Có | **Miễn phí** |
| Health check native | ❌ | ✅ (Evaluate target health) |
| Chuẩn DNS | Chuẩn | Mở rộng riêng của Route 53 |

### Target của Alias
ELB · CloudFront · API Gateway · Elastic Beanstalk · **S3 Website** · VPC Interface Endpoint · Global Accelerator · Route 53 record cùng zone
❌ **Không**: EC2 DNS name

### Mẹo thi SAA
- "Trỏ `example.com` (root) tới ALB/CloudFront" → **Alias** (CNAME không được).
- "Giảm chi phí truy vấn DNS tới tài nguyên AWS" → **Alias** (miễn phí).
- "Alias tới EC2?" → **Không** – dùng A record với IP / Elastic IP.
