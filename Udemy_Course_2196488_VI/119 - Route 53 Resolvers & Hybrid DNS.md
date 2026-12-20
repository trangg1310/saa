# Bài 119 – Route 53 Resolver & Hybrid DNS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Route 53 Resolver mặc định
Mặc định, **Route 53 Resolver** (thứ cơ bản có sẵn khi dùng Route 53) trả lời truy vấn DNS cho:
- **Tên miền cục bộ** của EC2 instance,
- Record trong **private hosted zones**,
- Record trong **public name servers**.

→ Mọi thứ tạo trong Route 53 đều được trả lời trong tài khoản của bạn.

### Hybrid DNS
Có khi muốn **hybrid DNS**: resolver phân giải được cả DNS của **mạng riêng (on-premises)** và ngược lại → kết nối DNS giữa **AWS Cloud** và **mạng on-premises**. Dùng **Resolver Endpoints**.

Điều kiện tiên quyết: phải có **kết nối** giữa data center và AWS qua **VPN** hoặc **Direct Connect**.

### Inbound Endpoint (on-prem → AWS)
- Cho phép **DNS resolver on-premises** phân giải **tên miền của tài nguyên AWS**.
- Ví dụ: có Route 53 Resolver, EC2, **private hosted zone** trên AWS, và data center on-premises.
  1. Server on-premises truy vấn một domain thuộc **private hosted zone**.
  2. Truy vấn được chuyển tới **resolver on-premises** gần nhất.
  3. Resolver on-premises được cấu hình **chuyển tiếp** tới **Resolver Inbound Endpoint** trên AWS.
  4. Inbound endpoint nói chuyện với **Route 53 Resolver** → trả lời.
- → Chuỗi tra cứu đầy đủ từ on-premises lên cloud.

### Outbound Endpoint (AWS → on-prem)
- **Route 53 Resolver chuyển tiếp** truy vấn DNS tới **resolver on-premises**.
- Ví dụ: EC2 truy vấn `web.onpremise.private` (được phân giải on-premises) → đi qua **Resolver Outbound Endpoint** → tới DNS resolver của data center → trả lời.

### Tóm lại
Muốn kết nối data center on-premises với AWS và đảm bảo **truy vấn DNS phân giải được cả hai chiều** → dùng **Resolver Inbound và Outbound Endpoint**.

---

## 2. Tóm tắt kiến thức

| Endpoint | Hướng | Dùng khi |
|---|---|---|
| **Inbound** | **On-prem → AWS** | Server on-prem cần phân giải tên trong **private hosted zone** AWS |
| **Outbound** | **AWS → On-prem** | EC2 cần phân giải tên miền **on-premises** (forwarding rules) |

```
On-prem DNS ──(VPN/Direct Connect)──> Inbound Endpoint ──> Route 53 Resolver
EC2 ──> Route 53 Resolver ──> Outbound Endpoint ──> On-prem DNS
```

### Mẹo thi SAA
- "**Hybrid DNS**, phân giải tên giữa on-prem và VPC" → **Route 53 Resolver Endpoints**.
- On-prem hỏi AWS → **Inbound**; AWS hỏi on-prem → **Outbound**.
- Cần **VPN hoặc Direct Connect** để kết nối mạng.
