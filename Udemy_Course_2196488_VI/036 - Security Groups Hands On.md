# Bài 036 – Thực hành Security Groups

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Instance đã chạy, giờ xem security groups. Có thể xem nhanh qua tab **Security** của instance (thấy security group gắn vào, inbound và outbound rules), nhưng ta vào trang đầy đủ: menu trái **Network & Security → Security Groups**.

Hiện có **2 security group**:
- **default** – tạo sẵn mặc định.
- **launch-wizard-1** – tạo khi khởi chạy instance.

Security group có **ID** (giống instance có ID).

### Inbound rules
Inbound là rule cho phép kết nối **từ ngoài vào** instance. Bấm **Edit inbound rules**:
1. **SSH**, port **22**, từ **Anywhere** (`0.0.0.0/0`).
2. **HTTP**, port **80**, từ Anywhere → rule này là thứ cho phép ta truy cập web server.

**Kiểm chứng:** xóa rule port 80 và lưu → chỉ còn port 22. Refresh trang web → **quay vòng mãi** → không truy cập được.

💡 **Mẹo rất quan trọng:** khi gặp **timeout** (cứ cố kết nối mãi không thành công rồi thất bại) khi kết nối tới EC2 – SSH bị timeout, HTTP bị timeout, bất cứ kết nối gì bị timeout – thì **100% là do security group**. Hãy kiểm tra lại rule.

**Sửa:** thêm lại rule **HTTP** (tự điền port 80), source **Anywhere IPv4** (`0.0.0.0/0`), lưu → refresh trang → chạy lại bình thường.

Có thể thêm bất kỳ rule nào:
- Chỉ định **port** hoặc **dải port**, ví dụ 443; hoặc chọn nhanh **Type** từ dropdown (HTTPS → 443 tự động).
- Chỉ định **Source**: CIDR tùy chỉnh, **Anywhere**, **security group**, **prefix list** (học sau). Hoặc chọn **My IP** để chỉ cho IP của bạn – nhưng lưu ý **nếu IP của bạn đổi**, bạn sẽ bị timeout và không truy cập được.

### Outbound rules
Cho phép **All traffic** IPv4 đi **mọi nơi** → instance có kết nối internet đầy đủ.

### Ghi nhớ
- Một EC2 instance có thể gắn **nhiều security group** (1, 2, 3, 5…) và các **rule cộng dồn** với nhau.
- Một security group (vd. launch-wizard-1) có thể gắn vào **nhiều EC2 instance**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước thực hành
1. EC2 → **Security Groups** → chọn `launch-wizard-1`.
2. Xem/sửa **Inbound rules** (SSH 22, HTTP 80).
3. Xóa rule 80 → web **timeout**; thêm lại → web chạy.
4. Xem **Outbound**: All traffic → 0.0.0.0/0.

### Các loại Source
| Source | Ý nghĩa |
|---|---|
| `0.0.0.0/0` | Mọi IPv4 |
| `::/0` | Mọi IPv6 |
| `My IP` (`x.x.x.x/32`) | Chỉ IP hiện tại của bạn |
| Security group ID | Mọi tài nguyên gắn SG đó |
| Prefix list | Danh sách CIDR được quản lý (vd. của dịch vụ AWS) |

### Best practice
- Không mở SSH `0.0.0.0/0` trong môi trường thật → giới hạn **My IP**, dùng bastion, hoặc tốt hơn **SSM Session Manager** (bài 373).
- Thay đổi security group **có hiệu lực ngay lập tức**, không cần khởi động lại instance.
- Rule nhiều SG gắn cùng instance được **hợp lại (union)**.
