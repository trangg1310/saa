# Bài 085 – ASG: Scaling Policies

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Các loại scaling policy

**1. Dynamic Scaling**
- **Target Tracking Scaling**: rất dễ thiết lập. Định nghĩa một **metric** cho ASG (vd. **CPU utilization**) và một **giá trị mục tiêu** (vd. **40%**). ASG **tự động scale out/in** để giữ metric quanh 40%.
- **Simple / Step Scaling**: định nghĩa **CloudWatch alarm** – khi được kích hoạt thì **thêm** đơn vị capacity, hoặc **bớt** đơn vị capacity. Ví dụ: CPU > 70% → thêm 2 đơn vị; CPU < 30% → bớt 1.

**2. Scheduled Scaling**
- **Dự đoán** scaling dựa trên **mẫu sử dụng đã biết**. Ví dụ: biết **mỗi thứ Sáu lúc 5 giờ chiều** sẽ có thêm user → tăng **min capacity lên 10**.

**3. Predictive Scaling**
- **Liên tục dự báo** tải và **lên lịch scaling trước**.
- Rất tốt khi có **mẫu lặp lại**. ASG tự **phân tích tải lịch sử**, **tạo dự báo**, rồi **lên lịch hành động scaling** dựa trên dự báo → hữu ích với dữ liệu có **tính chu kỳ**.

### Metric tốt để scale
Tùy ứng dụng, nhưng thường gồm:
- **CPUUtilization**: mỗi request thường tốn chút tính toán → CPU trung bình của mọi instance tăng nghĩa là instance đang bị dùng nhiều hơn.
- **RequestCountPerTarget**: đặc thù ứng dụng – qua kiểm thử biết EC2 hoạt động tối ưu ở mức vd. **1.000 request/target** → đặt làm mục tiêu. Ví dụ ASG có 3 EC2, ALB phân phối request; giá trị metric là **3** vì mỗi EC2 trung bình có 3 request đang chờ.
- **Average Network In / Out**: nếu ứng dụng **bị giới hạn bởi mạng** (nhiều upload/download), mạng là nút thắt → scale theo ngưỡng network.
- **Custom metric** bất kỳ đẩy lên **CloudWatch** – metric riêng của ứng dụng.

### Scaling Cooldown
- Sau một **hoạt động scaling** (thêm hoặc bớt instance), ASG vào **cooldown period** – **mặc định 5 phút (300 giây)**.
- Trong cooldown, ASG **không** khởi chạy hay terminate thêm instance.
- Lý do: cho **metric ổn định**, cho instance mới có hiệu lực và xem metric mới sẽ thế nào.
- Khi có hành động scaling: **có đang trong cooldown không?** Có → **bỏ qua**; không → **thực hiện** (launch/terminate).

**Lời khuyên:**
- Dùng **AMI dựng sẵn (ready-to-use)** để **giảm thời gian cấu hình** EC2 → instance phục vụ request nhanh hơn → có thể **giảm cooldown** → scaling linh hoạt hơn.
- Bật **detailed monitoring** để có metric **mỗi 1 phút**, đảm bảo metric được cập nhật đủ nhanh.

---

## 2. Tóm tắt kiến thức

| Policy | Cách hoạt động | Ví dụ |
|---|---|---|
| **Target Tracking** | Giữ metric quanh giá trị mục tiêu | CPU trung bình = 40% |
| **Simple / Step** | Theo CloudWatch alarm (step: nhiều mức) | CPU > 70% → +2 |
| **Scheduled** | Theo lịch biết trước | Thứ Sáu 17h → min = 10 |
| **Predictive** | ML dự báo từ lịch sử, lên lịch trước | Tải có chu kỳ hằng ngày/tuần |

### Metric phổ biến
`CPUUtilization` · `RequestCountPerTarget` · `NetworkIn/Out` · Custom metric

### Cooldown
- Mặc định **300 giây**; trong cooldown **không** scale thêm.
- AMI dựng sẵn → instance sẵn sàng nhanh → cooldown ngắn hơn.
- **Detailed monitoring** → metric mỗi **1 phút** (mặc định 5 phút).

### Mẹo thi SAA
- "Sự kiện biết trước (khuyến mãi, giờ cao điểm cố định)" → **Scheduled**.
- "Đơn giản nhất, giữ CPU ở X%" → **Target Tracking**.
- "Mẫu tải lặp lại, tự động dự báo" → **Predictive**.
- "Mỗi instance xử lý tối ưu N request" → **RequestCountPerTarget**.
