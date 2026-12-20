# Bài 081 – Thực hành chứng chỉ SSL trên ELB

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem cách bật chứng chỉ SSL trên **ALB** và **NLB**.

### Trên ALB
Thêm một **listener**:
- Protocol **HTTPS**, port mặc định **443**.
- Action: nếu client dùng port 443 HTTPS → **forward tới target group** cụ thể.
- **Secure listener settings**:
  - **Security policy**: cách thương lượng chứng chỉ – tùy nhu cầu tương thích ngược với phiên bản SSL/TLS cũ; có thể để mặc định.
  - **Nguồn chứng chỉ SSL/TLS**:
    - **From ACM** (AWS Certificate Manager) – giảng viên hiện chưa có chứng chỉ nào.
    - **From IAM** – **không khuyến nghị**.
    - **Import** – dán **private key**, **certificate body** và **certificate chain** (nếu cần) → chứng chỉ sẽ được **import trực tiếp vào ACM**.

### Trên NLB
Quy trình tương tự: vào NLB → **Listeners** → thêm listener **TLS** → forward tới target group demo.
- **Security policy**: chọn policy mong muốn.
- **Nguồn chứng chỉ**: ACM, IAM hoặc Import.
- **ALPN (Application-Layer Protocol Negotiation)**: thiết lập TLS nâng cao, không đi sâu.

---

## 2. Tóm tắt

| | ALB | NLB |
|---|---|---|
| Listener | **HTTPS : 443** | **TLS** |
| Security policy | Có | Có |
| Nguồn chứng chỉ | **ACM** (khuyến nghị), IAM, Import | **ACM**, IAM, Import |
| Tùy chọn thêm | Thêm nhiều cert (SNI) | **ALPN** |

💡 Dùng **ACM** để được cấp chứng chỉ public **miễn phí** và **tự động gia hạn** (khi xác thực bằng DNS). Chứng chỉ import thì phải tự gia hạn.
