# Bài 033 – Thực hành: Tạo EC2 Instance với User Data để chạy Website

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trong bài này ta sẽ khởi chạy **EC2 instance đầu tiên chạy Amazon Linux** bằng Console. Ta sẽ xem tổng quan các tham số khi khởi chạy (có rất nhiều, nhưng học những cái quan trọng nhất), rồi chạy một **web server** trực tiếp trên instance nhờ đoạn code truyền vào gọi là **user data**. Cuối cùng học cách **start, stop và terminate** instance.

### Các bước khởi chạy
Vào **EC2 Console** → **Instances** → **Launch instances**.

**1. Name and tags:** đặt tên `My First Instance` (đây là **name tag**). Có thể thêm tag khác nhưng không cần.

**2. AMI (Application and OS Image):** chọn **base image** – hệ điều hành của instance. Có cả catalog để tìm, nhưng ta dùng **Quick Start**: chọn **Amazon Linux 2 AMI** (do AWS cung cấp, **free tier eligible**), kiến trúc **64-bit (x86)**. Sau này bạn có thể tự tạo AMI riêng.

**3. Instance type:** khác nhau về số CPU, bộ nhớ và giá. Chọn **t2.micro** – free tier eligible, nên chạy một instance cả tháng vẫn miễn phí. (t1.micro cũng free tier nhưng là thế hệ cũ.) Có link để so sánh các instance type.

**4. Key pair:** cần nếu dùng **SSH** để truy cập instance (khóa học sẽ dùng SSH). Tạo key pair mới tên `EC2 Tutorial`:
- Loại: **RSA**.
- Định dạng: **.pem** cho Mac, Linux, **Windows 10+**; **.ppk** cho Windows 7/8 (dùng với **PuTTY**).
- Tạo xong, file key được **tải về ngay** và được chọn tự động.

**5. Network settings:** giữ mặc định; instance sẽ có **public IP**. Một **Security Group** gắn vào instance để kiểm soát lưu lượng vào/ra. Security group đầu tiên tên **launch-wizard-1** (do console tạo). Thêm rule:
- ✅ Allow **SSH** traffic from **Anywhere**.
- ✅ Allow **HTTP** traffic from the internet (vì sẽ chạy web server).
- ❌ Không cần HTTPS.

**6. Storage:** **8 GB gp2** root volume, giữ nguyên (free tier cho tới **30 GB EBS General Purpose SSD**). Ở chế độ Advanced, chú ý **Delete on termination = Yes** (mặc định) → khi terminate instance thì volume cũng bị xóa.

**7. Advanced details:** bỏ qua Spot, IAM instance profile… kéo xuống cuối tới **User data**. Đây là nơi truyền script để instance chạy ở **lần khởi động đầu tiên và chỉ lần đầu**. Copy toàn bộ file `ec2-user-data.sh` (trong thư mục code EC2 fundamentals của khóa học) và dán vào. Script sẽ cập nhật hệ thống, cài web server **httpd**, rồi ghi một file HTML. Bạn không cần biết code – chỉ để minh họa.

**8. Summary:** chạy 1 instance. Free tier: 12 tháng đầu, **750 giờ t2.micro/tháng** (nếu Region không có t2.micro thì là **t3.micro**), 30 GB EBS… → **Launch instance**.

### Sau khi khởi chạy
View all instances → refresh: trạng thái **pending**, khoảng 10–15 giây sau **running**. Đây là sức mạnh của cloud: tạo 1 hay 100 instance trong chưa tới 10 giây mà không sở hữu máy chủ nào.

Thông tin instance:
- **Instance ID** – định danh duy nhất.
- **Public IPv4 address** – dùng để truy cập từ internet.
- **Private IPv4 address** – truy cập nội bộ trong mạng AWS (private).
- Instance type t2.micro, AMI Amazon Linux 2, key pair EC2 Tutorial.
- Tab **Security**: security group launch-wizard-1, inbound rule **port 22** và **port 80** mở cho mọi nơi; outbound cho phép mọi lưu lượng đi ra (để instance truy cập internet). Nếu không giống vậy, làm lại từ đầu vì có thể sót bước.
- Tab **Storage**: 1 volume 8 GB.

### Truy cập website
Copy public IPv4 → mở trình duyệt. ⚠️ Phải dùng **`http://<IP>`**, **không phải https** – nếu https sẽ quay vòng vô tận. Kết quả: **"Hello World from 172-31-33-135"** – IP hiển thị là **private IP** (do script tự in ra), còn ta truy cập bằng public IP. Nếu vào quá nhanh có thể chưa thấy gì – đợi vài phút rồi refresh.

### Stop / Terminate / Start
- **Stop instance**: Instance state → Stop. Instance chạy càng lâu càng tốn tiền; khi **stop, AWS không tính tiền instance** (dữ liệu vẫn giữ trên volume, volume vẫn tính phí lưu trữ). Website không truy cập được nữa.
- **Terminate instance**: xóa hẳn instance – có cảnh báo; trong cloud việc tạo rồi xóa instance rất bình thường. (Đừng terminate vì ta còn dùng.)
- **Start instance**: chạy lại → pending → running. Truy cập IP cũ → không được! Vì **public IP đã đổi** (từ `54.x` sang `3.250.x`). Khi **stop rồi start**, AWS **có thể đổi public IPv4**; còn **private IPv4 luôn giữ nguyên**. Copy IP mới, dùng `http://` → truy cập lại được.

Vậy là ta đã khởi chạy EC2 instance đầu tiên, web server đầu tiên trên cloud, và thấy được sức mạnh của cloud chỉ qua vài lời gọi API (start/stop…).

---

## 2. Phân tích & tóm tắt kiến thức

### Script User Data (tham khảo)
```bash
#!/bin/bash
# Use this for your user data (script from top to bottom)
# install httpd (Linux 2 version)
yum update -y
yum install -y httpd
systemctl start httpd
systemctl enable httpd
echo "<h1>Hello World from $(hostname -f)</h1>" > /var/www/html/index.html
```

### Tóm tắt các tham số khi Launch
| Tham số | Giá trị trong bài |
|---|---|
| Name | My First Instance |
| AMI | Amazon Linux 2 (x86_64) |
| Instance type | t2.micro (free tier) |
| Key pair | EC2 Tutorial (.pem / .ppk) |
| Security Group | launch-wizard-1: SSH 22 + HTTP 80 từ 0.0.0.0/0 |
| Storage | 8 GB gp2, Delete on termination = Yes |
| User data | Cài httpd + trang Hello World |

### Vòng đời instance
| Trạng thái | Tính phí instance? | Dữ liệu EBS | Public IP |
|---|---|---|---|
| Running | Có | Giữ | Có |
| Stopped | **Không** (EBS vẫn tính phí lưu trữ) | **Giữ** | **Mất – đổi khi start lại** |
| Terminated | Không | **Xóa** root volume (nếu Delete on termination) | Mất |

### Mẹo thi & lưu ý
- **Public IP thay đổi khi stop/start**; **private IP giữ nguyên** → cần IP cố định thì dùng **Elastic IP** (bài 047).
- `Delete on termination` mặc định **bật** cho root volume, **tắt** cho volume gắn thêm.
- Truy cập web phải dùng **http://** khi chưa cấu hình HTTPS.
- Nhớ **stop/terminate** khi không dùng để tránh vượt free tier.
