# Bài 267 – CloudWatch Logs: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào **CloudWatch console → Logs → Log management** để thấy mọi **log group**. Log do dịch vụ AWS tạo có tên như `/aws/glue`, `/aws/kinesis`, `/aws/lambda`…

### Tạo log group
**Create log group**, ví dụ **demo-logs**. Đặt **retention**, **log class** (**Standard** hoặc **Infrequent Access**), **KMS key** nếu muốn mã hóa, và **deletion protection** để tránh xóa nhầm. Sau đó ứng dụng gửi log vào log group này.

### Xem log của Lambda
Ta có Lambda **HelloWorld** (nếu chưa có: tạo function từ blueprint hello world Python). Khi chạy, output được gửi thẳng vào CloudWatch Logs.
- **Log streams**: mỗi stream đại diện các lần chạy của Lambda instance (log stream có thể là gì tùy dịch vụ). Trong mỗi stream có **timestamp** và **message** (nội dung dòng log). Rất tiện để **debug** khi có lỗi.

### Metric Filter
Tìm **số lần xuất hiện** của một chuỗi/mẫu trong log và **tạo metric** từ đó – rất tốt để tạo **alarm**.
- Nhập filter pattern (cú pháp riêng, không cần học kỹ). Ví dụ `INFO` → **Test pattern** trên dữ liệu mẫu → tìm thấy 2 dòng.
- Chọn log stream của function, thử `START` → thấy các dòng START. "START RequestId" = mỗi lần Lambda khởi chạy (metric này Lambda đã có sẵn, nhưng ta tự tạo lại). Cẩn thận false positive – tinh chỉnh pattern cho chính xác hơn.
- Đặt tên filter **DemoFilterLambda**, **namespace** `DemoNamespace`, **metric name** `CountStartLambda`, **metric value** = 1 mỗi lần khớp; có thể thêm **dimension** (multi-account, multi-region, organization). **Create**.
- Metric **chỉ được điền với giá trị mới**, không tính dữ liệu lịch sử. Chạy **Test** function vài lần, đợi → biểu đồ có điểm dữ liệu.
- Từ metric filter có thể **tạo alarm**: ví dụ nếu **> 10** lần START trong 5 phút → báo động. Đây là **alarm dựa trên CloudWatch Logs qua metric**.

### Các thao tác khác
- **Edit retention**;
- **Export data to Amazon S3** (dump dữ liệu);
- **Start tailing** – xem log **real-time** (Live Tail, bài 268);
- **Subscription filters** – stream log sang dịch vụ khác: **OpenSearch**, **Kinesis**, **Data Firehose**, **Lambda** (4 đích hiện có).

### Logs Insights
Query log bằng **Logs Insights QL**: nhập query → **Run query** → kết quả (ví dụ 70 dòng), có **biểu đồ theo thời gian**. Có **facets/fields** gợi ý, và **saved queries / sample queries**: 25 log mới nhất, **số exception mỗi 5 phút**, **thống kê độ trễ** theo khoảng 5 phút (max, min, avg, bin 5m)… Phần này cho thực tế, đề thi không yêu cầu viết query.

---

## 2. Phân tích & tóm tắt kiến thức

### Metric Filter → Alarm
```text
Log events ──(filter pattern "START RequestId")──► Metric DemoNamespace/CountStartLambda (+1 mỗi khớp)
                                                    │
                                                    └─► CloudWatch Alarm (> 10 / 5 phút) ─► SNS
```
- Metric filter **không áp dụng ngược** cho log cũ.

### Tùy chọn log group

| Tùy chọn | Ý nghĩa |
|---|---|
| Retention | 1 ngày → 10 năm / never expire |
| Log class | **Standard** / **Infrequent Access** (rẻ hơn, ít tính năng) |
| KMS | Mã hóa bằng key riêng |
| Deletion protection | Chống xóa nhầm |

### Query mẫu Logs Insights
```sql
fields @timestamp, @message
| filter @message like /Exception/
| stats count(*) as exceptions by bin(5m)
| sort @timestamp desc
```

### 💡 Mẹo thi SAA
- **"Báo động khi log có chữ ERROR quá N lần"** → **Metric Filter + CloudWatch Alarm**.
