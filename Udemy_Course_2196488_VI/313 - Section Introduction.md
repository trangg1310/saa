# Bài 313 – Giới thiệu section VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ ta học **VPC** – **xương sống** của mọi thứ đã làm trong khóa học, nhưng lần này sẽ **hệ thống hóa** lại.

Nhìn sơ đồ VPC đầy đủ: nếu bạn hiểu hết mọi thứ trong đó thì có thể bỏ qua section này. Nhưng nếu chưa (và tôi nghĩ bạn chưa) thì đừng sợ – ta sẽ đi **từng bước**, học mọi khái niệm, và **dựng một VPC từ đầu**.

**Lưu ý chi phí:** section này sẽ tạo vài thứ **tốn tiền**, ví dụ **NAT Gateway**… Nên làm section **trong một lần**, hoặc trong hai ngày, theo đúng phần thực hành, rồi **xóa hết tài nguyên** sau đó.

Đừng sợ – nội dung nhiều, nhưng ta đi từng bước. Tôi cũng mất thời gian mới hiểu và làm chủ VPC, và đã cố trình bày theo cách tốt nhất.

---

## 2. Phân tích & tóm tắt kiến thức

### Lộ trình section VPC

| Nhóm | Bài |
|---|---|
| Nền tảng | CIDR, IP private/public, Default VPC, VPC, Subnet |
| Kết nối Internet | **Internet Gateway**, **Route Table**, **Bastion Host**, **NAT Instance**, **NAT Gateway** (+ Regional NAT GW) |
| Bảo mật | **NACL vs Security Group** |
| Kết nối VPC & dịch vụ | **VPC Peering**, **VPC Endpoints**, **Flow Logs** |
| Hybrid | **Site-to-Site VPN**, **Direct Connect**, **Transit Gateway** |
| Khác | Traffic Mirroring, **IPv6**, **Egress-only IGW**, chi phí mạng, Network Firewall |

### Chi phí cần lưu ý khi thực hành
- **NAT Gateway**: tính theo giờ + GB xử lý.
- **Public IPv4**: tính phí từ 2024.
- **Elastic IP** không gắn: tính phí.
→ **Xóa ngay** sau khi làm xong.
