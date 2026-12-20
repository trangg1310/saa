# Bài 042 – EC2 Instance Connect

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giảng viên muốn giới thiệu một phương án thay thế SSH mà ông thấy dễ hơn nhiều: **EC2 Instance Connect**.

Chọn *My First Instance* → bấm **Connect** ở trên. Có nhiều lựa chọn, kể cả **SSH client** như đã học. Lựa chọn cần xem là **EC2 Instance Connect** – cho phép mở **phiên SSH ngay trên trình duyệt**.

- **Public IP** đã được xác nhận.
- **Username** điền sẵn là `ec2-user` vì AWS đoán ta dùng Amazon Linux 2. Có thể ghi đè, nhưng chỉ chạy nếu là `ec2-user`.
- **Không có tùy chọn SSH key** – vì khi kết nối, AWS sẽ **tự upload một SSH key tạm thời** và thiết lập kết nối. Ta **không cần quản lý SSH key** – rất tiện.

Bấm **Connect** → mở tab mới → nhanh chóng vào Amazon Linux 2, chạy được `whoami`, `ping google.com`… Phiên làm việc nằm trong **trình duyệt** thay vì terminal.

Trong khóa học, khi nói "dùng SSH", bạn có thể dùng terminal (ssh), PuTTY, lệnh ssh trên Windows, hoặc – bất kể Windows, Linux hay Mac – **EC2 Instance Connect**.

### Instance Connect vẫn dựa trên SSH
Thử nghiệm: vào security group → Edit inbound rules → **xóa rule SSH** → lưu. Quay lại thử EC2 Instance Connect → **không kết nối được**, báo lỗi – cần **mở port 22**.

Sửa: thêm lại rule **SSH từ Anywhere IPv4**, lưu. Nếu vẫn không được, có thể do bạn dùng **IPv6** → thêm cả rule **SSH từ Anywhere IPv6**. Đôi khi cần cả hai tùy cấu hình. Kết nối lại → vào được instance.

Giảng viên sẽ dùng EC2 Instance Connect rất nhiều trong khóa học.

---

## 2. Phân tích & tóm tắt kiến thức

| Đặc điểm | EC2 Instance Connect |
|---|---|
| Giao diện | **Trình duyệt** (Console → Connect) |
| SSH key | **Không cần** – AWS đẩy **key tạm thời** (hiệu lực ~60 giây) |
| Yêu cầu | **Port 22** mở trong security group (cho dải IP của dịch vụ Instance Connect, hoặc 0.0.0.0/0 & ::/0) |
| AMI | Có sẵn trên **Amazon Linux 2/2023**, Ubuntu… |
| Quyền | Điều khiển bằng IAM (`ec2-instance-connect:SendSSHPublicKey`) |

### So sánh các cách truy cập
| Cách | Cần key | Cần port 22 | Cần public IP |
|---|---|---|---|
| SSH / PuTTY | Có | Có | Có (hoặc qua bastion) |
| EC2 Instance Connect | Không (tạm thời) | **Có** | Có (hoặc dùng *EC2 Instance Connect Endpoint*) |
| SSM Session Manager (bài 373) | **Không** | **Không** | **Không** |

💡 Nếu Instance Connect lỗi → kiểm tra port 22 cho **cả IPv4 và IPv6**.
