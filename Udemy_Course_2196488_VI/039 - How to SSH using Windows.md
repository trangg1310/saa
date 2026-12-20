# Bài 039 – SSH vào EC2 từ Windows bằng PuTTY

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Ta sẽ học SSH vào EC2 instance từ Windows. **SSH** là một trong những chức năng quan trọng nhất khi làm việc với AWS: cho phép **điều khiển máy từ xa bằng dòng lệnh**.

Sơ đồ: EC2 chạy Amazon Linux 2, có public IP, security group cho phép SSH **port 22** từ mọi IP → máy Windows kết nối qua internet vào máy và điều khiển bằng dòng lệnh. Ta dùng **PuTTY** – công cụ miễn phí. Lần đầu dùng hơi khó, nhưng sẽ quen.

Bài này dành cho Windows 7, 8 hoặc cũ hơn. Có Windows 10 thì có phương án ở bài sau (cả hai cách đều dùng được, Windows 10 cũng dùng được cách này).

### Cài PuTTY
Tìm "download PuTTY" (client SSH miễn phí cho Windows), chọn **64-bit installer**, cài đặt: Next → Next → Yes.

PuTTY gồm hai ứng dụng: **PuTTY** và **PuTTYgen**.

### Chuyển .pem sang .ppk bằng PuTTYgen (nếu cần)
Nếu chưa tải key ở định dạng **.ppk**:
1. Mở **PuTTYgen** → **Load**.
2. Ở góc dưới phải chọn **All Files** để thấy file `EC2Tutorial.pem` → chọn → báo import thành công.
3. **Save private key** → hỏi về passphrase, chọn **Yes** (không đặt passphrase) → lưu thành `EC2Tutorial.ppk`.

→ Đã chuyển .pem sang .ppk. Nếu đã có .ppk từ trước thì bỏ qua bước này.

### Cấu hình PuTTY
1. Mở **PuTTY**. Ô **Host Name**: dán **public IPv4** của *My First Instance*, giao thức **SSH**. Đặt tên session `EC2 Instance` → **Save**.
   - Nếu mở ngay: chấp nhận cảnh báo host (Accept), nhưng sẽ hiện **login as:** và gõ `ec2-user` thì **không xác thực được** → cần sửa tiếp.
2. Load lại session `EC2 Instance`, sửa **Host Name** thành `ec2-user@<public-ip>` (ec2-user là user có sẵn trên Amazon Linux 2) → Save.
3. Menu trái: **Connection → SSH → Auth** → **Browse** chọn **private key file** `EC2Tutorial.ppk` (vừa tạo bằng PuTTYgen hoặc tải từ console).
4. **Chưa bấm Open** – quay lại mục **Session** → **Save** để lưu profile, khỏi phải làm lại.
5. Bấm **Open** → xác thực bằng `ec2-user` với key → **vào được Amazon Linux 2**.

Từ giờ, khi khóa học nói "SSH", với bạn nghĩa là **PuTTY** vào instance.

Thử lệnh: `whoami` → `ec2-user`; `ping google.com` (Ctrl+C để dừng). Muốn thoát chỉ cần đóng cửa sổ.

Mở lại PuTTY → load `EC2 Instance` → cấu hình (host và SSH Auth) đã được lưu → **Open** là vào thẳng.

---

## 2. Tóm tắt

| Bước | Công cụ | Thao tác |
|---|---|---|
| 1 | — | Tải & cài PuTTY (64-bit) |
| 2 | PuTTYgen | Load `.pem` → Save private key `.ppk` |
| 3 | PuTTY – Session | Host: `ec2-user@<public-ip>`, port 22, SSH |
| 4 | PuTTY – Connection > SSH > Auth | Chọn file `.ppk` |
| 5 | PuTTY – Session | **Save** profile → **Open** |

**Lỗi thường gặp:** timeout (security group chưa mở 22 / sai IP), "No supported authentication methods" (chưa chọn .ppk hoặc sai user), IP đổi sau khi stop/start.
