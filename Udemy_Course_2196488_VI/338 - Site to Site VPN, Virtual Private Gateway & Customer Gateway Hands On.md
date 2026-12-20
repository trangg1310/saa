# Bài 338 – Site-to-Site VPN: Thực hành (tổng quan console)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem cách tạo Site-to-Site VPN trên AWS. Cuộn xuống mục **VPN**:

**1. Customer Gateways:** bước đầu tiên là có **customer gateway** đặt ở on-premises. Tạo: đặt tên, chỉ định **BGP ASN** của thiết bị (nâng cao, không cần biết), **IP address** của giao diện ngoài của thiết bị customer gateway – cách AWS tới được hạ tầng on-prem, và **Certificate ARN** cho phép AWS kết nối an toàn với thiết bị VPN on-prem. Tôi không tạo vì không có hạ tầng on-prem để demo.

**2. Virtual Private Gateways:** tạo **VGW** với **ASN**, nằm ở **phía AWS**.

**3. Site-to-Site VPN connections:** kết nối hai thứ trên → **Create VPN Connection**: target gateway type **Virtual private gateway**, chọn VGW đã tạo, chọn customer gateway đã tạo, nhiều tùy chọn khác về **routing, IPv4, tunnel**… không cần biết → tạo.

Thực hành chi tiết nằm ngoài phạm vi. Với đề thi, chỉ cần biết: để thiết lập Site-to-Site VPN giữa on-prem và AWS, cần **(1) tạo customer gateway**, **(2) tạo virtual private gateway** trên AWS, **(3) kết nối hai cái bằng Site-to-Site VPN connection**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước
```text
1. Customer Gateway: BGP ASN, IP public của thiết bị on-prem (hoặc NAT), (tùy chọn) Certificate ARN
2. Virtual Private Gateway: ASN phía Amazon → Attach to VPC
3. Site-to-Site VPN connection: Target = VGW (hoặc Transit Gateway) + Customer Gateway
   Routing: Static / Dynamic (BGP)
4. Route table: bật Route Propagation từ VGW
5. Cấu hình thiết bị on-prem bằng file cấu hình tải về
```

### Lựa chọn routing

| Kiểu | Ghi chú |
|---|---|
| **Static** | Tự nhập CIDR on-prem |
| **Dynamic (BGP)** | Trao đổi route tự động – cần cho **CloudHub**, failover |
