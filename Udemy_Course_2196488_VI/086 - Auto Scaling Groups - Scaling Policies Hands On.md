# Bài 086 – Thực hành ASG Scaling Policies

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tab **Automatic scaling** của ASG có 3 nhóm: **Dynamic scaling policies**, **Predictive scaling policies**, **Scheduled actions**.

### Scheduled actions (đơn giản nhất)
Lên lịch một hành động scaling trong tương lai: đặt **desired / min / max** mong muốn, **tần suất** (một lần, mỗi tuần, mỗi giờ… theo lịch), **start time** và **end time**. Phù hợp với **sự kiện biết trước** – vd. biết sẽ chạy **khuyến mãi lớn vào thứ Bảy tới**.

### Predictive scaling policies
Dựa trên **machine learning** – scale theo **dự báo**. Chọn metric để theo dõi: **CPU utilization**, **network in/out**, **ALB request count** hoặc **custom metric**; đặt mục tiêu, vd. **50% CPU**, cùng một số thiết lập khác. Dựa trên mức sử dụng thực tế quá khứ (vd. tuần trước), một **forecast** được tạo và ASG scale theo đó. Không demo được vì cần chạy cả tuần và có lưu lượng thật – nhưng thấy thiết lập khá đơn giản: chỉ cần metric và mức mục tiêu.

### Dynamic scaling policies
3 lựa chọn: **Target tracking**, **Step scaling**, **Simple scaling**.

**Simple scaling:** đặt tên và chọn **CloudWatch alarm** (phải tạo trước). Khi alarm kích hoạt → hành động: **thêm 2 capacity units**, hoặc **thêm 10% group**, với bước tăng tối thiểu 2 units. Có thể **add**, **remove**, hoặc **set to** một số lượng.

**Step scaling:** dùng alarm và tùy **giá trị** alarm có **các bước khác nhau** – vd. giá trị rất cao → thêm 10 units; cao vừa → thêm 1.

**Target tracking** (dùng trong demo vì nó **tự tạo CloudWatch alarm**):
- Tên **Target Tracking Policy**, metric **Average CPU utilization**, **target value = 40** → Create.
- Ý nghĩa: mục tiêu của ASG là **giữ CPU ở 40%**; vượt quá thì **thêm capacity**.

### Demo
- Hiện min = desired = 1; đặt **max = 3** (max phải lớn hơn min để capacity tăng từ 1 → 2 → 3).
- CPU hiện ~0% vì EC2 không làm gì.
- Kết nối EC2 bằng **EC2 Instance Connect**, cài công cụ **stress** (Google "install stress Amazon Linux 2", chạy 2 lệnh), rồi chạy:
  ```bash
  stress -c 4
  ```
  → dùng 4 vCPU cùng lúc, đẩy **CPU lên 100%**.
- Đợi metric được ghi nhận. Tab **Monitoring** thấy CPU rất cao. Tab **Activity → Activity history**: "**alarm được kích hoạt**, theo target tracking policy, capacity tăng **từ 1 lên 2**". **Instance management**: có **2 EC2**.

### Phía sau: CloudWatch Alarms
**CloudWatch → Alarms**: target tracking policy **tự tạo 2 alarm**:
- **AlarmHigh** – để **scale out**: nếu CPU **> 40%** trong **3 data point trong 3 phút** → vào trạng thái ALARM.
- **AlarmLow** – để **scale in**: nếu CPU **< 28%** trong **15 data point** → scale in.

AlarmHigh chuyển sang ALARM do CPU vượt ngưỡng → kích hoạt scaling activity → instance mới vào service.

### Scale in
Dừng lệnh stress – cách đơn giản là **reboot** các instance → CPU về 0 → sẽ kích hoạt scale in trong khoảng 15 phút. Nhưng vì chưa kịp, CPU vẫn cao nên desired tăng **từ 2 lên 3** – thêm instance nữa (cho thấy sức mạnh của ASG). Sau đó CPU giảm → AlarmLow kích hoạt → capacity giảm **3 → 2 → 1**; Instance management thấy instance **đã terminate** và **đang terminating**. Biểu đồ alarm: CPU lên rồi xuống, khi xuống dưới ngưỡng 28% thì vào trạng thái ALARM → ASG bắt đầu bớt instance.

**Dọn dẹp:** xóa scaling policy.

---

## 2. Tóm tắt kiến thức

### Các loại trong tab Automatic scaling
| Loại | Cấu hình chính |
|---|---|
| Scheduled actions | Desired/min/max + lịch (recurrence, start/end) |
| Predictive | Metric + target utilization (ML forecast) |
| Dynamic – Simple | 1 alarm → add/remove/set N units hoặc % |
| Dynamic – Step | 1 alarm, **nhiều bước** theo độ lớn vi phạm |
| Dynamic – **Target tracking** | Metric + target → **tự tạo alarm** |

### Alarm do Target Tracking tạo (CPU target 40%)
| Alarm | Điều kiện | Hành động |
|---|---|---|
| **AlarmHigh** | CPU > 40%, 3 điểm / 3 phút | Scale **out** |
| **AlarmLow** | CPU < 28%, 15 điểm | Scale **in** |

### Bài học
- Max phải > Min thì ASG mới có "chỗ" để scale.
- Scale out **nhanh** (3 phút), scale in **chậm** (15 phút) → tránh dao động.
- Dùng `stress` để giả lập tải CPU khi kiểm thử.
- Nhớ **xóa policy, ASG, launch template, ALB, target group** sau khi học.
