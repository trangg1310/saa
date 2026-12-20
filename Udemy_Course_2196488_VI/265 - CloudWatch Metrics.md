# Bài 265 – CloudWatch Metrics

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon CloudWatch**, bắt đầu với **CloudWatch Metrics**. CloudWatch cung cấp metric cho **mọi dịch vụ** trên AWS → giám sát được mọi thứ trong account.

### Khái niệm
- **Metric** là một **biến số** muốn giám sát. Ví dụ EC2: **CPUUtilization**, **NetworkIn**…; S3: **kích thước bucket**…
- Metric thuộc về **namespace** – về cơ bản **mỗi dịch vụ một namespace**.
- **Dimension** là **thuộc tính của metric**, ví dụ CPUUtilization gắn với một **instance ID** cụ thể, hoặc một **môi trường** cụ thể… Tối đa **30 dimension mỗi metric**.
- Metric dựa trên thời gian → phải có **timestamp**.
- Có nhiều metric thì tạo **CloudWatch Dashboard** để xem cùng lúc.
- **Custom Metrics**: thay vì chỉ dùng metric các dịch vụ cung cấp, tự tạo metric riêng. Ví dụ **lấy memory usage từ EC2** – use case kinh điển của custom metric.

### Metric Streams
**Stream liên tục** CloudWatch Metrics **ra ngoài CloudWatch** tới đích tùy chọn, **gần thời gian thực**, độ trễ thấp:
- Đích là **Kinesis Data Firehose**, từ đó đi đâu cũng được: **S3** (rồi phân tích bằng **Athena**), **Redshift** (data warehouse cho metric), **OpenSearch** (dashboard, analytics).
- Hoặc gửi thẳng tới **bên thứ ba**: **Datadog, Dynatrace, New Relic, Splunk, Sumo Logic**…
- Có thể stream **mọi namespace** hoặc **lọc một số namespace**.

### Console
**CloudWatch → Metrics**: thấy mọi **namespace** theo dịch vụ: ELB, Auto Scaling, EBS, EC2, EFS… Chọn **EC2 → Per-Instance Metrics**, tìm **CPUCreditBalance** của một instance, chọn khoảng thời gian **1 tháng**. Dữ liệu có **mỗi 5 phút** vì **detailed monitoring** chưa bật; nếu bật thì có **mỗi 1 phút**.

Có thể lọc theo thời gian, đổi kiểu hiển thị (**Stacked area, Line, Number, Pie**), **thêm vào dashboard**, **tải CSV**, **chia sẻ**; lọc theo region, dimension, resource ID…

---

## 2. Phân tích & tóm tắt kiến thức

### Khái niệm cốt lõi

| Khái niệm | Ý nghĩa | Ví dụ |
|---|---|---|
| **Namespace** | Nhóm metric theo dịch vụ | `AWS/EC2`, `AWS/S3` |
| **Metric** | Biến số giám sát | `CPUUtilization` |
| **Dimension** | Thuộc tính (≤ **30**) | `InstanceId=i-123` |
| **Timestamp** | Bắt buộc | – |
| **Dashboard** | Xem nhiều metric | – |
| **Custom metric** | Tự đẩy metric (`PutMetricData`) | **RAM của EC2** |

### Độ phân giải metric EC2

| Chế độ | Chu kỳ |
|---|---|
| Basic (mặc định) | **5 phút** |
| **Detailed monitoring** (tốn phí) | **1 phút** |
| Custom high-resolution | tới **1 giây** |

### Metric Streams
```text
CloudWatch Metrics ──stream (near real-time)──► Data Firehose ──► S3 (+Athena) / Redshift / OpenSearch
                  └────────────────────────────► Datadog, Dynatrace, New Relic, Splunk, Sumo Logic
```

### 💡 Mẹo thi SAA
- **EC2 mặc định không có metric RAM** → cần **custom metric** (thường qua **CloudWatch Unified Agent**, bài 269).
- **"Metric mỗi 1 phút cho EC2"** → **Detailed monitoring**.
- **"Đẩy metric liên tục ra hệ thống bên ngoài"** → **CloudWatch Metric Streams**.
