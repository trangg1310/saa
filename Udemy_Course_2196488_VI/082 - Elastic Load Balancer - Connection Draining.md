# Bài 082 – ELB: Connection Draining (Deregistration Delay)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tính năng có thể ra thi: **Connection Draining**. Có **hai tên gọi**:
- Với **Classic Load Balancer**: gọi là **Connection Draining**.
- Với **ALB** hoặc **NLB**: gọi là **Deregistration Delay**.

**Ý tưởng:** cho instance **thời gian hoàn tất các request đang xử lý (in-flight / active request)** khi instance đang bị **hủy đăng ký (deregister)** hoặc bị đánh dấu **unhealthy**. Khi instance ở trạng thái draining, **ELB ngừng gửi request mới** tới nó.

**Sơ đồ:** 3 EC2, một cái chuyển sang **draining mode**.
- User **đã kết nối** tới instance đó được cho **đủ thời gian (draining period)** để hoàn tất kết nối và request hiện có; xong thì mọi kết nối được đóng.
- User **mới** kết nối tới ELB → ELB biết instance đang draining nên **chỉ tạo kết nối mới với các EC2 khác** (thứ 2, thứ 3).

**Tham số:**
- Đặt từ **1 đến 3.600 giây**.
- **Mặc định 300 giây (5 phút)**.
- Đặt **0** để **tắt** hoàn toàn (không draining).

**Chọn giá trị:**
- **Thấp**: tốt nếu request **ngắn** – ví dụ request dưới 1 giây → đặt khoảng **30 giây** → instance được drain nhanh và đưa offline (vd. để thay thế).
- **Cao**: nếu request **dài** – upload, long-lived request. Đánh đổi: instance **không biến mất sớm**, phải đợi hết thời gian draining.

---

## 2. Tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Tên | CLB: **Connection Draining** · ALB/NLB: **Deregistration Delay** |
| Phạm vi | 1 – 3.600 giây |
| Mặc định | **300 giây** |
| Tắt | Đặt **0** |
| Trong thời gian draining | Request **đang chạy** được hoàn tất; **không** gửi request **mới** |

### Mẹo thi SAA
- "Instance bị gỡ khỏi LB làm gián đoạn request đang xử lý" → cấu hình **Connection Draining / Deregistration Delay**.
- Request ngắn → giá trị **thấp**; upload/request dài → giá trị **cao**.
- Liên quan tới ASG: khi scale in, instance được drain trước khi terminate.
