# Bài 032 – EC2 cơ bản

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bắt đầu với EC2 – nơi ta sẽ tạo website đầu tiên trên AWS.

**Amazon EC2 là gì?** EC2 là một trong những dịch vụ phổ biến nhất của AWS, được dùng ở khắp nơi. EC2 là viết tắt của **Elastic Compute Cloud**, là cách làm **Infrastructure as a Service (IaaS)** trên AWS.

EC2 không chỉ là một dịch vụ mà gồm nhiều thành phần:
- Thuê **máy ảo** → gọi là **EC2 instances**.
- Lưu dữ liệu trên **ổ đĩa ảo** → **EBS volumes**.
- Phân phối tải giữa các máy → **Elastic Load Balancer (ELB)**.
- Mở rộng dịch vụ → **Auto Scaling Group (ASG)**.

Tất cả sẽ được học chi tiết. Biết dùng EC2 là **nền tảng** để hiểu cách cloud hoạt động, vì cloud là khả năng thuê tài nguyên tính toán **theo nhu cầu (on demand)** – và EC2 chính là thế.

### Các tùy chọn khi tạo EC2 instance
- **Hệ điều hành**: Linux (phổ biến nhất), Windows, hoặc macOS.
- **Sức mạnh tính toán**: bao nhiêu CPU/core.
- **RAM**: bao nhiêu bộ nhớ.
- **Lưu trữ**: gắn qua mạng (**EBS** hoặc **EFS**) hay gắn phần cứng (**EC2 Instance Store**) – có section riêng về storage.
- **Mạng**: card mạng nhanh cỡ nào, loại public IP nào.
- **Firewall**: quy tắc tường lửa → **Security Group**.
- **Bootstrap script**: script cấu hình instance ở lần khởi động đầu → **EC2 User Data**.

Có rất nhiều tùy chọn (các chứng chỉ cấp cao còn nhiều hơn), nhưng cốt lõi là: bạn có thể chọn gần như mọi cấu hình máy ảo và thuê nó từ AWS **trong chớp mắt** – đó là sức mạnh của cloud.

### EC2 User Data – Bootstrapping
**Bootstrapping** nghĩa là chạy lệnh khi máy khởi động. Script User Data **chỉ chạy một lần, ở lần khởi động đầu tiên**, sau đó không chạy lại.

Mục đích: **tự động hóa các tác vụ lúc boot**, ví dụ:
- Cài bản cập nhật,
- Cài phần mềm,
- Tải các file chung từ internet,
- Bất cứ thứ gì bạn nghĩ ra.

Nhưng script càng nhiều việc thì instance càng phải làm nhiều lúc khởi động. Lưu ý: **User Data chạy với quyền root**, nên mọi lệnh đều có quyền `sudo`.

---

## 2. Phân tích & tóm tắt kiến thức

### Hệ sinh thái EC2
| Thành phần | Vai trò |
|---|---|
| EC2 Instance | Máy chủ ảo |
| EBS Volume | Ổ đĩa mạng gắn vào instance |
| ELB | Cân bằng tải |
| ASG | Tự động tăng/giảm số instance |

### Cấu hình EC2 – các lựa chọn
OS · CPU · RAM · Storage (EBS/EFS/Instance Store) · Network (card, public IP) · Security Group · User Data

### EC2 User Data – nhớ cho thi
- Chạy **1 lần** ở **lần khởi động đầu tiên**.
- Chạy với **root**.
- Dùng để cài đặt / cập nhật / cấu hình tự động.
- Khác với **AMI** (bài 060): AMI là "đóng gói sẵn" để khởi động nhanh hơn; User Data là cài lúc boot (chậm hơn nhưng linh hoạt).
