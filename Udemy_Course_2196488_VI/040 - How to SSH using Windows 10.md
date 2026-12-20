# Bài 040 – SSH vào EC2 từ Windows 10

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trên Windows 10 có thể dùng lệnh **ssh**. Mở **Windows PowerShell**, gõ `ssh` – nếu hiện hướng dẫn sử dụng là lệnh có sẵn. Cũng có thể dùng **Command Prompt**. Nếu không có lệnh ssh, bạn phải dùng **PuTTY** như bài trước. Giảng viên dùng PowerShell.

### Đi tới thư mục chứa key
Hiện đang ở `C:\Users\stephanemaarek`, `ls` không thấy file pem vì nó ở Desktop → `cd .\Desktop` → `ls` thấy `EC2Tutorial.pem` (và có thể cả .ppk – không liên quan, chỉ dành cho PuTTY). File cần dùng là **EC2Tutorial.pem**.

Đảm bảo security group mở **port 22**.

### Lệnh SSH (giống Mac)
```powershell
ssh -i EC2Tutorial.pem ec2-user@<public-ip>
```
Mẹo: gõ `EC2` rồi nhấn **Tab** để tự hoàn thành tên file (nhấn Tab nữa để chuyển giữa .ppk và .pem).

Lệnh nghĩa là: vào IP này với user `ec2-user` (vì dùng Amazon Linux 2) bằng key này. Enter → hỏi tính xác thực của host → **yes** → đã vào máy.

### Sửa lỗi quyền file (permission) trên Windows
Đôi khi gặp lỗi quyền với file key. Cách sửa:
1. Chuột phải file `.pem` → **Properties** → tab **Security** → **Advanced**.
2. Đảm bảo **Owner** là **chính bạn**. Nếu không: **Change** → nhập tên user của bạn → Check Names → OK.
3. **Disable inheritance** → chọn **Remove all inherited permissions from this object**.
4. **Add** → chọn principal là chính bạn → cấp **Full control** → OK.
5. Kết quả: trong tab Security chỉ còn **một mình bạn** với toàn quyền (bỏ SYSTEM, Administrators…).

Sau đó chạy lại lệnh sẽ không còn lỗi quyền, và cũng không bị hỏi yes/no nữa.

Cũng có thể chạy cùng lệnh trong **Command Prompt** (nhớ `cd` vào Desktop trước, nếu không sẽ không chạy).

Thoát: gõ `exit` hoặc **Ctrl+D**.

---

## 2. Tóm tắt

```powershell
cd $HOME\Desktop
ssh -i EC2Tutorial.pem ec2-user@<public-ip>
```

| Vấn đề | Cách xử lý |
|---|---|
| Không có lệnh `ssh` | Bật *OpenSSH Client* trong Optional Features, hoặc dùng PuTTY |
| Lỗi *bad permissions / unprotected key* | Properties → Security → Advanced: owner = bạn, disable inheritance, chỉ bạn có Full control |
| Không tìm thấy file | `cd` đúng thư mục chứa `.pem` |
| Timeout | Kiểm tra security group port 22 & public IP |

Tương đương lệnh `chmod 0400` trên Linux/Mac (dòng lệnh thay thế):
```powershell
icacls EC2Tutorial.pem /inheritance:r /grant:r "$($env:USERNAME):(R)"
```
