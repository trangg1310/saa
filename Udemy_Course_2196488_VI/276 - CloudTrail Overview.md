# Bài 276 – Tổng quan AWS CloudTrail

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **CloudTrail** – cách để có **quản trị (governance), tuân thủ (compliance) và kiểm toán (audit)** cho AWS account. CloudTrail **bật mặc định**.

### Chức năng
- Cho bạn **lịch sử mọi sự kiện và API call** trong account – từ **console, SDK, CLI**, và **các dịch vụ AWS khác**.
- Có thể đưa log CloudTrail vào **CloudWatch Logs** hoặc **Amazon S3**.
- Tạo **trail** áp dụng cho **mọi region** hoặc **một region** – ví dụ gom lịch sử sự kiện mọi region về **một S3 bucket**.

**Ví dụ:** ai đó xóa thứ gì trên AWS, ví dụ **EC2 instance bị terminate**, muốn biết **ai làm**? → xem **CloudTrail**, vì nó có API call đó, biết **ai làm gì và khi nào**.

CloudTrail ở giữa; hành động từ SDK, CLI, console, **IAM user, IAM role**, hay dịch vụ khác đều nằm trong CloudTrail console. Muốn giữ sự kiện **hơn 90 ngày** → gửi vào **CloudWatch Logs** hoặc **S3**.

### Ba loại sự kiện
**1. Management Events** – thao tác trên **tài nguyên** trong account:
- Ví dụ cấu hình bảo mật: **IAM AttachRolePolicy**; **tạo subnet**; **thiết lập logging**…
- **Mặc định**, trail **luôn ghi** Management Events.
- Tách được **Read Events** (không sửa tài nguyên, vd liệt kê user IAM, liệt kê EC2) và **Write Events** (có thể sửa tài nguyên, vd xóa bảng DynamoDB). Write events quan trọng hơn vì có thể **gây thiệt hại**.

**2. Data Events** – **mặc định không ghi** vì **khối lượng lớn**:
- **Hoạt động cấp object S3**: **GetObject, DeleteObject, PutObject** – xảy ra rất nhiều. Tách được Read (GetObject) và Write (DeleteObject, PutObject).
- **Hoạt động thực thi Lambda**: API **Invoke** – biết Lambda được gọi bao nhiêu lần; cũng có thể rất nhiều.

**3. CloudTrail Insights Events.**

### CloudTrail Insights
Khi có quá nhiều Management Events trên mọi dịch vụ, rất khó biết điều gì **bất thường**. **CloudTrail Insights** (phải **bật** và **trả phí**) phân tích sự kiện để **phát hiện hoạt động bất thường**, ví dụ:
- **Provision tài nguyên không chính xác**;
- **Chạm giới hạn dịch vụ (service limits)**;
- **Bùng nổ hành động IAM**;
- **Khoảng trống trong bảo trì định kỳ**.

Cách hoạt động: CloudTrail phân tích hoạt động quản trị bình thường để tạo **baseline**, rồi **liên tục phân tích các write event** để phát hiện **mẫu bất thường**. Insights Events xuất hiện trong **CloudTrail console**, có thể gửi tới **S3**, và sinh **sự kiện EventBridge** để tự động hóa (ví dụ gửi email).

### Lưu giữ sự kiện
- Sự kiện mặc định lưu **90 ngày** trong CloudTrail rồi bị xóa.
- Muốn giữ lâu hơn (ví dụ audit chuyện 1 năm trước) → **log vào S3**, rồi dùng **Athena** để phân tích.
- Management, Data, Insights Events → CloudTrail (90 ngày) → **S3** (dài hạn) → **Athena** (query serverless).

---

## 2. Phân tích & tóm tắt kiến thức

### Ba loại sự kiện

| Loại | Ví dụ | Mặc định ghi? |
|---|---|---|
| **Management Events** (Read/Write) | AttachRolePolicy, CreateSubnet, TerminateInstances | ✅ **Có** |
| **Data Events** (Read/Write) | **S3 GetObject/PutObject/DeleteObject**, **Lambda Invoke** | ❌ **Không** (khối lượng lớn) |
| **Insights Events** | Hoạt động **bất thường** | ❌ (bật & trả phí) |

### Retention
```text
Events ─► CloudTrail Event history (90 ngày)
       └─► Trail ─► S3 (dài hạn) ─► Athena (query)
                 └─► CloudWatch Logs (metric filter, alarm)
```

### CloudTrail Insights
```text
Management (write) events ─► baseline ─► phát hiện bất thường ─► Insights event
                                                                  ├─► CloudTrail console
                                                                  ├─► S3
                                                                  └─► EventBridge (tự động hóa)
```

### 💡 Mẹo thi SAA
- **"Ai đã xóa / terminate / thay đổi tài nguyên?"** → **CloudTrail**.
- **"Audit truy cập object S3"** → bật **Data Events** cho S3.
- **"Giữ log API > 90 ngày và truy vấn"** → **Trail → S3 → Athena**.
- **"Phát hiện hoạt động API bất thường"** → **CloudTrail Insights**.
- Trail **mọi region** để không bỏ sót.
