# Bài 373 – SSM Session Manager

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Session Manager** là tính năng của **Systems Manager (SSM)**, cho phép mở **secure shell** trên EC2 và **server on-prem** **không cần quyền SSH**, **không cần bastion host**, **không cần SSH key**.
- **Port 22 trên EC2 được đóng** vì không cần SSH → **bảo mật tốt hơn**.

### Cách hoạt động
- EC2 có **SSM Agent**, agent kết nối tới **dịch vụ Session Manager**.
- User truy cập instance **qua Session Manager** và chạy lệnh.
- Hỗ trợ **Linux, macOS, Windows**.
- Gửi **log phiên** tới **S3** hoặc **CloudWatch Logs** để rất an toàn.

### Thực hành
**Launch EC2**: **Amazon Linux 2**, **t2.micro**, **không key pair**, **tắt SSH traffic** → security group **không cho phép gì**: không HTTP, HTTPS, SSH. Vậy mà vẫn dùng được shell qua Session Manager.

Cần **gắn IAM instance profile** để instance nói chuyện với SSM:
- **Create new IAM role** → AWS service **EC2** → policy **AmazonSSMManagedInstanceCore** → tên **DemoEC2RoleForSSM**.
- Đây là điều **bắt buộc** để instance được SSM quản lý và dùng Session Manager.
- Chọn role → launch.

**Systems Manager → Fleet Manager**: mọi EC2 đăng ký với SSM hiện ở đây, gọi là **managed node**. Lúc đầu trống; đợi instance boot → refresh: thấy instance **running**, **SSM Agent online**, nền tảng **Amazon Linux 2**, phiên bản agent…

**Session Manager → Start session**: dù SG của instance có **0 inbound rule**, chọn instance → **Start session** → có **secure shell**:
- `ping google.com` chạy;
- `hostname` → `ip-172-31-1-148`, đúng với **private IP** của instance.

### Ba cách truy cập EC2
1. **Mở port 22**, dùng **SSH key** và lệnh **ssh** từ terminal.
2. **EC2 Instance Connect**: không cần tự quản SSH key (key tạm thời được đẩy lên instance), **nhưng vẫn cần mở port 22**.
3. **Session Manager**: instance có **SSM Agent** (Amazon Linux 2 có sẵn) và **IAM role** cho phép truy cập Systems Manager.

Kết thúc phiên → **lịch sử phiên được lưu** thành log, xem trong **Session history**. Cuối cùng terminate instance.

---

## 2. Phân tích & tóm tắt kiến thức

### So sánh cách truy cập EC2

| | **SSH** | **EC2 Instance Connect** | **SSM Session Manager** |
|---|---|---|---|
| Port 22 inbound | ✅ cần | ✅ cần | ❌ **không cần** |
| SSH key | Tự quản | Tạm thời, tự động | ❌ |
| Bastion cho private subnet | Cần | Cần (hoặc EIC Endpoint) | ❌ (cần đường tới SSM: NAT hoặc **VPC endpoint**) |
| Điều kiện | Key pair | AMI hỗ trợ | **SSM Agent + IAM role `AmazonSSMManagedInstanceCore`** |
| Audit/log phiên | ❌ | Hạn chế | ✅ **S3 / CloudWatch Logs**, CloudTrail |
| On-prem | ✅ | ❌ | ✅ (hybrid activation) |

### 💡 Mẹo thi SAA
- **"Truy cập shell EC2 không mở port 22, không bastion, không SSH key, có log"** → **SSM Session Manager**.
- Instance **không hiện trong Fleet Manager** → thiếu **IAM role**, **agent**, hoặc **đường mạng tới SSM** (private subnet cần VPC endpoints `ssm`, `ssmmessages`, `ec2messages`).
