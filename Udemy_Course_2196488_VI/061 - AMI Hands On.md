# Bài 061 – Thực hành AMI

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Bước 1 – Khởi chạy instance cài sẵn Apache (chưa có trang index)
Launch instance: **Amazon Linux 2**, **t2.micro**, key pair bất kỳ, network chọn security group có sẵn **launch-wizard-1**, storage giữ nguyên.

**Advanced details → User data**: lần này copy **mọi dòng trừ dòng cuối**. Các dòng đầu cài **httpd** (Apache web server) và dòng `systemctl` để khởi động/enable dịch vụ; **dòng cuối tạo file index** – ta **chưa** muốn tạo, vì muốn tạo AMI từ trạng thái "đã cài Apache".

Launch. Nếu vào public IPv4 quá sớm (nhớ dùng `http://`) sẽ bị **connection refused** – vì dù trạng thái là **running**, script User Data vẫn cần thời gian chạy lần đầu (1–2 phút). Đợi khoảng 2 phút → thấy **trang test mặc định của Apache**.

### Bước 2 – Tạo AMI
Chuột phải instance → **Image and templates → Create image** → tên `demo image` → giữ các thiết lập mặc định → **Create image**.

Menu trái → **AMIs**: thấy `demo image` đã đăng ký, trạng thái **pending** khi đang tạo → đợi sang **available**.

### Bước 3 – Khởi chạy instance từ AMI
Bấm **Launch instance from AMI** (hoặc ở trang Launch instance → mục AMI → tab **My AMIs** → **Owned by me** → chọn `demo image`).
- Key pair tùy ý; network chọn security group **launch-wizard-1**.
- **User data**: chỉ copy **3 dòng đầu** (bắt đầu bằng `#`) và **dòng `echo` cuối** – tức **chỉ ghi file index mới**. **Không cần cài lại httpd** vì AMI đã có sẵn → **khởi động nhanh hơn**. Đó là lý do tạo AMI.

Launch → đợi running → mở public IP → thấy **"Hello World"**. **Nhanh hơn nhiều** vì không phải cài lại httpd.

Đây là sức mạnh của AMI. Thực tế có thể là phần mềm bảo mật, nhiều phần mềm tiên quyết… cài mất 2–3 phút; đóng gói thành AMI rồi khởi chạy từ AMI, chỉ tùy biến thêm chút ở cuối → **khởi động nhanh hơn rất nhiều**.

**Dọn dẹp:** terminate cả hai instance.

---

## 2. Tóm tắt

| Giai đoạn | User Data | Thời gian sẵn sàng |
|---|---|---|
| Instance gốc | Cài httpd + start/enable (không tạo index) | ~2 phút |
| Tạo AMI | — | Pending → Available |
| Instance từ AMI | Chỉ `echo` tạo index.html | **Nhanh hơn nhiều** |

### Bài học
- **AMI = đóng gói phần cài đặt tĩnh** (Golden AMI); **User Data = cấu hình động** khi boot.
- Instance "running" chưa chắc đã chạy xong User Data – cần chờ.
- Dọn dẹp: terminate instance; nếu không dùng nữa thì **Deregister AMI** và **xóa snapshot** đi kèm (snapshot vẫn tính phí).
