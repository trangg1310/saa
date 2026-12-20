# Bài 272 – CloudWatch Network Synthetic Monitor

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **CloudWatch Network Synthetic Monitor**.

Bạn đã kết nối cloud với **data center on-premises** của công ty qua **Direct Connect** hoặc **VPN**, và muốn **phát hiện sự cố mạng** giữa data center và AWS. Đó chính xác là việc Network Synthetic Monitor làm:
- Nhận diện **suy giảm hiệu năng mạng**: **mất gói (packet loss)**, **độ trễ (latency)**, **jitter**.
- **Không cần cài agent**.
- Kiểm tra lưu lượng **ICMP hoặc TCP** trên **IPv4** tới on-premises qua **Direct Connect** hoặc **Site-to-Site VPN**.
- Mọi metric và kết quả được **publish vào CloudWatch Metrics** để có hành động phù hợp.

Ý tưởng: đảm bảo kết nối giữa data center và AWS **hoạt động như mong đợi**, và có thông tin **real-time**.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Mục đích | Giám sát **kết nối hybrid** AWS ↔ on-prem |
| Đo | **Packet loss**, **latency**, **jitter** |
| Giao thức | **ICMP / TCP**, IPv4 |
| Đường truyền | **Direct Connect**, **Site-to-Site VPN** |
| Agent | **Không cần** |
| Kết quả | **CloudWatch Metrics** (→ alarm) |

### 💡 Mẹo thi SAA
- **"Giám sát chất lượng mạng giữa VPC và data center qua DX/VPN, không cài agent"** → **CloudWatch Network Synthetic Monitor**.
