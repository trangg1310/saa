# Bài 108 – Routing Policy: Simple

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Routing policy là gì?
**Routing policy** giúp Route 53 **trả lời truy vấn DNS**. Đừng nhầm chữ "routing": không giống load balancer **định tuyến traffic** tới EC2 backend. Đây là routing **ở góc độ DNS**: **traffic không đi qua DNS**. DNS chỉ **trả lời truy vấn**, rồi client biết phải gửi HTTP request tới đâu. DNS chỉ giúp **dịch hostname thành endpoint** client dùng được.

Route 53 hỗ trợ các routing policy: **Simple, Weighted, Failover, Latency-based, Geolocation, Multi-Value Answer, Geoproximity** (và IP-based). Sẽ học hết trong section.

### Simple Routing Policy
- Thường định tuyến traffic tới **một tài nguyên duy nhất** (đã dùng từ trước). Client hỏi `foo.example.com` → Route 53 trả "đi tới IP này" (A record).
- Có thể **chỉ định nhiều giá trị** trong cùng record. Nếu DNS trả về **nhiều giá trị**, **client sẽ chọn ngẫu nhiên** một cái. Ví dụ Route 53 trả 3 IP trong A record → client chọn ngẫu nhiên một.
- Nếu dùng **Alias** với Simple policy → **chỉ chỉ định được một tài nguyên AWS** làm target.
- Gọi là "simple" vì rất đơn giản → **không kết hợp được với health check**.

### Demo
- Tạo record **`simple.stephanetheteacher.com`**, loại A, giá trị = IP instance **ap-southeast-1**, **TTL = 20 giây**, routing policy **Simple routing** (có 6 lựa chọn ở đây, cộng một lựa chọn ở chỗ khác trong UI) → Create.
- Mở URL → "Hello World from … **ap-southeast-1b**".
- CloudShell (cài lại `bind-utils` vì máy khởi động lại): `dig` → A record, TTL 20, trỏ tới IP này.
- **Edit record**: nhập **nhiều IP** – IP ap-southeast-1 và IP **us-east-1** → Save.
- Sau khi TTL cũ hết hạn, `dig` → phần ANSWER có **2 kết quả** (2 IP). **Client tự chọn**.
- Refresh trình duyệt: 50% cơ hội tới us-east-1. Lần đầu vẫn ap-southeast-1b; đợi 20 giây, refresh → "Hello World from **us-east-1a**".

---

## 2. Tóm tắt kiến thức

| Đặc điểm Simple Routing | Chi tiết |
|---|---|
| Target | Thường **1 tài nguyên**; có thể **nhiều giá trị** trong 1 record |
| Nhiều giá trị | **Client chọn ngẫu nhiên** |
| Với Alias | Chỉ **1 tài nguyên AWS** |
| Health check | ❌ **Không hỗ trợ** |

### Danh sách routing policy của Route 53
Simple · Weighted · Failover · Latency · Geolocation · Geoproximity · IP-based · Multi-Value Answer

### Ghi nhớ
- DNS **không** chuyển tiếp traffic – chỉ trả lời truy vấn.
- Simple + nhiều IP ≠ load balancing thật sự (client tự chọn, không health check) → muốn có health check dùng **Multi-Value** (bài 117).
