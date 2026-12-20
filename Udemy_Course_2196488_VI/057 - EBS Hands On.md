# Bài 057 – Thực hành EBS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Xem EBS gắn với instance
Chọn instance → tab **Storage**: có **root device** và **block devices** – hiện có **1 volume 8 GB**. Bấm vào volume → sang giao diện **Volumes**: volume tồn tại, trạng thái **In-use**, gắn với instance. Có thể vào trực tiếp qua menu trái **Elastic Block Store → Volumes**.

### Tạo và gắn volume thứ hai
**Create volume**: có nhiều loại (gp2, gp3…), chọn **gp2**, **2 GB**.
- **Availability Zone**: phải trùng AZ của instance. Xem instance → tab **Networking** → Availability Zone: **eu-west-1b** → tạo volume ở eu-west-1b, vì EBS gắn với AZ cụ thể.
- Create → refresh → trạng thái **Available** (chưa gắn).
- **Actions → Attach volume** → chọn instance đang chạy → **Attach**.

Refresh instance → tab Storage → **2 block devices**: 8 GB và 2 GB.

Để **thực sự sử dụng** block device mới (format, mount) phức tạp hơn và nằm ngoài phạm vi khóa học – tìm "Make an Amazon EBS volume available for use on Linux" trong tài liệu AWS.

### Chứng minh EBS gắn với AZ
Tạo thêm volume **2 GB gp2** nhưng ở **eu-west-1a** (khác AZ của instance). Thử **Attach volume** → **không chọn được instance**, vì instance ở eu-west-1b → EBS đúng là **gắn với AZ**.

Xóa volume này: **Actions → Delete volume** → biến mất. Đó là sức mạnh của cloud: tạo/xóa volume trong vài giây.

### Delete on Termination khi terminate instance
Tab Storage của instance → bảng block devices → kéo sang phải: volume 8 GB (root) **Delete on termination = Yes**, volume 2 GB = **No**.

Vì sao root là Yes? Khi **Launch instance → Storage → Advanced**, root volume 8 GB mặc định **Delete on termination = Yes** (hợp lý), nhưng có thể đặt **No** nếu muốn giữ root sau khi terminate.

**Terminate** instance → vào Volumes, refresh: volume 8 GB tách khỏi instance rồi **bị xóa**; chỉ còn **volume 2 GB**. Instance hiển thị trạng thái terminated.

---

## 2. Tóm tắt

| Bước | Kết quả |
|---|---|
| Tạo volume gp2 2 GB **cùng AZ** → Attach | Instance có 2 block device |
| Tạo volume ở **AZ khác** → Attach | **Không được** (EBS gắn với AZ) |
| Terminate instance | Root 8 GB (**Yes**) bị xóa; volume 2 GB (**No**) **còn lại** |

### Lưu ý
- Volume gắn thêm cần **format + mount** trong OS mới dùng được (`lsblk`, `mkfs`, `mount`).
- Volume còn sót lại (trạng thái *Available*) **vẫn tính tiền** → nhớ xóa sau khi học (bài 069).
