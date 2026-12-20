# Bài 336 – VPC Flow Logs: Thực hành + Athena

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Flow log #1 → S3
**DemoVPC → Flow Logs → Create flow log**, tên **DemoS3FlowLog**:
- **Filter**: **Accept**, **Reject** hoặc **All**. Debug traffic không qua được thì **Reject** hữu ích hơn; còn lại All/Accept.
- **Maximum aggregation interval**: chọn **1 phút** cho demo nhanh – nhưng sinh nhiều bản ghi hơn, ghi vào S3/CloudWatch mỗi phút **có thể đắt**; **10 phút** thường tốt hơn.
- **Destination**: **CloudWatch Logs** (chọn log group), **S3** (ARN bucket), hoặc **Kinesis Data Firehose** (cùng account hoặc khác account) → chọn **S3**.
- Tạo bucket `demo-stephane-vpc-flow-logs-v2` cùng region, copy **ARN** dán vào. Một **bucket policy** được **tự động tạo** để dịch vụ VPC gửi dữ liệu vào bucket.
- **Format**: mặc định AWS → **Create flow log**.

### Flow log #2 → CloudWatch Logs
**DemoFlowLogCloudWatchLogs**: All traffic, 1 phút, đích **CloudWatch Logs** – cần **log group** và **IAM role**:
- **IAM role**: **custom trust policy** với principal `"Service": "vpc-flow-logs.amazonaws.com"` → role được VPC Flow Logs assume. Permission **CloudWatchLogsFullAccess**. Tên **flowlogsrole**.
- **Log group**: CloudWatch Logs → **Create log group** **VPCFlowLogs**, retention **1 ngày**.
- Tạo flow log.

### Xem dữ liệu
- **S3**: thư mục **AWSLogs → … → vpcflowlogs → eu-central-1 → ngày** → file flow log.
- **CloudWatch Logs**: có **log stream mỗi ENI**. Tìm ENI của BastionHost (Networking → `eni-…0835`) → stream tương ứng → thấy traffic tới EC2: **nhiều IP public cố truy cập** nhưng bị **REJECT** – kẻ tấn công **quét Internet** tìm lỗ hổng. Nếu một IP quá phiền, có thể **chặn ở NACL**. Nếu EC2 tự kết nối ra ngoài (vd Google) sẽ thấy cả **ACCEPT**.
- Dùng **CloudWatch Logs** cho **metric filter / phân tích real-time** (bị tấn công, nhiều traffic bị từ chối); dùng **S3** cho **phân tích lớn** bằng **Athena**.

### Query bằng Athena
1. **Query result location**: tạo bucket `demo-athena-stephane-v2`, đặt `s3://demo-athena-stephane-v2/athena/` → Save.
2. Tìm "**AWS VPC flow logs Athena**" → tài liệu có câu lệnh **CREATE EXTERNAL TABLE** → dán vào Athena, sửa **LOCATION**: `s3://<bucket>/AWSLogs/<account-id>/vpcflowlogs/<region>/` (copy S3 URI) → chạy → bảng **vpc_flow_logs** có **partition**.
3. Chạy **ALTER TABLE … ADD PARTITION** cho ngày (vd `2021-10-06`) với đường dẫn S3 tương ứng – khá thủ công, **Glue** có thể tự động hóa.
4. **SELECT** tìm traffic **REJECT** → 46 kết quả: ngày, interface-id, srcaddr, action, protocol 6… Có thể query phức tạp: **group by IP** để xem ai tấn công nhiều nhất…

### Dọn dẹp
Xóa các flow log để tránh chi phí liên tục.

---

## 2. Phân tích & tóm tắt kiến thức

### Cấu hình flow log

| Mục | Lựa chọn |
|---|---|
| Filter | Accept / **Reject** / All |
| Aggregation | **1 phút** / **10 phút** (mặc định) |
| Destination | **S3** (bucket policy tự tạo) / **CloudWatch Logs** (cần **IAM role** + log group) / Firehose |

### Trust policy cho role CloudWatch Logs
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Service": "vpc-flow-logs.amazonaws.com" },
    "Action": "sts:AssumeRole"
  }]
}
```

### Athena
```sql
ALTER TABLE vpc_flow_logs ADD PARTITION (`date`='2021-10-06')
  LOCATION 's3://<bucket>/AWSLogs/<acct>/vpcflowlogs/eu-central-1/2021/10/06';

SELECT day_of_week, interface_id, srcaddr, action, protocol
FROM vpc_flow_logs
WHERE action = 'REJECT' AND protocol = 6
LIMIT 100;
```

### 💡 Ghi nhớ
- **CloudWatch Logs** → real-time, metric filter, alarm.
- **S3 + Athena** → phân tích batch, lưu trữ lâu, rẻ.
