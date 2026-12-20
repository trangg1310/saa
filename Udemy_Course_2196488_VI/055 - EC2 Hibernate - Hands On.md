# Bài 055 – Thực hành EC2 Hibernate

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Khởi chạy instance có bật Hibernate
Launch instance: **Amazon Linux 2**, **t2.micro**, chọn key pair, network dùng security group **launch-wizard-1**.

Kéo xuống **Advanced details → Stop - Hibernate behavior → Enable**. Có cảnh báo: nếu bật hibernation, **root volume phải đủ dung lượng chứa RAM** của instance, và **root EBS volume phải được mã hóa**.

Cấu hình storage: vào **Advanced** của EBS volume → **Encrypted: Yes**, chọn key mặc định **aws/ebs**. Volume **8 GB** là đủ, vì t2.micro chỉ có **1 GB RAM** → RAM vừa trên đĩa.

Đã thiết lập đủ điều kiện → **Launch instance**. Instance được tạo với hibernation là hành vi stop.

### Chứng minh hibernation hoạt động
Kết nối bằng **EC2 Instance Connect**. Dùng lệnh **`uptime`** – cho biết instance đã chạy bao lâu **kể từ lần khởi động lại gần nhất**.
- Chạy `uptime` → **0 phút**; đợi một chút → **1 phút**.

Thoát, rồi **Instance state → Hibernate instance** – đảm bảo toàn bộ dữ liệu RAM được lưu xuống EBS. Đợi instance chuyển sang **stopped** → **Start** lại.

**Suy luận:** nếu không có hibernation, stop rồi start thì `uptime` sẽ lại bắt đầu từ **0 phút**. Nhưng vì đã hibernate, `uptime` phải tiếp tục từ vài phút.

Kết nối lại, chạy `uptime` → **2 phút** (vì làm nhanh). Dù instance đã "stop" (thực chất là hibernate) rồi start, **từ góc độ hệ điều hành, instance chưa bao giờ bị dừng** – đó chính là ý tưởng của hibernation.

Kết thúc: **terminate** instance.

---

## 2. Tóm tắt

| Bước | Thao tác |
|---|---|
| 1 | Advanced details → **Stop - Hibernate behavior: Enable** |
| 2 | Storage → Advanced → **Encrypted** (key aws/ebs), dung lượng ≥ RAM |
| 3 | Launch, kết nối, chạy `uptime` |
| 4 | **Instance state → Hibernate instance** |
| 5 | Start lại, chạy `uptime` → **không reset về 0** |
| 6 | Terminate để dọn dẹp |

💡 Hibernate phải được **bật lúc khởi chạy** instance – không bật được cho instance đã chạy sẵn.
