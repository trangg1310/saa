# Bài 271 – CloudWatch Alarms: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào **CloudWatch Alarms** để tạo alarm. Trước tiên tạo nhanh một **EC2 t2.micro** – ta sẽ tạo alarm trên **CPUUtilization**. Ý tưởng: alarm **terminate instance** nếu CPU lên 100%.

### Tạo alarm
- **Select metric**: tìm instance theo **instance ID** trong **EC2 → Per-Instance Metrics**. Mất khoảng **5 phút** để metric của instance mới xuất hiện. Chọn **CPUUtilization**.
- **Statistic**: average, sum, maximum…; **Period**: **5 phút** – hợp lý vì metric cập nhật mỗi 5 phút khi chưa bật detailed monitoring.
- **Conditions**: **Static** hay **Anomaly detection**; **Greater than**… Ví dụ **> 95%** với **3 out of 3 datapoints** → bị kẹt ở 95% trong **15 phút** thì chắc máy có vấn đề.
- **Actions**: **Notification**, **Auto Scaling action**, **EC2 action**, hoặc **Systems Manager action**. Chọn **EC2 action**: **khi In alarm → Terminate instance** – giả sử ứng dụng đôi khi lỗi nặng, CPU 95–100% rất lâu, và cách duy nhất là terminate.
- Tên: **TerminateEC2OnHighCPU** → Create.

### Test bằng set-alarm-state
Alarm ở trạng thái **INSUFFICIENT_DATA**, phải đợi 15 phút mới OK, và sẽ không kích hoạt trừ khi ta làm vậy. Thay vì làm CPU tăng cao 15 phút (rất lâu), dùng API **`set-alarm-state`** để xem chuyện gì xảy ra khi alarm bị vượt ngưỡng:

```bash
aws cloudwatch set-alarm-state --alarm-name "TerminateEC2OnHighCPU" --state-value ALARM --state-reason "testing"
```

Alarm chuyển sang **In alarm**. **History**: cập nhật từ OK → ALARM, rồi một action được thực hiện: **đã terminate EC2 thành công**. Vào EC2, refresh → instance đang **shutting down** và bị **terminate** vì alarm được kích hoạt với hành động đã đặt.

---

## 2. Phân tích & tóm tắt kiến thức

### Cấu hình alarm trong lab

| Mục | Giá trị |
|---|---|
| Metric | `AWS/EC2 CPUUtilization` (InstanceId) |
| Statistic / Period | Average / **5 phút** |
| Threshold | **Static**, **> 95%** |
| Datapoints | **3 / 3** (= 15 phút) |
| Action | **EC2 action: Terminate** |

### Các loại action có thể chọn
Notification (SNS) · Auto Scaling action · **EC2 action** (stop/terminate/reboot/recover) · Systems Manager action (OpsItem/Incident).

### 💡 Mẹo thi SAA
- **"M out of N datapoints"** giúp tránh báo động do một đỉnh nhất thời.
- **Anomaly detection** = ngưỡng động theo mẫu hành vi lịch sử của metric.
- Test hành động alarm → **`set-alarm-state`**.
