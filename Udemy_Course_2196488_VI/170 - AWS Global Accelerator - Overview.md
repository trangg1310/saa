# Bài 170 – Tổng quan AWS Global Accelerator

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Vấn đề
Ứng dụng **toàn cầu**, user ở khắp nơi, nhưng ứng dụng chỉ triển khai ở **một Region** – vd. **ALB public ở Ấn Độ**. User ở Mỹ, châu Âu, Úc truy cập qua **internet công cộng** → đi qua **nhiều hop** router → **tăng độ trễ**, **rủi ro mất kết nối**, không đi thẳng vào hạ tầng Amazon.
→ Muốn đi vào **mạng AWS càng sớm càng tốt** để giảm độ trễ.

### Unicast IP vs Anycast IP
- **Unicast IP** (quen thuộc): **mỗi server một IP**. Client dùng IP `12.x` → tới server bên trái; dùng IP `98.x` → tới server bên phải.
- **Anycast IP**: **mọi server dùng chung một IP**, client được định tuyến tới **server gần nhất**. Nghe ngược đời nhưng đó là cách nó hoạt động.

### Global Accelerator hoạt động thế nào
- Dùng khái niệm **Anycast IP** và **mạng nội bộ toàn cầu của AWS** để định tuyến tới ứng dụng.
- User ở Mỹ không đi internet công cộng tới Ấn Độ, mà tới **edge location gần nhất**, rồi từ đó đi **thẳng tới ALB** qua **mạng nội bộ AWS**. Tương tự với Úc, châu Âu.
- Tạo **2 Anycast IP** **toàn cầu** cho ứng dụng → traffic tới **edge location gần nhất** của user → edge chuyển tới ứng dụng qua mạng private AWS – **ổn định hơn, ít trễ hơn**.
- Rất độc đáo: cung cấp **2 IP tĩnh toàn cầu** cho bất kỳ ứng dụng nào. Backend có thể là một ALB ở một Region, hoặc **nhiều ALB ở nhiều Region**.

### Đặc điểm
- Hoạt động với: **Elastic IP, EC2 instances, ALB, NLB** – **public hoặc private**.
- **Hiệu năng ổn định**: định tuyến thông minh tới edge location **độ trễ thấp nhất**, **failover nhanh giữa Region**.
- **Không có vấn đề cache phía client**: client không cache gì vì **2 Anycast IP không đổi**.
- Dùng **mạng nội bộ AWS** sau edge location.
- **Health checks**: kiểm tra sức khỏe ứng dụng; nếu health check fail ở một ALB/Region → **failover tự động dưới 1 phút** tới endpoint healthy → tuyệt vời cho **disaster recovery**.
- **Bảo mật**: chỉ có **2 IP bên ngoài** cần client **whitelist**; **bảo vệ DDoS tự động** nhờ **AWS Shield**.

### Global Accelerator vs CloudFront
**Giống nhau:**
- Dùng **cùng mạng toàn cầu AWS** và **edge locations**.
- Đều **tích hợp AWS Shield** chống DDoS.

**Khác nhau:**
- **CloudFront**:
  - Tăng hiệu năng cho **nội dung cache được** (ảnh, video) và **nội dung động** (API acceleration, dynamic site delivery).
  - Nội dung **phục vụ tại edge** – thỉnh thoảng edge mới lấy từ origin; phần lớn phục vụ từ cache.
- **Global Accelerator**:
  - Tăng hiệu năng cho nhiều loại ứng dụng qua **TCP hoặc UDP**.
  - **Proxy gói tin** từ edge tới ứng dụng ở một hoặc nhiều Region – **mọi request vẫn tới ứng dụng**, **không có cache**.
  - Phù hợp: use case **không phải HTTP** – **gaming (UDP)**, **IoT (MQTT)**, **Voice over IP**; hoặc HTTP cần **IP tĩnh toàn cầu**; hoặc cần **failover Region nhanh và xác định (deterministic)**.

Global Accelerator là dịch vụ mới và **sẽ xuất hiện trong đề thi**.

---

## 2. Tóm tắt kiến thức

| | **CloudFront** | **Global Accelerator** |
|---|---|---|
| Mạng | Edge AWS | Edge AWS |
| DDoS | Shield | Shield |
| Cache | **Có** – phục vụ tại edge | **Không** – proxy tới backend |
| Giao thức | HTTP/HTTPS (cache + dynamic) | **TCP / UDP** |
| IP | Không có IP tĩnh | **2 Anycast IP tĩnh** toàn cầu |
| Failover | — | Health check, **< 1 phút** |
| Use case | Website, ảnh, video, API | **Gaming, IoT, VoIP**, cần **static IP**, DR nhanh |

### Mẹo thi SAA
- "**Static IP toàn cầu** cho ứng dụng multi-Region" → **Global Accelerator**.
- "UDP, gaming, VoIP, IoT, giảm latency toàn cầu" → **Global Accelerator**.
- "Cache nội dung tĩnh toàn cầu" → **CloudFront**.
- Endpoint hỗ trợ: **EIP, EC2, ALB, NLB** (public/private).
