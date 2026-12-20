# Bài 306 – AWS Shield: Chống DDoS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Shield** – dịch vụ bảo vệ khỏi **tấn công DDoS**.

**DDoS là gì?** **Distributed Denial of Service** – hạ tầng đột nhiên nhận **rất nhiều request cùng lúc** từ rất nhiều máy tính khắp thế giới, nhằm **làm quá tải** hạ tầng → không phục vụ được người dùng thật.

### AWS Shield Standard
- **Miễn phí**, **bật sẵn** cho mọi khách hàng AWS.
- Bảo vệ khỏi tấn công như **SYN flood**, **UDP flood**, **reflection attack**, và các tấn công **Layer 3 / Layer 4** khác.

### AWS Shield Advanced
- Dịch vụ giảm thiểu DDoS **tùy chọn**, khoảng **$3.000/tháng/organization**.
- Bảo vệ khỏi DDoS **tinh vi hơn** trên **Amazon EC2, Elastic Load Balancing, CloudFront, Global Accelerator, Route 53**.
- Truy cập **24/7** tới **đội ứng phó DDoS của AWS (DRT/SRT)** – có người hỗ trợ khi bị tấn công.
- **Bảo vệ khỏi phí tăng vọt** phát sinh do bị tấn công (cost protection).
- **Tự động giảm thiểu DDoS tầng ứng dụng**: tự **tạo, đánh giá, triển khai WAF rule** để giảm thiểu tấn công **Layer 7**.

---

## 2. Phân tích & tóm tắt kiến thức

| | **Shield Standard** | **Shield Advanced** |
|---|---|---|
| Giá | **Miễn phí**, bật sẵn | **~$3.000/tháng/organization** (cam kết 1 năm) |
| Bảo vệ | **Layer 3/4**: SYN/UDP flood, reflection | DDoS **tinh vi hơn**, cả **Layer 7** |
| Tài nguyên | Mọi khách hàng | **EC2 (Elastic IP), ELB, CloudFront, Global Accelerator, Route 53** |
| Hỗ trợ | – | **24/7 Shield Response Team (SRT)** |
| Chi phí do tấn công | – | **Cost protection** (hoàn phí scaling) |
| Layer 7 | – | **Tự động tạo WAF rule** |

### 💡 Mẹo thi SAA
- **"Bảo vệ DDoS miễn phí"** → **Shield Standard** (đã bật).
- **"Cần đội ứng phó DDoS 24/7, bảo vệ chi phí, DDoS phức tạp"** → **Shield Advanced**.
