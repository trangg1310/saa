# Bài 335 – VPC Flow Logs

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **VPC Flow Logs** – **thu thập thông tin về traffic IP** đi vào interface của bạn, ở ba cấp:
- **VPC Flow Logs** (cấp VPC);
- **Subnet Flow Logs**;
- **ENI Flow Logs** (Elastic Network Interface).

Rất hữu ích để **giám sát và troubleshoot sự cố kết nối** trong VPC.
- Gửi tới **Amazon S3**, **CloudWatch Logs**, **Kinesis Data Firehose**.
- Thu cả thông tin từ **interface do AWS quản lý**: **ELB, RDS, ElastiCache, Redshift, WorkSpaces, NAT Gateway, Transit Gateway**…

### Định dạng
Mỗi bản ghi: **version, account-id, interface-id, srcaddr, dstaddr, srcport, dstport, protocol, packets, bytes, start, end, action, log-status** – là **metadata** về gói tin mạng. Không cần thuộc, nhưng hiểu được gì từ đó:
- **srcaddr, dstaddr**: xác định **IP có vấn đề** – IP liên tục bị từ chối có thể có vấn đề, hoặc bạn đang bị một IP tấn công.
- **srcport, dstport**: xác định **port có vấn đề**.
- **action**: **ACCEPT** hoặc **REJECT** – thành công hay thất bại do **SG** hoặc **NACL**.
- Dùng để **phân tích mô hình sử dụng**, phát hiện **hành vi độc hại**, **port scan**…

**Truy vấn flow logs:** tốt nhất **Athena trên S3**; hoặc **phân tích streaming** bằng **CloudWatch Logs Insights**.

### Troubleshoot SG & NACL bằng flow logs
Dựa vào trường **action**. Nhớ: **NACL stateless**, **SG stateful**.

**Request đi vào:**
- **Inbound REJECT** → có thể **NACL hoặc SG** từ chối.
- **Inbound ACCEPT, Outbound REJECT** → **chỉ có thể là NACL** – vì SG stateful: inbound được phép thì outbound tự động được phép.

**Request đi ra:**
- **Outbound REJECT** → **NACL hoặc SG**.
- **Outbound ACCEPT, Inbound REJECT** → **NACL**.

### Kiến trúc
- Flow Logs → **CloudWatch Logs** → **CloudWatch Contributor Insights** → **top 10 IP** đóng góp nhiều traffic nhất vào VPC/ENI.
- Flow Logs → **CloudWatch Logs** → **metric filter** tìm **SSH hoặc RDP**; nếu nhiều hơn bình thường → **CloudWatch Alarm** → **SNS** cảnh báo – có gì đó đáng ngờ.
- Flow Logs → **S3** lưu trữ → **Athena** phân tích bằng **SQL** → trực quan hóa bằng **QuickSight**.

### Quyền
Có **IAM service role** gắn với dịch vụ VPC Flow Logs, phải có quyền publish log vào CloudWatch Logs: **`logs:CreateLogGroup`**, **`logs:CreateLogStream`**, **`logs:PutLogEvents`**.

---

## 2. Phân tích & tóm tắt kiến thức

### Flow Logs trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Cấp | **VPC / Subnet / ENI** |
| Đích | **S3**, **CloudWatch Logs**, **Data Firehose** |
| Bao gồm | ENI của ELB, RDS, ElastiCache, Redshift, WorkSpaces, NAT GW, TGW… |
| Phân tích | **Athena** (S3), **CloudWatch Logs Insights**, **Contributor Insights** |
| Quyền | IAM role: `logs:CreateLogGroup/CreateLogStream/PutLogEvents` |

### Ví dụ bản ghi
```text
2 123456789010 eni-1235b8ca123456789 172.31.16.139 172.31.16.21 20641 22 6 20 4249 1418530010 1418530070 ACCEPT OK
```

### Troubleshoot bằng action

| Request | Quan sát | Nguyên nhân |
|---|---|---|
| Vào | Inbound **REJECT** | NACL **hoặc** SG |
| Vào | Inbound ACCEPT, Outbound **REJECT** | **NACL** |
| Ra | Outbound **REJECT** | NACL **hoặc** SG |
| Ra | Outbound ACCEPT, Inbound **REJECT** | **NACL** |

### 💡 Mẹo thi SAA
- **"Phân tích traffic bị từ chối / IP tấn công"** → **VPC Flow Logs**.
- **"Top 10 IP"** → Flow Logs + **Contributor Insights**.
- **"Phân tích Flow Logs bằng SQL"** → **S3 + Athena**.
- Flow Logs **không** ghi nội dung gói tin (payload) → cần **Traffic Mirroring** (bài 342).
