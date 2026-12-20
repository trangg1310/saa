# Bài 038 – SSH vào EC2 từ Linux hoặc Mac

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ ta sẽ SSH vào EC2 instance từ máy Linux hoặc Mac. **SSH** là một chức năng quan trọng bậc nhất khi làm việc với AWS: nó cho phép **điều khiển máy/máy chủ từ xa bằng terminal (dòng lệnh)**.

**Sơ đồ:** EC2 chạy Amazon Linux 2 có **public IP**. Security group đã cho phép **port 22** (SSH). Từ laptop, ta truy cập qua internet, đi qua port 22 vào EC2. Dòng lệnh của ta sẽ giống như đang ở **bên trong** máy đó.

### Chuẩn bị file key
- File `EC2 Tutorial.pem` đã tải về: **bỏ dấu cách** trong tên (kể cả file .ppk) → `EC2Tutorial.pem`.
- Đặt vào thư mục bạn muốn, ví dụ `aws-course`.

### Lấy thông tin instance
- Trang instance → copy **Public IPv4 address**.
- Tab **Security**: phải có rule **port 22 từ 0.0.0.0/0**. Nếu thiếu, vào security group thêm vào.

### Thử SSH
```bash
ssh ec2-user@<public-ip>
```
- `ec2-user` là user **có sẵn** trên Amazon Linux 2 AMI.
- `@<IP>` là public IP của instance.

→ Lỗi **"Too many authentication failures"** – vì chưa chỉ định key. (Bạn có thể gặp lỗi khác.)

### Di chuyển tới đúng thư mục
Terminal phải đứng **đúng thư mục chứa file .pem**:
- `ls` – liệt kê file; nếu thấy `EC2Tutorial.pem` là đúng chỗ.
- `pwd` – xem đang ở đâu (vd. `/Users/stephanemaarek`).
- `cd ..` – lên một cấp; `cd aws-course` – vào thư mục aws-course.

### SSH với key
```bash
ssh -i EC2Tutorial.pem ec2-user@<public-ip>
```
→ Lỗi **"UNPROTECTED PRIVATE KEY FILE"** – phải đổi quyền file:
```bash
chmod 0400 EC2Tutorial.pem
```
Chạy lại lệnh SSH → **đăng nhập thành công**. Nếu được hỏi có tin tưởng host không (yes/no), gõ **yes**.

Giờ prompt hiển thị `ec2-user@<ip>` → mọi lệnh đều chạy **trên instance Amazon Linux 2**. Thử:
- `whoami` → `ec2-user`
- `ping google.com` → Google phản hồi (Ctrl+C để dừng).

Thoát: gõ `exit` hoặc **Ctrl+D**.

Muốn vào lại: `ssh -i EC2Tutorial.pem ec2-user@<public-ip>` (ở đúng thư mục). Nhớ: nếu **stop rồi start** instance, **public IP có thể đổi** → cập nhật IP trong lệnh.

---

## 2. Tóm tắt các lệnh

```bash
cd ~/aws-course                       # tới thư mục chứa key
chmod 0400 EC2Tutorial.pem            # chỉ chủ sở hữu được đọc key
ssh -i EC2Tutorial.pem ec2-user@<public-ip>
whoami                                # ec2-user
exit                                  # thoát
```

### Xử lý lỗi thường gặp
| Lỗi | Nguyên nhân / Cách sửa |
|---|---|
| **Connection timed out** | Security group chưa mở port 22 / sai IP |
| Too many authentication failures / Permission denied (publickey) | Chưa dùng `-i key` hoặc sai key / sai user |
| UNPROTECTED PRIVATE KEY FILE | Chạy `chmod 0400 <key>.pem` |
| No such file | Sai thư mục hoặc tên file có dấu cách |
| Không vào được sau khi stop/start | Public IP đã đổi |

### Username theo AMI
Amazon Linux: `ec2-user` · Ubuntu: `ubuntu` · Debian: `admin` · RHEL: `ec2-user`
