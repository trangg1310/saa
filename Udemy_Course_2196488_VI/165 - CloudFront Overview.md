# Bài 165 – Tổng quan Amazon CloudFront

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**CloudFront** là **mạng phân phối nội dung – CDN (Content Delivery Network)**. Đề thi thấy **CDN** → nghĩ ngay **CloudFront**.

- **Tăng hiệu năng đọc** bằng cách **cache nội dung website** tại các **edge location** khác nhau.
- Nội dung được cache khắp thế giới → user toàn cầu có **độ trễ thấp hơn** → trải nghiệm tốt hơn.
- Gồm **hàng trăm Points of Presence (PoP)** toàn cầu – gồm edge locations và edge caches.
- Nội dung phân tán toàn cầu → có **bảo vệ DDoS** (tấn công đồng loạt vào server). Kết hợp **AWS Shield** và **Web Application Firewall (WAF)** (học ở phần bảo mật).

**Ví dụ bản đồ:** bucket S3 + website ở **Úc**, user ở **Mỹ** → user lấy nội dung từ **edge location ở Mỹ**, CloudFront lấy từ Úc về. User Mỹ khác yêu cầu cùng nội dung → **phục vụ trực tiếp từ edge**, không phải sang Úc. User ở **Trung Quốc** → PoP Trung Quốc → lấy từ bucket rồi cache tại edge.

### Origins (backend CloudFront kết nối tới)
- **S3 bucket**:
  - **Phân phối file** và **cache tại edge**.
  - **Upload file** vào S3 thông qua CloudFront.
  - Truy cập giữa CloudFront và S3 được bảo mật bằng **OAC (Origin Access Control)**.
- **VPC Origin**: kết nối tới ứng dụng trong **private subnet** của VPC – **ALB private**, **NLB private**, **EC2 private**.
- **Custom Origin (HTTP)**:
  - **S3 website** (phải bật static website hosting trước).
  - **Bất kỳ HTTP backend public** nào – vd. load balancer public.

### Cách hoạt động
- Edge locations khắp thế giới kết nối tới **origin** (S3 hoặc HTTP server).
- Client gửi HTTP request tới edge location → edge **kiểm tra cache**:
  - Có → trả về.
  - Không → **lấy từ origin**, **cache lại** cục bộ → client khác hỏi cùng nội dung ở cùng edge thì **không phải về origin**.

**Với S3 làm origin:** bucket ở một Region; edge location ở vd. **Los Angeles** phục vụ user gần đó. Edge lấy dữ liệu từ bucket qua **mạng private**. Bucket được bảo mật bằng **OAC** + **sửa bucket policy**. Tương tự edge ở **São Paulo** phục vụ user Brazil… → nội dung bucket ở một Region được phân phối toàn cầu.

### CloudFront vs S3 Cross-Region Replication
- **CloudFront**:
  - Dùng **mạng Edge toàn cầu** (~**216 PoP**).
  - File được **cache** tại mỗi edge (vd. một ngày – theo **TTL**).
  - Tuyệt vời cho **nội dung tĩnh** cần có **ở mọi nơi**.
- **S3 Cross-Region Replication**:
  - Phải **thiết lập cho từng Region** muốn sao chép – không phải mọi Region.
  - File được cập nhật **gần thời gian thực**, **không cache**.
  - **Chỉ đọc**.
  - Tốt cho **nội dung động** thay đổi liên tục, cần **độ trễ thấp ở một vài Region**.

→ Mục đích rất khác: CloudFront là CDN cache toàn cầu; CRR sao chép toàn bộ bucket sang Region khác.

---

## 2. Tóm tắt kiến thức

| Loại origin | Ví dụ | Bảo mật |
|---|---|---|
| **S3 bucket** | File tĩnh, upload | **OAC** + bucket policy |
| **VPC origin** | ALB/NLB/EC2 **private** | Giữ private hoàn toàn |
| **Custom origin (HTTP)** | S3 website, ALB public, server bất kỳ | — |

| | **CloudFront** | **S3 CRR** |
|---|---|---|
| Phạm vi | **Toàn cầu** (~216 PoP) | Các Region được chọn |
| Cơ chế | **Cache theo TTL** | **Replication** gần realtime |
| Phù hợp | **Nội dung tĩnh** toàn cầu | **Nội dung động**, ít Region |

### Mẹo thi SAA
- "CDN, giảm latency toàn cầu, cache nội dung tĩnh" → **CloudFront**.
- "Bucket private nhưng phục vụ qua CloudFront" → **OAC** + bucket policy.
- CloudFront + **Shield + WAF** → chống **DDoS**.
