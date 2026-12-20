# Bài 347 – Dọn dẹp section VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta đã làm rất nhiều trong section này và tạo nhiều thứ có thể **tốn nhiều tiền** nếu để chạy.

- **EC2 instance**: **terminate** hoặc stop. Tôi stop vì có thể cần cho demo sau, nhưng khuyên bạn **terminate hết**.
- **VPC**: chưa xóa được VPC ngay – phải xóa **subnet**, **route table**, **Internet Gateway** (detach rồi xóa), **Egress-only IGW** (xóa).
- **Elastic IP** – **rất, rất quan trọng**: ta đã tạo EIP gắn với **NAT Gateway**. Sau khi xóa NAT Gateway, **nhớ release Elastic IP**.
- **VPC endpoints**: nhớ xóa – **có phí theo giờ**.
- **NAT Gateway**: xóa rồi **release Elastic IP**.
- **Peering connection**: xóa.
- **Network ACL**: xóa nếu cần, nhưng **không tốn tiền**.

Hãy xóa và dọn sạch mọi thứ, nếu không có thể có **bất ngờ vào cuối tháng**.

### Kiểm tra hóa đơn
Cách tốt nhất xem chi phí: **Billing dashboard → Bills → tháng hiện tại**:
- **Elastic Compute Cloud** – ví dụ **NAT Gateway** đã tốn **$1,25**;
- **Route 53** – tốn **$0,70**: tôi quên xóa **hosted zone** – **$0,50/tháng/hosted zone**;
- **VPC** – ví dụ **VPC Reachability Analyzer** cũng tốn chút tiền.

---

## 2. Phân tích & tóm tắt kiến thức

### Checklist dọn dẹp (theo thứ tự)
```text
1. Terminate EC2 (bastion, private, NAT instance)
2. Delete NAT Gateway → Release Elastic IP
3. Delete VPC Endpoints (interface: $/giờ)
4. Delete Peering connection
5. Delete Flow Logs (+ S3 bucket, log group)
6. Detach & delete Internet Gateway, Egress-only IGW
7. Delete subnets, route tables, custom NACL, SG
8. Delete VPC
9. Route 53: xóa hosted zone không dùng ($0.50/tháng)
10. Kiểm tra Billing → Bills
```

### Tài nguyên tốn tiền

| Tài nguyên | Phí |
|---|---|
| **NAT Gateway** | $/giờ + $/GB |
| **Elastic IP** (và mọi public IPv4) | $/giờ |
| **Interface VPC Endpoint** | $/giờ/AZ + $/GB |
| EC2 | $/giờ |
| Route 53 hosted zone | $0.50/tháng |
| Reachability Analyzer | $/phân tích |
| IGW, route table, NACL, SG, Gateway Endpoint | **Miễn phí** |
