# Bài 080 – ELB: Chứng chỉ SSL/TLS & SNI

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đây là phiên bản đơn giản hóa (thực tế phức tạp hơn nhiều). Dù đã biết SSL/TLS, vẫn nên xem vì có nói về **SNI** và **tích hợp với load balancer**.

### SSL/TLS cơ bản
- **Chứng chỉ SSL** cho phép lưu lượng giữa **client và load balancer được mã hóa khi truyền** – gọi là **in-flight encryption**: dữ liệu khi đi qua mạng được mã hóa, chỉ **người gửi và người nhận** giải mã được.
- **SSL** = **Secure Sockets Layer**, dùng mã hóa kết nối.
- **TLS** = **Transport Layer Security** – phiên bản **mới hơn** của SSL.
- Hiện nay chủ yếu dùng **chứng chỉ TLS**, nhưng mọi người (kể cả giảng viên) vẫn gọi là **SSL** cho dễ hiểu – cố tình gọi sai.
- **Chứng chỉ SSL public** do **Certificate Authorities (CA)** cấp: **Comodo, Symantec, GoDaddy, GlobalSign, DigiCert, Let's Encrypt**…
- Gắn chứng chỉ public vào load balancer → mã hóa kết nối giữa client và LB.
- Khi vào website thấy **ổ khóa (xanh)** → traffic được mã hóa; nếu thấy **dấu đỏ** "không an toàn" → đừng nhập thẻ tín dụng hay thông tin đăng nhập.
- Chứng chỉ có **ngày hết hạn** do bạn đặt và **phải gia hạn định kỳ** để đảm bảo tính xác thực.

### Từ góc độ load balancer
- User kết nối bằng **HTTPS** (S = dùng SSL, được mã hóa, an toàn) qua **internet công cộng** tới load balancer.
- Bên trong, LB thực hiện **SSL certificate termination**.
- Phía sau, LB nói chuyện với EC2 bằng **HTTP** (không mã hóa), nhưng traffic đi trong **VPC** – mạng riêng – nên tương đối an toàn.
- LB dùng **chứng chỉ X.509** (SSL/TLS server certificate).
- Quản lý chứng chỉ trên AWS bằng **ACM (AWS Certificate Manager)**; cũng có thể **upload chứng chỉ riêng** lên ACM.
- **HTTPS listener**:
  - **Phải chỉ định một default certificate**.
  - Có thể thêm **danh sách chứng chỉ tùy chọn** để hỗ trợ **nhiều domain**.
  - Client dùng **SNI (Server Name Indication)** để chỉ định hostname muốn tới.
  - Có thể đặt **security policy** để hỗ trợ các phiên bản SSL/TLS cũ (**legacy clients**).

### SNI – Server Name Indication (rất quan trọng)
SNI giải quyết vấn đề: **làm sao nạp nhiều chứng chỉ SSL lên một web server** để server đó **phục vụ nhiều website**?
- Đây là giao thức mới hơn, yêu cầu **client chỉ ra hostname** của server đích **trong bước SSL handshake ban đầu**. Client nói "tôi muốn kết nối tới website này", server biết **phải nạp chứng chỉ nào**.
- Không phải client nào cũng hỗ trợ.
- **Chỉ hoạt động với ALB, NLB** (thế hệ mới) và **CloudFront**. **Không hoạt động với CLB** (thế hệ cũ).
- → Thấy **nhiều chứng chỉ SSL trên một load balancer** → nghĩ ngay **ALB hoặc NLB**.

**Sơ đồ:** ALB có 2 target group: **www.mycorp.com** và **Domain1.example.com**, routing theo rule dựa trên hostname. ALB có **2 chứng chỉ SSL** tương ứng.
- Client kết nối và nói "tôi muốn **www.mycorp.com**" (phần SNI).
- ALB: "Thấy bạn muốn mycorp.com, để tôi dùng đúng chứng chỉ" → mã hóa traffic → nhờ rule, chuyển tới đúng target group mycorp.com.
- Client khác muốn Domain1.example.com → ALB lấy đúng chứng chỉ và target group tương ứng.

→ Nhờ SNI, có thể có **nhiều target group cho nhiều website khác nhau dùng các chứng chỉ SSL khác nhau**.

### Hỗ trợ chứng chỉ theo loại LB
- **CLB (v1)**: **chỉ một chứng chỉ SSL**. Muốn nhiều hostname với nhiều chứng chỉ → dùng **nhiều CLB**.
- **ALB (v2)**: **nhiều listener với nhiều chứng chỉ SSL**, dùng **SNI**.
- **NLB (v2)**: **nhiều listener với nhiều chứng chỉ SSL**, dùng **SNI**.

---

## 2. Tóm tắt kiến thức

```
Client ──HTTPS (mã hóa, public internet)──> ELB [SSL termination, cert X.509 từ ACM]
       ──HTTP (trong VPC private)──> EC2
```

| | CLB | ALB | NLB |
|---|---|---|---|
| Số chứng chỉ | **1** | **Nhiều** | **Nhiều** |
| SNI | ❌ | ✅ | ✅ |
| Nhiều domain | Cần nhiều CLB | 1 ALB | 1 NLB |

### Mẹo thi SAA
- "Nhiều domain HTTPS trên **một** load balancer" → **ALB/NLB + SNI**.
- SNI cũng dùng với **CloudFront**.
- Quản lý / tự động gia hạn chứng chỉ → **ACM** (bài 303).
- "Hỗ trợ client cũ" → chọn **security policy** phù hợp trên listener.
