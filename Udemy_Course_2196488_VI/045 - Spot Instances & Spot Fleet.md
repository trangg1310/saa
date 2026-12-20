# Bài 045 – Spot Instances & Spot Fleet

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Spot Instances hoạt động thế nào
Spot Instance giảm tới **90%** so với On-Demand. Bạn định nghĩa một **max spot price** – mức giá tối đa sẵn sàng trả – và giữ được Spot Instance **chừng nào giá spot hiện tại còn thấp hơn max price**.

- Giá spot theo giờ **thay đổi** theo cung và dung lượng.
- Nếu giá spot hiện tại **vượt max price**, bạn có thể chọn **stop** hoặc **terminate** instance, với **thời gian ân hạn 2 phút**.
- Khi nhận thông báo sắp bị dừng/xóa, ứng dụng cần tắt an toàn: lưu tài liệu, lưu dữ liệu, ngừng nhận lưu lượng… workload phải được thiết kế cho tình huống này.

Spot phù hợp nhất cho **batch jobs**, **phân tích dữ liệu**, hoặc workload **chịu được lỗi**. **Không phù hợp** cho job quan trọng hay **database**.

### Giá Spot
Biểu đồ lấy từ AWS Console: giá **m4.large** trong 3 tháng ở Region us-east-1, có **6 đường cho 6 AZ** → **giá spot khác nhau theo từng AZ**. Ví dụ đường màu vàng dao động khoảng 0.045 → 0.035.

Giả sử max price là đường ngang nét đứt màu đen:
- Khi đường vàng **cao hơn** đường nét đứt → giá spot vượt max price → **mất** Spot Instance (stop/terminate).
- Khi đường vàng **thấp hơn** → ta chấp nhận giá → **có lại** Spot Instance.

Giá On-Demand là $0.10/giờ, giá spot khoảng $0.04 → **tiết kiệm ~60%**. Nếu đặt max price khoảng $0.05/giờ thì sẽ không bao giờ bị thu hồi vì luôn sẵn sàng trả cao hơn giá spot thực tế. Không ai đoán được giá sẽ biến động thế nào, nhưng nhìn chung khá ổn định và vẫn tiết kiệm rất nhiều.

### Spot Request
Một **spot request** gồm:
- **Số lượng instance** muốn có,
- **Max price**,
- **Launch specification** (AMI…),
- **Valid from / valid until** (có thể vô hạn),
- **Request type** – rất quan trọng:
  - **One-time**: khi request được đáp ứng, instance được khởi chạy và **request biến mất**.
  - **Persistent**: muốn duy trì số instance đó **trong suốt thời gian request còn hiệu lực**. Nếu instance bị stop/interrupt do giá, **request hoạt động trở lại** và khi điều kiện cho phép sẽ **khởi chạy lại** Spot Instance.

**Hủy spot request:** chỉ hủy được khi request ở trạng thái **open, active hoặc disabled** (không phải failed, cancelled, closed). **Hủy spot request KHÔNG terminate các instance đã khởi chạy** – terminate là trách nhiệm của bạn.

⚠️ **Thứ tự đúng để dừng hẳn Spot Instances:**
1. **Hủy spot request** trước – để AWS không khởi chạy instance mới.
2. **Terminate** các Spot Instance liên quan.

Nếu terminate instance trước, persistent request sẽ thấy "bạn muốn 6 instance mà giờ có 0" → **khởi chạy lại 6 instance**. Điều này có thể ra thi.

### Spot Fleets
Là **cách tiết kiệm tối đa**. Spot Fleet = một **tập Spot Instances + (tùy chọn) On-Demand instances** – vì thế gọi là *fleet*.

- Spot Fleet cố gắng đạt **target capacity** trong **giới hạn giá** bạn đặt.
- Khởi chạy từ các **launch pools** có thể có: khác **instance type**, **OS**, **AZ**. Bạn định nghĩa nhiều launch pool, fleet chọn pool tốt nhất.
- Khi đạt **ngân sách** hoặc **dung lượng mong muốn** → ngừng khởi chạy.

**Chiến lược phân bổ (allocation strategy)** – cần nhớ:
- **lowestPrice**: khởi chạy từ pool **giá thấp nhất** → tối ưu chi phí, phù hợp workload **ngắn**. Phổ biến nhất trong đề thi.
- **diversified**: phân bổ **đều qua mọi pool** → tốt cho **tính sẵn sàng** và workload **dài** (một pool mất, pool khác vẫn chạy).
- **capacityOptimized**: chọn pool có **dung lượng tối ưu** cho số instance cần.
- **priceCapacityOptimized** (khuyến nghị): chọn pool có **dung lượng sẵn sàng cao nhất**, rồi trong đó chọn **giá thấp nhất** → lựa chọn tốt nhất cho hầu hết workload.

**Ý chính:** Spot Fleet cho phép định nghĩa nhiều launch pool, nhiều instance type (khi bạn chỉ quan tâm sức mạnh tính toán thô). Dùng chiến lược **lowestPrice**, fleet tự yêu cầu Spot Instance giá thấp nhất → tiết kiệm thêm nhờ chọn đúng pool.

Phân biệt: **Spot Instance request** đơn giản = biết rõ instance type và AZ; **Spot Fleet** = "chọn trong tất cả các type và AZ này, cho tôi giá thấp nhất".

---

## 2. Phân tích & tóm tắt kiến thức

### Spot – điểm cần nhớ
| Điểm | Giá trị |
|---|---|
| Chiết khấu | Tới **90%** |
| Bị thu hồi khi | Giá spot > max price (hoặc AWS cần lại dung lượng) |
| Thời gian ân hạn | **2 phút** (interruption notice) |
| Hành động khi bị thu hồi | **Stop** hoặc **Terminate** (hoặc Hibernate) |
| Request type | **One-time** / **Persistent** |

### Thứ tự hủy (hay ra thi)
**Cancel Spot Request → rồi mới Terminate Spot Instances.**

### Allocation strategies
| Chiến lược | Ưu tiên | Phù hợp |
|---|---|---|
| lowestPrice | Giá rẻ nhất | Workload ngắn, tối ưu chi phí |
| diversified | Trải đều mọi pool | Workload dài, sẵn sàng cao |
| capacityOptimized | Pool nhiều dung lượng | Giảm gián đoạn |
| **priceCapacityOptimized** | Dung lượng cao + giá thấp | **Hầu hết workload** (khuyến nghị) |

### Mẹo
- "Rẻ nhất, chịu gián đoạn, batch" → Spot. "Tự chọn tổ hợp type/AZ rẻ nhất" → **Spot Fleet + lowestPrice**.
- Trong thực tế hiện nay, Spot thường được dùng qua **EC2 Fleet / Auto Scaling Group với mixed instances**.
