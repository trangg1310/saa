# Bài 056 – Tổng quan EBS (Elastic Block Store)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chào mừng đến với section về các lựa chọn **lưu trữ cho EC2**. Quan trọng nhất là **EBS volume**.

**EBS (Elastic Block Store)** volume là một **ổ đĩa mạng (network drive)** có thể gắn vào instance **khi instance đang chạy**. Ta đã dùng nó mà không biết.

- EBS cho phép **lưu dữ liệu bền vững (persist)** kể cả sau khi instance bị terminate. Đó là mục đích chính: có thể tạo lại instance, **mount lại** EBS volume cũ và lấy lại dữ liệu.
- Ở mức chứng chỉ **CCP (Cloud Practitioner)**, EBS chỉ **gắn được vào một instance tại một thời điểm** (ngoại lệ Multi-Attach ở bài 064).
- Khi tạo, EBS volume **gắn với một AZ cụ thể** – volume tạo ở us-east-1a không thể gắn vào instance ở us-east-1b.

Hãy hình dung EBS như **"USB mạng"** – một chiếc USB có thể rút khỏi máy này cắm sang máy khác, nhưng không cắm vật lý mà **gắn qua mạng**.

### Chi tiết
- **Là ổ đĩa mạng**, không phải ổ vật lý: instance và EBS giao tiếp **qua mạng** → có thể có chút **độ trễ**.
- Có thể **tháo khỏi EC2 instance và gắn sang instance khác rất nhanh** → tiện cho **failover**.
- **Bị khóa theo AZ**: tạo ở us-east-1a thì không gắn được ở us-east-1b. Nhưng sẽ thấy trong section: nhờ **snapshot**, ta có thể chuyển volume giữa các AZ.
- **Phải cấp phát dung lượng trước (provisioned capacity)**: khai báo trước bao nhiêu **GB** và bao nhiêu **IOPS** (I/O operations per second) – định nghĩa hiệu năng của volume. Bạn **bị tính tiền theo dung lượng đã cấp phát**, và có thể **tăng dung lượng** theo thời gian để có hiệu năng tốt hơn hoặc nhiều chỗ hơn.

### Sơ đồ
- Ở us-east-1a có một EC2, gắn một EBS volume.
- EC2 thứ hai phải có EBS volume riêng (ở mức CCP, một EBS không gắn vào 2 instance cùng lúc).
- Nhưng **một instance có thể gắn nhiều EBS volume** – như hai chiếc USB mạng cắm vào một máy.
- EBS gắn với AZ: muốn có EBS ở AZ khác thì tạo riêng ở AZ đó – giống EC2 instance cũng gắn với AZ.
- Có thể tạo EBS volume và **để không gắn (unattached)**, gắn khi cần.

### Thuộc tính Delete on Termination (có thể ra thi)
Khi tạo EC2 instance trong console, ở phần storage có cột **Delete on termination**:
- **Root volume**: mặc định **được tick (bật)** → bị xóa khi instance bị terminate.
- **EBS volume gắn thêm**: mặc định **không tick (tắt)** → không bị xóa.

Có thể tự bật/tắt. **Use case**: muốn **giữ root volume** khi instance bị terminate (vd. để lưu dữ liệu) → **tắt Delete on termination** cho root volume. Đây có thể là tình huống trong đề thi.

---

## 2. Phân tích & tóm tắt kiến thức

| Đặc điểm EBS | Chi tiết |
|---|---|
| Loại | **Block storage qua mạng** ("network USB stick") |
| Gắn kết | 1 volume → **1 instance** (trừ io1/io2 Multi-Attach); 1 instance → **nhiều volume** |
| Phạm vi | **Gắn với 1 AZ** |
| Di chuyển giữa AZ/Region | Qua **Snapshot** |
| Dung lượng | **Cấp phát trước** (GB + IOPS), trả tiền theo cấp phát, tăng được |
| Độ trễ | Có chút latency vì đi qua mạng |
| Bền vững | Dữ liệu tồn tại độc lập với vòng đời instance |

### Delete on Termination
| Volume | Mặc định |
|---|---|
| Root | **Bật** – xóa cùng instance |
| Volume gắn thêm | **Tắt** – giữ lại |

### Mẹo thi SAA
- "Giữ dữ liệu root volume sau khi terminate" → **tắt Delete on Termination**.
- "Chuyển EBS sang AZ khác" → **Snapshot → tạo volume ở AZ mới**.
