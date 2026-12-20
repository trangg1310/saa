# Bài 048 – Thực hành Private, Public & Elastic IP

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Public IP vs Private IP khi SSH
Instance có **public IPv4** – dùng để SSH, chạy tốt. Khi đã vào, prompt hiển thị **private IP** làm hostname. Nhưng nếu thoát ra và SSH bằng **private IPv4** → **không chạy**. Vì private IPv4 thuộc mạng riêng, mà ta **không kết nối với mạng riêng của AWS** – ta chỉ kết nối tới AWS qua internet. Vì vậy phải dùng **public IP** – cho phép truy cập AWS từ mạng công cộng (internet).

### Quan sát khi Stop/Start
Lưu lại public IPv4 hiện tại → **Stop** instance → **Start** (khác với **Reboot** – phải stop rồi start mới thấy public IP đổi). Vài giây sau có **public IPv4 mới**, khác IP cũ.
- SSH bằng IP cũ → không tới đâu.
- SSH bằng IP mới → vào được.
- **Private IP không đổi.**

### Dùng Elastic IP để giữ IP cố định
Menu trái → **Elastic IPs** → **Allocate Elastic IP address** (từ pool IPv4 của Amazon). Ta sở hữu IP này trong thời gian thuê; gắn vào instance thì instance giữ IP này chừng nào còn gắn.

💰 **Lưu ý giá IPv4:** hiện nay AWS tính phí **mọi public IPv4** – dù là public IP thường hay Elastic IP, **dù dùng hay không dùng** – khoảng **$0.005/giờ ≈ $3.6/tháng**. Vì vậy hãy **terminate instance và release Elastic IP** khi không dùng. Tài khoản mới (free tier) có **750 giờ/tháng public IPv4 miễn phí** – nhớ terminate instance để không vượt.

**Gắn Elastic IP:** chọn Elastic IP → **Actions → Associate Elastic IP address** → Resource type: **Instance** (hoặc network interface) → chọn instance đang chạy và **private IP** (chỉ có một) → **Associate**.

Quay lại instance, refresh: **public IPv4 = Elastic IP**; trường **Elastic IP addresses** cũng hiển thị địa chỉ này (bấm vào sẽ sang console Elastic IP).

Kiểm tra: SSH bằng IP cũ không được, bằng Elastic IP thì được.

**Stop instance:** ở trạng thái stopped **vẫn có public IPv4** vì Elastic IP vẫn gắn. **Start lại**: Elastic IP vẫn gắn, **public IPv4 không đổi** → SSH bằng đúng lệnh cũ vẫn chạy.

### Dọn dẹp
1. Elastic IP → **Disassociate** (gỡ khỏi instance).
2. **Release Elastic IP address** để không bị tính phí.
3. Refresh instance → nhận **public IPv4 mới** (vì đã gỡ Elastic IP).
4. **Terminate** instance (nếu xong bài).

---

## 2. Tóm tắt kiến thức

### Các bước
| Bước | Thao tác |
|---|---|
| 1 | SSH bằng private IP → **thất bại** |
| 2 | Stop → Start → public IP **đổi**, private IP **giữ** |
| 3 | **Allocate** Elastic IP |
| 4 | **Associate** với instance |
| 5 | Stop/Start → IP **không đổi** |
| 6 | **Disassociate** → **Release** |

### Lưu ý chi phí
- **Từ 1/2/2024**, AWS tính phí **$0.005/giờ** cho **mọi public IPv4** (kể cả đang dùng).
- Free tier: **750 giờ/tháng** public IPv4 trong 12 tháng đầu.
- Elastic IP **đã allocate mà không dùng** vẫn tốn tiền → luôn **Release**.

### Thi SAA
- **Reboot** không đổi public IP; **Stop/Start** thì đổi.
- Elastic IP gắn vào **instance** hoặc **ENI** (network interface – bài 051).
