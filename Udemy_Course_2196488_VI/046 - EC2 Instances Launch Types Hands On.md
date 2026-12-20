# Bài 046 – Thực hành các kiểu khởi chạy EC2 Instance

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem các cách khởi chạy EC2 instance, bắt đầu với **spot request**.

### Spot Requests – lịch sử giá
Menu trái → **Spot Requests** → **Pricing history**. Ví dụ **c4.large**, Linux/Unix, khoảng 3 tháng (tháng 4, 5, 6): giá On-Demand là đường đen, các đường khác là giá theo từng AZ. Giá khá thấp và ổn định → tiết kiệm khoảng **69–70%** cho loại instance này.

### Tạo Spot Fleet request
Bấm **Request Spot Instances** → màn hình **spot fleet request** với rất nhiều tham số (lướt qua để hiểu):

- **Launch parameters**: dùng **launch template** hoặc cấu hình thủ công – AMI Amazon Linux 2, key pair, các tham số như khi tạo EC2.
- **Request details**: **max price**, **valid from / valid until**, có **terminate instances khi request hết hạn** không, có gắn instance vào **Classic Load Balancer** hoặc **target group** (cho Application Load Balancer) không. Dùng mặc định.
- **Target capacity**: số lượng muốn có trong fleet, vd. **10 instances**; hoặc tính theo **vCPU** (nếu đơn vị tính toán quan trọng hơn) hoặc **MiB memory** (nếu RAM quan trọng hơn). Ví dụ muốn 10 vCPU, **maintain target capacity**. Khi bị interruption: **terminate** (hoặc **stop**, **hibernate**). Có thể **rebalance capacity**.
- **Network**: chạy ở AZ/VPC cụ thể hay không.
- **Instance type requirements**: hoặc **chọn thủ công** các loại (c3.large, c4.large…), hoặc chỉ định **thuộc tính** (min/max vCPU, min/max memory…) → AWS liệt kê instance type phù hợp. Càng hạn chế thì càng ít loại khớp. Ý tưởng là để AWS khởi chạy bất cứ thứ gì có sẵn để **tối đa tiết kiệm** trong giới hạn bạn đặt.
- **Allocation strategy**: tối ưu **capacity** (luôn đủ dung lượng) hay **lowest price** (tiết kiệm nhất). Nếu chọn thủ công nhiều instance type, có thể chọn duy trì **pool đa dạng (diversified)** qua các loại đã chọn.
- **Summary**: số instance khớp, AZ… và **giá ước tính theo giờ**, ví dụ **$0.156/giờ** ở target capacity → **tiết kiệm 73%** so với On-Demand.

Không cần biết chính xác từng tham số, chỉ cần thấy các tùy chọn có thể dùng.

### Spot Instance trực tiếp khi Launch instance
**Instances → Launch instance** → kéo xuống **Advanced details** → **Request Spot Instances**:
- Mặc định **max price bị giới hạn bằng giá On-Demand** – khá tốt; có thể tự đặt max price theo giờ/instance.
- **Request type**: mặc định **One-time** – khi bị thu hồi, instance tự động **terminate** (hành vi interruption duy nhất hợp lệ). Hoặc **Persistent** – Spot Instance sẽ quay lại khi điều kiện giá thỏa mãn; khi đó cần đặt **thời hạn hiệu lực** (đến ngày nào hoặc không hết hạn) và **interruption behavior**: **hibernate** hoặc **stop**.
- **Block duration** (Spot blocks): đã **ngừng từ 31/12/2022** – tính năng cũ, có thể không còn thấy.

### Reserved Instances
Menu **Reserved Instances** → **Purchase**: tìm ví dụ **c5.large**, xem các offering:
- Kỳ hạn 12 tháng hoặc 36 tháng,
- **Standard** hoặc **Convertible**,
- **All Upfront / Partial Upfront / No Upfront**.
Chọn số lượng (vd. 2) → **Add to cart** → **View cart** → **Order all**. ⚠️ Đừng bấm – sẽ tốn rất nhiều tiền.

Giảng viên cho rằng RI có lẽ sẽ dần bị thay thế, vì **Savings Plans** dễ dùng hơn và được khuyến nghị.

### Savings Plans
Ở menu trái: cam kết **số đô-la mỗi giờ** cho kỳ hạn 1 hoặc 3 năm, linh hoạt về instance type, AZ…

### Dedicated Hosts
Cho phép truy cập phần cứng cấp thấp → **giá license tốt hơn**. Bấm vào sẽ được dẫn tới **License Manager** (quản lý theo license thay vì theo host). Muốn tạo trực tiếp: **Allocate Dedicated Host** → đặt tên, chọn **instance family** (vd. c5), chọn **AZ**. Trên host c5 có thể chạy nhiều kích thước instance. ⚠️ Không làm vì rất tốn tiền.

### Capacity Reservations
Đảm bảo **có dung lượng** khi khởi chạy. Ví dụ: muốn chắc chắn có **4 instance m5.2xlarge** ở **eu-central-1** bất kể thế nào; chọn khi nào kết thúc (thủ công hoặc thời điểm cụ thể). Dung lượng được đảm bảo, nhưng **phải trả tiền dù có chạy instance hay không**.

---

## 2. Tóm tắt

| Mục trong Console | Dùng để |
|---|---|
| **Spot Requests** | Xem pricing history, tạo Spot Fleet request |
| Launch instance → Advanced → **Request Spot** | Spot instance đơn lẻ (one-time / persistent) |
| **Reserved Instances** | Mua RI (Standard/Convertible, 1/3 năm, upfront) |
| **Savings Plans** | Cam kết $/giờ |
| **Dedicated Hosts** | Allocate host theo family + AZ (License Manager) |
| **Capacity Reservations** | Giữ dung lượng ở 1 AZ, trả phí On-Demand |

### Điểm đáng nhớ
- Spot Fleet: **target capacity** tính theo **instances / vCPU / memory**; chọn type thủ công hoặc theo **attribute-based selection**.
- Max price spot mặc định = **giá On-Demand**.
- One-time request → bị thu hồi thì **terminate**; Persistent → **stop/hibernate**.
- ⚠️ Không thực sự mua RI / Dedicated Host / Capacity Reservation khi học – rất tốn tiền.
