# Bài 074 – Thực hành ALB (Phần 2): Bảo mật mạng & Listener Rules

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Phần 1 – Siết bảo mật mạng
Hiện tại truy cập ALB qua security group của ALB, còn EC2 có security group riêng. Mở **public IP của EC2** → vẫn truy cập trực tiếp được; hoặc qua ALB cũng được. Tốt hơn là **chỉ cho truy cập EC2 qua load balancer**.

Cách làm: **Security Groups** → **launch-wizard-1** → **Edit inbound rules** → rule **HTTP** hiện cho phép mọi nơi.
- **Xóa rule** này trước, rồi **Add rule** mới:
  - Type **HTTP**.
  - Source: thay vì CIDR block, kéo xuống chọn **security group** – gõ "load" để lọc → chọn **security group của load balancer**.
- Save.

Kết quả:
- Truy cập **trực tiếp EC2** → **timeout** (không được phép truy cập trực tiếp).
- Truy cập **qua ALB** → vẫn chạy, vì rule cho phép inbound **từ security group của ALB**.

→ Đã **siết chặt bảo mật mạng**.

### Phần 2 – Listener Rules của ALB
Vào **DemoALB → Listeners** → chọn listener → kéo xuống **Listener rules**. Có **rule mặc định**: mọi request gửi tới target group **demo-tg-alb**. Có thể thêm rule phức tạp tùy ý.

**Add rule**, tên **DemoRule**.

**Conditions** – lọc request theo:
- **Host header** (vd. `*.example.com`, `myapp.example.com`),
- **Path**,
- **HTTP request method** (GET, POST…),
- **Source IP**,
- **Query string**,
- **HTTP header**.

Chọn **Path = `/error`** → Confirm. Có thể thêm nhiều condition (có giới hạn số lượng) → Next.

**Actions** – khi khớp điều kiện thì làm gì:
- **Forward to target groups** – chuyển tới một hoặc nhiều target group (vd. nhiều ứng dụng theo path hoặc host).
- **Redirect to URL** – chuyển hướng tới URL (theo URI parts hoặc full URL), HTTP/HTTPS, status code cụ thể, tùy biến host/path/query.
- **Return fixed response** – chọn cái này: status **404**, content type **text/plain**, nội dung **"Not found, custom error!"**.

**Priority**: có thể có rất nhiều rule; **1 là ưu tiên cao nhất**, tới **50.000**. Nếu một request khớp nhiều rule, **rule có ưu tiên cao nhất thắng**. Đặt priority **5** → Next → Create.

Giờ có 2 rule: **default** và **DemoRule**.

**Kiểm tra:** copy DNS name của ALB, thêm **`/error`** → nhận **"Not found, custom error!"** → request khớp path `/error` nên trả về 404 text/plain.

---

## 2. Tóm tắt kiến thức

### Mô hình bảo mật
| Security group | Inbound |
|---|---|
| SG của ALB | HTTP 80 từ **0.0.0.0/0** |
| SG của EC2 | HTTP 80 từ **SG của ALB** (không phải IP) |
→ EC2 không truy cập trực tiếp được (timeout), chỉ qua ALB.

### Listener Rules
| Thành phần | Lựa chọn |
|---|---|
| **Conditions** | Host header, Path, HTTP method, Source IP, Query string, HTTP header |
| **Actions** | Forward (target groups, có trọng số), Redirect, **Fixed response** |
| **Priority** | 1 (cao nhất) → 50.000; default rule luôn xếp cuối |

### Mẹo thi
- "Trả lỗi tùy chỉnh / maintenance page không cần backend" → **Fixed response**.
- "HTTP → HTTPS" → action **Redirect** (HTTP 301).
- "Blue/green, canary" → Forward tới **nhiều target group có trọng số (weighted)**.
