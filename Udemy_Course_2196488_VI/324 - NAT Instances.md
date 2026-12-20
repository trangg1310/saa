# Bài 324 – NAT Instance

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **NAT instance** – **đã lỗi thời**; giải pháp tốt hơn là **NAT Gateway** (bài sau), nhưng NAT instance vẫn có thể ra đề.

**NAT = Network Address Translation**. NAT instance cho phép EC2 trong **private subnet** **kết nối Internet**.
- NAT instance phải **launch trong public subnet**, nối public subnet và private subnet.
- Phải **tắt** setting **Source/Destination Check** của EC2.
- NAT instance phải có **Elastic IP cố định**.

### Cách hoạt động
Có server public IP `50.60.4.10`, muốn truy cập từ private subnet:
1. Launch **NAT instance** (có SG riêng) ở **public subnet**, gắn **Elastic IP**.
2. **Sửa route table** của private subnet để gửi traffic từ EC2 private tới **NAT instance**.
3. EC2 private (`10.0.0.20`) gửi request: **source `10.0.0.20`**, **destination `50.60.4.10`**. NAT instance nhận ra request muốn tới nơi khác → chuyển tiếp tới server, nhưng **viết lại gói tin**: destination vẫn `50.60.4.10`, **source thành `12.34.56.78`** – **public IP của NAT instance**.
4. Server trả lời: source là server, destination là public IP của NAT instance. NAT instance biết chuyển cho EC2 nào → gửi lại: source = server, destination = **private IP** của EC2.

Vì IP bị **viết lại**, nên phải **tắt source/destination check** trên NAT instance.

### Nhận xét về NAT instance
- Có **Amazon Linux AMI dựng sẵn** cho NAT, nhưng đã **hết standard support ngày 31/12/2020** → **khuyến nghị dùng NAT Gateway**.
- **Không HA**, không bền bỉ khi cấu hình mặc định → phải tạo **nhiều cái ở nhiều AZ**, có thể dùng **ASG**, script user-data phục hồi… rất phức tạp.
- Instance nhỏ → **bandwidth thấp** hơn instance lớn.
- Phải **tự quản lý Security Group** và rule:
  - **Inbound**: cho phép HTTP/HTTPS từ private subnet; có thể SSH từ mạng nhà;
  - **Outbound**: cho phép HTTP/HTTPS ra Internet.

NAT instance hoạt động, và tốt để hiểu NAT ở mức cao. Nhưng chúng đang biến mất; đề sẽ bắt bạn **chọn giữa NAT instance và NAT Gateway**.

---

## 2. Phân tích & tóm tắt kiến thức

### Luồng NAT
```text
EC2 private (10.0.0.20) ──[src 10.0.0.20 → dst 50.60.4.10]──► NAT instance (public subnet, EIP 12.34.56.78)
NAT viết lại ──[src 12.34.56.78 → dst 50.60.4.10]──► IGW ──► Server
Server ──[src 50.60.4.10 → dst 12.34.56.78]──► NAT ──[→ dst 10.0.0.20]──► EC2 private
```

### Yêu cầu NAT instance

| Yêu cầu | Lý do |
|---|---|
| Ở **public subnet** | Cần route tới IGW |
| **Elastic IP** | IP public cố định |
| **Tắt Source/Destination Check** | Chuyển tiếp gói tin không phải của chính nó |
| Route private: `0.0.0.0/0 → NAT instance` | Đưa traffic qua NAT |
| **Tự quản lý SG** | Cho phép inbound từ private subnet |

### 💡 Mẹo thi SAA
- NAT instance **phải tắt source/dest check** – câu hỏi kinh điển.
- NAT instance **dùng làm bastion host được**, NAT Gateway thì không.
