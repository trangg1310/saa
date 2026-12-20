# Bài 163 – S3 Access Points

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Vấn đề
Một S3 bucket chứa nhiều dữ liệu: **finance**, **sales**…; nhiều user/group muốn truy cập dữ liệu của mình. Có thể viết một **bucket policy rất phức tạp** và ngày càng phình to – càng nhiều user và dữ liệu thì càng **khó quản lý**.

### Giải pháp – S3 Access Points
- **Finance access point**: nối tới dữ liệu finance qua **access point policy** (giống bucket policy) – cấp quyền **đọc/ghi** cho prefix **`/finance`**.
- **Sales access point**: access point policy riêng – cấp **đọc/ghi** cho prefix **`/sales`**.
- **Analytics access point**: trỏ tới **cả finance và sales**, nhưng **chỉ đọc** – policy read-only riêng.

→ Đã **chuyển việc quản lý bảo mật** từ bucket policy sang **các access point**, mỗi access point có bảo mật riêng. Với IAM permissions phù hợp:
- User finance chỉ truy cập phần **finance** của bucket.
- User sales chỉ truy cập **sales**.
- Nhóm analytics truy cập **cả finance và sales**.

Kết quả: **quản lý bảo mật đơn giản** – policy gắn với từng access point, **bucket policy đơn giản** → **mở rộng quyền truy cập** S3 dễ dàng.

### Tóm lại
- Access points **đơn giản hóa quản lý bảo mật** cho S3 bucket.
- Mỗi access point có **DNS name riêng** – dùng để kết nối.
- Origin: **Internet** hoặc **VPC** (traffic private).
- Gắn **access point policy** (giống bucket policy) → quản lý bảo mật ở quy mô lớn.

### VPC Origin
- Định nghĩa access point **truy cập private**: vd. EC2 trong VPC truy cập bucket **không qua internet**, thông qua access point có **VPC origin**.
- Cần tạo **VPC Endpoint** để truy cập access point – thành phần trong VPC cho phép kết nối private tới access point qua VPC origin.
- **VPC Endpoint Policy** phải **cho phép truy cập** cả **bucket đích** và **access point**.
- → Ba lớp bảo mật: **VPC endpoint policy**, **access point policy**, **bucket policy**.

---

## 2. Tóm tắt kiến thức

```
Users Finance  → Finance Access Point  (policy: R/W /finance)  ┐
Users Sales    → Sales Access Point    (policy: R/W /sales)    ├─> S3 Bucket (policy đơn giản)
Users Analytics→ Analytics AP          (policy: Read /finance,/sales) ┘
EC2 (VPC) → VPC Endpoint (endpoint policy) → AP (VPC origin) → Bucket
```

| Đặc điểm | Chi tiết |
|---|---|
| Mục đích | **Đơn giản hóa** bảo mật, tránh bucket policy khổng lồ |
| DNS | Mỗi access point **1 DNS name** |
| Origin | **Internet** hoặc **VPC** |
| Policy | **Access point policy** (giống bucket policy) |
| VPC origin | Cần **VPC Endpoint** + endpoint policy cho phép bucket & AP |

### Mẹo thi SAA
- "Nhiều team truy cập các prefix khác nhau của một bucket, bucket policy quá phức tạp" → **S3 Access Points**.
- "Truy cập bucket private từ VPC qua access point" → **VPC origin + VPC Endpoint**.
