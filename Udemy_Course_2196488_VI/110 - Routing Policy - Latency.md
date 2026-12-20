# Bài 110 – Routing Policy: Latency-based

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Latency-based routing policy** rất dễ hiểu: chuyển hướng tới tài nguyên có **độ trễ thấp nhất** – tức gần ta nhất (về mạng). Rất hữu ích khi **độ trễ là ưu tiên hàng đầu** của website/ứng dụng.

- Độ trễ được đo dựa trên **tốc độ user kết nối tới AWS Region gần nhất** được xác định cho record đó.
- Ví dụ: user ở **Đức** nhưng độ trễ thấp nhất lại tới tài nguyên ở **Mỹ** → sẽ được chuyển tới Mỹ.
- **Kết hợp được với health check** (bài sau).

**Bản đồ thế giới:** triển khai ứng dụng ở **us-east-1** và **ap-southeast-1**. User ở khắp thế giới, Route 53 đánh giá độ trễ: user có độ trễ thấp nhất tới ALB us-east-1 → đi đó; số còn lại → ap-southeast-1.

### Demo
Tạo record **`latency.stephanetheteacher.com`**:
1. Giá trị IP **ap-southeast-1**, routing policy **Latency**. Vì chỉ nhập **IP**, phải **chỉ định Region** của record: **ap-southeast-1 (Singapore)**. Lý do: Route 53 không đủ "thông minh" để biết IP này thuộc EC2 ở Singapore (IP có thể ở bất kỳ đâu trên thế giới). Record ID `ap-southeast-1`.
2. Add another record: cùng tên, IP **us-east-1**, Latency, Region **us-east-1**, record ID `us-east-1`.
3. Thêm record: IP **eu-central-1**, Latency, Region **eu-central-1**.
→ 3 record được tạo.

**Kiểm tra:**
- Giảng viên đang ở **châu Âu** → mở URL → "Hello World from … **eu-central-1c**". `dig` trên CloudShell → **một giá trị** – IP eu-central-1. Refresh mãi vẫn vậy vì độ trễ tới eu-central-1 không đổi.
- Dùng **VPN** sang **Canada** → độ trễ gần nhất là **Mỹ** → refresh → "Hello World from **us-east-1a**". Khi đổi vị trí bằng VPN, cache DNS trên laptop bị xóa nên lấy được giá trị mới ngay. Còn `dig` trên CloudShell vẫn trả **eu-central-1** vì CloudShell **nằm ở eu-central-1**.
- VPN sang **Hồng Kông** (gần Singapore) → "Hello World from **ap-southeast-1b**".

Latency records hoạt động rất tốt và được dùng phổ biến.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Chi tiết |
|---|---|
| Tiêu chí | **Độ trễ thấp nhất** giữa user và **AWS Region** |
| Cấu hình | Mỗi record gắn với **một Region** (phải chỉ định nếu dùng IP) |
| Health check | ✅ |
| Lưu ý | Gần về **địa lý** ≠ độ trễ thấp nhất (vd. Đức → Mỹ có thể xảy ra) |

### Mẹo thi SAA
- "Ưu tiên **độ trễ thấp nhất / trải nghiệm nhanh nhất** cho user toàn cầu" → **Latency routing**.
- Phân biệt: **Geolocation** = dựa vào **vị trí user** (quốc gia/châu lục), không phải độ trễ.
- Kiểm thử từ vị trí khác → dùng **VPN**; nhớ **cache DNS cục bộ** có thể làm kết quả chưa đổi.
