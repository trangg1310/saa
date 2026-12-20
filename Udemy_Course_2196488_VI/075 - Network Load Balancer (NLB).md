# Bài 075 – Network Load Balancer (NLB)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Network Load Balancer (NLB)** là load balancer **Layer 4** → xử lý lưu lượng **TCP và UDP**. Tầng thấp hơn: Layer 7 là HTTP, Layer 4 là TCP/UDP. Trong đề thi, thấy **UDP** (hoặc TCP) → nghĩ tới **NLB**.

- **Hiệu năng cực cao**: xử lý **hàng triệu request/giây**, **độ trễ cực thấp**.
- **Chỉ có một IP tĩnh cho mỗi AZ**, và có thể **gán Elastic IP cho mỗi AZ**. Rất hữu ích khi cần **expose ứng dụng qua một tập IP tĩnh** (có thể là Elastic IP). Đề thi nói "ứng dụng chỉ được truy cập qua 1, 2 hoặc 3 IP cụ thể" → nghĩ tới **NLB**.

→ Thấy **hiệu năng cực cao**, **TCP/UDP**, hoặc **IP tĩnh** → **Network Load Balancer**.

### Cách hoạt động
Tương tự ALB: tạo **target group**, NLB chuyển hướng tới đó. Ví dụ frontend dùng **TCP**, backend có thể dùng **HTTP**.

### Target group của NLB
- **EC2 instances**: NLB gửi lưu lượng TCP/UDP tới EC2.
- **IP addresses**: phải **hard-code** và phải là **private IP**. Có thể dùng private IP của EC2, hoặc **private IP của server trong data center riêng** → cả hai được đứng sau cùng một NLB.
- **Application Load Balancer**: có thể đặt **NLB phía trước ALB**. Lý do: nhờ NLB có **IP cố định**, nhờ ALB có **các rule xử lý HTTP** → tổ hợp hợp lệ.

### Health check của NLB target group
Hỗ trợ 3 giao thức: **TCP**, **HTTP**, **HTTPS**. Nếu backend hỗ trợ HTTP/HTTPS, có thể định nghĩa health check trên các giao thức đó.

---

## 2. Phân tích & tóm tắt kiến thức

| Đặc điểm | NLB |
|---|---|
| Tầng | **Layer 4** |
| Giao thức | **TCP, UDP, TLS** |
| Hiệu năng | **Hàng triệu req/s**, độ trễ **cực thấp** (~100 ms so với ~400 ms của ALB) |
| IP | **1 IP tĩnh / AZ**, gán được **Elastic IP** |
| Target | **EC2**, **Private IP** (kể cả on-prem), **ALB** |
| Health check | **TCP, HTTP, HTTPS** |
| Free tier | Không |

### ALB vs NLB
| | ALB | NLB |
|---|---|---|
| Tầng | 7 (HTTP) | 4 (TCP/UDP) |
| IP tĩnh | ❌ (chỉ DNS) | ✅ (Elastic IP/AZ) |
| Routing nâng cao (path/host) | ✅ | ❌ |
| Hiệu năng cực cao | — | ✅ |
| Target Lambda | ✅ | ❌ |

### Mẹo thi SAA
- **UDP** → NLB (ALB không hỗ trợ UDP).
- "Whitelist IP cố định cho client / firewall đối tác" → **NLB + Elastic IP**.
- Cần cả IP tĩnh **và** HTTP routing → **NLB → ALB**.
- (Cách khác cho IP tĩnh toàn cầu: **Global Accelerator** – bài 170.)
