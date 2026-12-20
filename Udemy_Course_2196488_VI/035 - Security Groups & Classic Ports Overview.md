# Bài 035 – Security Groups & các Port phổ biến

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Hãy nói về **tường lửa (firewall)** quanh EC2 instance. Ta đã cấu hình sơ qua ở bài trước, nhưng **Security Group** là nền tảng của bảo mật mạng trên AWS. Chúng kiểm soát lưu lượng được phép **vào** và **ra** khỏi EC2 instance.

Security group rất đơn giản: **chỉ chứa rule Allow (cho phép)**. Ta chỉ nói cái gì được vào, được ra. Rule có thể tham chiếu theo **địa chỉ IP** (máy tính của bạn ở đâu) hoặc theo **security group khác** – các security group có thể tham chiếu lẫn nhau.

Ví dụ: ta ở máy tính trên internet công cộng, muốn truy cập EC2 instance. Ta tạo security group quanh instance (là firewall), rồi đặt rule: **inbound** (từ ngoài vào instance) có được phép không, và **outbound** (instance nói chuyện ra internet) có được phép không.

### Chi tiết
Security group là firewall cho EC2 instance, điều tiết:
- Truy cập vào **port**.
- **Dải IP** được phép – IPv4 hoặc IPv6.
- Lưu lượng **inbound** (từ ngoài vào) và **outbound** (từ instance ra).

Một rule gồm: **Type**, **Protocol** (TCP), **Port range** (cổng lưu lượng đi qua), **Source** (dải IP). `0.0.0.0/0` nghĩa là **mọi nơi**, còn dạng `x.x.x.x/32` nghĩa là **đúng một IP**.

Sơ đồ: instance có 1 security group với inbound và outbound rules. Máy của ta được phép vào port 22 → lưu lượng đi qua. Máy người khác (IP khác) cố truy cập → bị firewall chặn → **timeout**. Outbound: mặc định mọi security group **cho phép mọi lưu lượng đi ra**, nên instance khởi tạo kết nối tới website nào cũng được.

### Những điều cần biết
- Security group **gắn được vào nhiều instance**; một instance cũng **có thể có nhiều security group** – không phải quan hệ 1-1.
- Security group **bị khóa theo tổ hợp Region/VPC**: sang Region khác hoặc VPC khác phải tạo lại.
- Security group **nằm bên ngoài EC2**: nếu lưu lượng bị chặn, instance **thậm chí không thấy nó**. Nó không phải ứng dụng chạy trên EC2 mà là firewall bên ngoài.
- Lời khuyên: nên duy trì **một security group riêng cho SSH**, vì SSH thường phức tạp nhất và cần làm đúng.
- Nếu ứng dụng **không truy cập được – bị timeout** → lỗi **security group**. Kết nối cứ treo chờ mãi → gần như chắc là security group.
- Nếu nhận lỗi **connection refused** → security group **đã cho qua**, lưu lượng tới được nhưng **ứng dụng lỗi** hoặc chưa chạy.
- Mặc định: **mọi inbound bị chặn**, **mọi outbound được cho phép**.

### Tham chiếu security group từ security group khác (nâng cao)
Instance có **Security Group 1**, inbound rule cho phép **SG1** và **SG2**. Tại sao? Nếu một instance khác gắn **SG2**, nhờ rule đó nó kết nối thẳng tới instance đầu trên port đã định. Instance khác gắn **SG1** cũng được phép giao tiếp. **Bất kể IP** của các instance, miễn gắn đúng security group là giao tiếp được – không phải nghĩ về IP. Instance gắn **SG3** không được cho phép trong inbound của SG1 → **bị từ chối**. Mẫu này rất phổ biến khi dùng **load balancer**.

### Các port cần biết khi thi
| Port | Giao thức | Dùng để |
|---|---|---|
| **22** | **SSH** (Secure Shell) | Đăng nhập **EC2 Linux** |
| **21** | **FTP** | Upload file lên file share |
| **22** | **SFTP** | Upload file an toàn qua SSH |
| **80** | **HTTP** | Truy cập website không bảo mật |
| **443** | **HTTPS** | Truy cập website bảo mật (chuẩn hiện nay) |
| **3389** | **RDP** (Remote Desktop Protocol) | Đăng nhập **EC2 Windows** |

---

## 2. Phân tích & tóm tắt kiến thức

### Đặc điểm Security Group
| Thuộc tính | Giá trị |
|---|---|
| Loại rule | **Chỉ Allow** (không có Deny) |
| Trạng thái | **Stateful** – lưu lượng trả về tự động được phép (học kỹ ở bài NACL 329) |
| Inbound mặc định | **Chặn tất cả** |
| Outbound mặc định | **Cho phép tất cả** |
| Phạm vi | Theo **Region + VPC** |
| Quan hệ | N–N với instance (thực chất gắn vào ENI) |
| Source | CIDR IPv4/IPv6, **security group khác**, prefix list |

### Chẩn đoán lỗi (rất hay ra thi)
| Hiện tượng | Nguyên nhân |
|---|---|
| **Timeout** | **Security group** (hoặc NACL/route) chặn |
| **Connection refused** | SG cho qua, **ứng dụng** lỗi/không chạy |

### Mẹo thi
- Cho phép instance sau Load Balancer chỉ nhận lưu lượng từ LB → inbound **source = security group của LB** (bài ALB).
- Thuộc lòng: **22 SSH/SFTP, 21 FTP, 80 HTTP, 443 HTTPS, 3389 RDP**.
