# Bài 078 – ELB: Sticky Sessions (Session Affinity)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Sticky sessions** (hay **session affinity**) cho ELB: client gửi nhiều request tới load balancer sẽ **luôn được cùng một instance backend phản hồi**.

Ví dụ: ALB với 2 EC2 và 3 client.
- Client 1 gửi request → tới EC2 thứ nhất → request tiếp theo **cũng tới EC2 đó** (khác với hành vi thông thường là trải đều request ra mọi instance).
- Client 2 → EC2 thứ hai → mọi request đi đó. Tương tự client 3.

Áp dụng được cho **Classic Load Balancer, Application Load Balancer và Network Load Balancer**.

**Cơ chế:** một **cookie** được gửi kèm request từ client tới LB, có **stickiness** và **thời hạn (expiration)**. Khi cookie hết hạn, client có thể được chuyển tới EC2 khác.

**Use case:** đảm bảo user kết nối tới cùng backend instance để **không mất session data** – có thể chứa thông tin quan trọng như **trạng thái đăng nhập**.

**Nhược điểm:** bật stickiness có thể gây **mất cân bằng tải** giữa các EC2 nếu một số instance có những user "rất dính".

### Các loại cookie
**1. Application-based cookie**
- **Custom cookie**: do **target (ứng dụng)** tạo ra. Có thể chứa thuộc tính tùy chỉnh ứng dụng cần. **Tên cookie phải chỉ định riêng cho từng target group**. **Không được dùng** các tên **AWSALB, AWSALBAPP, AWSALBTG** (đã dành riêng cho ELB).
- **Application cookie**: do **load balancer** tạo ra, tên **AWSALBAPP**.
- Thời hạn có thể do **ứng dụng** chỉ định.

**2. Duration-based cookie**
- Do **load balancer** tạo ra, tên **AWSALB** (ALB) hoặc **AWSELB** (CLB).
- Hết hạn sau **một khoảng thời gian cụ thể** do load balancer đặt.

Không cần nhớ chính xác tên cookie, chỉ cần nhớ có **application-based** và **duration-based**, mỗi loại có tên riêng. Kiến thức này sẽ liên quan khi học **CloudFront**.

### Demo
Mở load balancer, refresh → traffic luân phiên giữa các instance.

Bật sticky sessions **ở cấp target group**: target group → **Actions → Edit attributes** → **Target selection configuration → Stickiness: On**. Hai loại:
- **Load balancer generated cookie**: đặt **duration từ 1 giây tới 7 ngày**.
- **Application-based cookie**: cùng thiết lập nhưng phải nhập **App cookie name**, ví dụ `MYCUSTOMCOOKIEAPP`.

Chọn **Load balancer generated cookie**, mặc định **1 ngày** → Save changes.

Mở **Developer Tools** (Web Developer Tools, Chrome/Firefox tương tự) → tab **Network** → refresh nhiều lần: **luôn cùng một instance** trả lời. Trong request GET → tab **Cookies**:
- **Response cookie**: cookie hết hạn ngày mai, có path và value.
- **Request cookie**: trình duyệt gửi lại cookie đó cho LB.
→ Nhờ cookie được gửi qua lại mà stickiness hoạt động.

Cuối cùng: vào target group → Edit attributes → **tắt stickiness** để trở lại bình thường.

---

## 2. Tóm tắt kiến thức

| Loại cookie | Ai tạo | Tên | Thời hạn |
|---|---|---|---|
| Application-based – **Custom** | Ứng dụng (target) | Tùy chọn (≠ AWSALB, AWSALBAPP, AWSALBTG) | Ứng dụng quyết định |
| Application-based – **Application cookie** | Load balancer | **AWSALBAPP** | Ứng dụng quyết định |
| **Duration-based** | Load balancer | **AWSALB** (ALB) / **AWSELB** (CLB) | 1 giây – 7 ngày |

### Mẹo thi SAA
- "User bị đăng xuất / mất session khi request tới instance khác" → bật **sticky sessions**.
- Tác dụng phụ: **mất cân bằng tải**.
- Kiến trúc tốt hơn: lưu session ra ngoài (**ElastiCache / DynamoDB**) → ứng dụng **stateless** (bài 123).
- Cấu hình stickiness ở **target group**.
