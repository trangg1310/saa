# Bài 270 – CloudWatch Alarms

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bàn về **CloudWatch Alarms**. Alarm dùng để **kích hoạt thông báo từ bất kỳ metric nào**. Có thể định nghĩa alarm phức tạp với nhiều tùy chọn: **sampling**, **phần trăm**, **maximum**…

### Ba trạng thái
- **OK**: không bị kích hoạt;
- **INSUFFICIENT_DATA**: **không đủ dữ liệu** để xác định trạng thái;
- **ALARM**: **vượt ngưỡng** → gửi thông báo.

**Period**: khoảng thời gian alarm đánh giá metric – rất ngắn hoặc rất dài. Áp dụng được cho **high-resolution custom metric**: **10 giây, 30 giây**, hoặc **bội số của 60 giây**.

### Ba nhóm target chính
1. **Hành động trên EC2**: **stop**, **terminate**, **reboot**, hoặc **recover** instance.
2. **Kích hoạt Auto Scaling**: scale out / scale in.
3. **Gửi thông báo tới SNS** – từ SNS nối tới **Lambda** để làm bất cứ gì khi alarm vượt ngưỡng.

### Composite Alarms
CloudWatch Alarm chỉ dựa trên **một metric**. Muốn **nhiều metric** → **Composite Alarm**: theo dõi **trạng thái của nhiều alarm khác** (mỗi alarm có thể dựa trên metric khác nhau). Composite Alarm **kết hợp** chúng bằng điều kiện **AND / OR** để rất linh hoạt.
- Rất hữu ích để **giảm nhiễu cảnh báo (alarm noise)**: ví dụ "nếu CPU cao và network cũng cao thì đừng báo, tôi chỉ muốn biết khi CPU cao mà network thấp".
- Ví dụ: EC2; **Alarm A** giám sát **CPU**; **Alarm B** giám sát **IOPS**; Composite Alarm = **A AND B**. Khi cả A và B đều ALARM (điều kiện do ta định nghĩa), composite alarm vào ALARM và có thể kích hoạt **SNS**.

### EC2 Instance Recovery
Các status check:
- **Instance status check**: kiểm tra **máy ảo EC2**;
- **System status check**: kiểm tra **phần cứng bên dưới**;
- **Attached EBS status check**: kiểm tra sức khỏe **EBS volume gắn kèm**.

Đặt CloudWatch Alarm trên các check này. Khi alarm vượt ngưỡng → **EC2 instance recovery**, ví dụ **chuyển instance từ host này sang host khác**. Khi recover, instance giữ **cùng private IP, public IP, Elastic IP**, **cùng metadata**, **cùng placement group**. Cũng có thể gửi cảnh báo vào **SNS** báo instance đã được recover.

### Lưu ý thêm
- Tạo alarm trên **CloudWatch Logs Metric Filter**: metric filter nối với CloudWatch Alarm; khi có quá nhiều lần xuất hiện một từ, ví dụ **"error"**, thì cảnh báo và gửi message vào **SNS**.
- Muốn **test alarm và thông báo**: dùng CLI **`set-alarm-state`** – kích hoạt alarm dù chưa đạt ngưỡng, để kiểm tra hành động có đúng không.

---

## 2. Phân tích & tóm tắt kiến thức

### Trạng thái & target

| Trạng thái | Ý nghĩa |
|---|---|
| **OK** | Bình thường |
| **INSUFFICIENT_DATA** | Thiếu dữ liệu |
| **ALARM** | Vượt ngưỡng |

| Target | Ví dụ |
|---|---|
| **EC2 action** | Stop, Terminate, Reboot, **Recover** |
| **Auto Scaling** | Scale out / in |
| **SNS** | Email, → Lambda… |

### Composite Alarm
```text
Alarm A (CPU > 80%) ─┐
                     ├─ Composite (A AND B) ─► SNS
Alarm B (IOPS > X) ──┘          (AND / OR → giảm alarm noise)
```

### EC2 Recovery
| Check | Kiểm tra |
|---|---|
| Instance status | VM |
| **System status** | Phần cứng host |
| Attached EBS status | EBS |
Recover giữ nguyên: **private/public/Elastic IP, metadata, placement group**.

### Test alarm
```bash
aws cloudwatch set-alarm-state --alarm-name "my-alarm" --state-value ALARM --state-reason "testing"
```

### 💡 Mẹo thi SAA
- **"Alarm dựa trên nhiều metric / giảm báo động giả"** → **Composite Alarm**.
- **"Tự động phục hồi EC2 khi phần cứng hỏng, giữ nguyên IP"** → **CloudWatch Alarm (StatusCheckFailed_System) + Recover action**.
- **"Kiểm tra alarm có kích hoạt đúng hành động"** → **`set-alarm-state`**.
