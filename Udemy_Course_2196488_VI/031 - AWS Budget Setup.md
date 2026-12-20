# Bài 031 – Thiết lập AWS Budget

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chúng ta sẽ thiết lập một **budget (ngân sách)** và **cảnh báo** cho khóa học để không tốn tiền, hoặc không tốn quá nhiều tiền. Vì vậy cần vào **Billing console**: bấm góc trên bên phải → **Billing and Cost Management**.

### Cho IAM user truy cập dữ liệu billing
Bạn sẽ thấy rất nhiều lỗi **Access denied**. Lý do: đang đăng nhập bằng IAM user `Stephane`. Dù có quyền administrator, **IAM user vẫn không xem được dữ liệu billing** theo mặc định.

Cách sửa: vào **root account** (góc phải chỉ hiện tên tài khoản, không có chữ IAM user) → bấm tên → **Account** → kéo xuống mục **IAM user and role access to billing information** → hiện đang **Deactivated** → bấm **Activate IAM Access**. Điều này cho phép IAM user (có quyền admin) xem thông tin billing.

Quay lại Billing console của IAM user, refresh (có thể mất chút thời gian) → đã thấy dữ liệu, trừ phần forecast báo *Data unavailable – không đủ dữ liệu lịch sử*.

### Đọc trang billing
Ở một tài khoản thật có phát sinh chi phí, trang billing cho biết: **chi phí từ đầu tháng (month-to-date)**, **chi phí dự báo cả tháng (forecast)**, **tổng chi phí tháng trước**, biểu đồ chi phí theo tháng…

Mục **Bills**: chọn tháng (ví dụ 12/2023) → kéo xuống **Charges by service**. Ví dụ có 28 dịch vụ đang hoạt động; mở **EC2** thấy $43 ở EU (Ireland), chi tiết: **NAT Gateway** tốn $35, ngoài ra có EBS, Elastic IP… Nếu thấy chi phí phát sinh, hãy vào **Bills → tháng tương ứng → Charges by service** để biết dịch vụ nào đang tính tiền và tính thế nào.

### Free Tier
Menu trái → **Free Tier**: xem **mức sử dụng hiện tại** và **dự báo**, cùng hạn mức free tier. Nếu dự báo vượt free tier (chuyển màu đỏ) thì bạn sẽ bị tính tiền → hãy tắt những gì đang chạy có thể tốn tiền. Dashboard này rất hữu ích.

### Tạo Budget
Menu trái → **Budgets** → **Create budget**, dùng **template simplified**:

1. **Zero spend budget**: ngay khi chi **1 cent** sẽ nhận cảnh báo. Đặt tên `My Zero Spend Budget`, nhập email → Create.
2. **Monthly cost budget**: ví dụ **$10/tháng** ("không chi quá $10/tháng cho khóa học"), nhập email. Sẽ nhận email khi:
   - Chi phí **thực tế** đạt **85%**,
   - Chi phí **thực tế** đạt **100%**,
   - Chi phí **dự báo** đạt **100%**.

Nếu theo sát khóa học, bạn sẽ không tốn đồng nào (giảng viên luôn báo khi có thứ tốn tiền). Dù vậy vẫn nên đặt budget phòng khi mắc lỗi, tránh hóa đơn lớn bất ngờ.

Ở tài khoản của giảng viên, zero spend budget đã bị vượt ngay (vì tháng này đã chi tiền) → nhận email ngay lập tức.

Với **budgets**, **Free Tier** dashboard và **phân tích hóa đơn (Bills)**, bạn có thể tự xử lý mọi vấn đề chi phí trong khóa học – một kỹ năng cần thiết khi dùng AWS.

---

## 2. Phân tích & tóm tắt kiến thức

### Checklist
- [ ] Root → Account → **Activate IAM access to billing**.
- [ ] Billing → **Budgets** → tạo **Zero spend budget**.
- [ ] Tạo **Monthly cost budget** (vd. $10) với ngưỡng 85% / 100% actual, 100% forecasted.
- [ ] Thường xuyên xem **Free Tier** dashboard và **Bills → Charges by service**.

### Kiến thức cần nhớ
| Điểm | Ghi chú |
|---|---|
| IAM user xem billing | Mặc định **không được**, root phải bật "IAM user and role access to billing" |
| AWS Budgets | Cảnh báo theo chi phí **thực tế** hoặc **dự báo**, gửi email (hoặc SNS) |
| Free Tier | 750 giờ/tháng t2.micro (hoặc t3.micro), 30 GB EBS… trong 12 tháng đầu |
| Bills | Phân rã chi phí theo dịch vụ & Region |

### Thi SAA
- "Muốn được thông báo khi chi phí vượt ngưỡng" → **AWS Budgets**.
- Phân biệt sau này: **Cost Explorer** (phân tích/dự báo chi phí – bài 375), **Cost Anomaly Detection** (phát hiện bất thường – bài 376).

💡 Lưu ý thực tế: các dịch vụ hay "âm thầm" tốn tiền: **NAT Gateway**, **Elastic IP không gắn**, EBS volume/snapshot quên xóa, Load Balancer.
