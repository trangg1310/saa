# Bài 375 – AWS Cost Explorer

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một dịch vụ billing nhỏ có thể xuất hiện trong đề: **Cost Explorer** – dùng để **trực quan hóa, hiểu và quản lý chi phí và mức sử dụng AWS theo thời gian**.

- Tạo **báo cáo tùy chỉnh** phân tích dữ liệu chi phí và sử dụng → dashboard, biểu đồ…
- Phân tích ở **mức cao** (tổng chi phí và sử dụng trên **mọi account**), hoặc chi tiết **theo tháng, theo giờ, theo tài nguyên**.
- **Tiết kiệm chi phí**: giúp chọn **Savings Plan tối ưu** để giảm giá trên hóa đơn.
- **Dự báo** mức sử dụng **tới 18 tháng** dựa trên lịch sử – hữu ích cho lập kế hoạch chi phí.

### Ví dụ
- **Chi phí hàng tháng theo dịch vụ AWS**: thấy một số instance (theo instance type) đắt hơn → tối ưu chi phí, tự hỏi: các instance này **dùng đúng chưa**, **dùng hết công suất chưa**, **đúng kích thước chưa**?
- **Theo giờ và theo tài nguyên**: thông tin chi phí EC2 ở cấp tài nguyên theo thời gian – xem từng giờ để hiểu rõ hóa đơn.
- **Savings Plan**: lựa chọn thay thế **Reserved Instance**. Cost Explorer hiện popup **khuyến nghị** Savings Plan dựa trên mức sử dụng, kèm **ước tính chi tiêu hàng tháng**.
- **Forecast**: dựa trên chi phí quá khứ, dự báo kèm **độ tin cậy** về số tiền dự kiến phải trả.

Đây có lẽ là **dịch vụ billing duy nhất** AWS sẽ hỏi trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Cost Explorer trong một bảng

| Tính năng | Chi tiết |
|---|---|
| Trực quan hóa | Dashboard, biểu đồ, báo cáo tùy chỉnh |
| Độ chi tiết | Tổng account → **tháng / ngày / giờ / tài nguyên** |
| Nhóm theo | Dịch vụ, account, region, **tag**, instance type… |
| Khuyến nghị | **Savings Plans**, Reserved Instances, **rightsizing** |
| Dự báo | **Tới 18 tháng** |

### Các công cụ chi phí liên quan

| Công cụ | Dùng để |
|---|---|
| **Cost Explorer** | **Phân tích, dự báo**, khuyến nghị Savings Plan |
| **AWS Budgets** | **Đặt ngân sách + cảnh báo** khi vượt (bài 031) |
| **Cost Anomaly Detection** | **ML phát hiện chi tiêu bất thường** (bài 376) |
| **Cost and Usage Report (CUR)** | Dữ liệu chi tiết nhất → S3 → Athena |
| **Compute Optimizer** | Khuyến nghị rightsizing EC2, Lambda, EBS… |

### 💡 Mẹo thi SAA
- **"Phân tích chi phí theo dịch vụ/tag, dự báo chi phí, chọn Savings Plan"** → **Cost Explorer**.
- **"Cảnh báo khi chi phí vượt ngưỡng đặt trước"** → **AWS Budgets**.
