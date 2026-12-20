# Bài 106 – Route 53: TTL (Time To Live)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### TTL là gì?
Client gửi DNS request cho `myapp.example.com` tới Route 53 → nhận trả lời: "**A record**, đây là IP, **TTL = 300 giây**". TTL nghĩa là: "client hãy **cache kết quả này trong thời gian TTL**".
- Trong 300 giây, nếu client truy cập lại cùng hostname, client **không gửi truy vấn DNS nữa** vì đã có câu trả lời trong cache.
- Lý do: không muốn truy vấn DNS quá thường xuyên vì record ít thay đổi. Client dùng câu trả lời đó để gửi HTTP request tới web server.

### Hai thái cực
- **TTL cao** (vd. **24 giờ**):
  - **Ít traffic tới Route 53** (kết quả được cache 24h).
  - Client có thể giữ **record cũ** – muốn đổi record phải đợi 24h để mọi client có record mới.
- **TTL thấp** (vd. **60 giây**):
  - **Nhiều traffic** tới DNS → **tốn tiền hơn** (Route 53 tính phí theo số request).
  - Record bị cũ **trong thời gian ngắn hơn** → **đổi record nhanh và dễ** hơn.

**Chiến lược khi sắp đổi record:** **giảm TTL** (vd. trong 24h) → khi chắc chắn mọi client đã có TTL thấp → **đổi giá trị record** (cập nhật nhanh cho mọi người) → **tăng TTL** trở lại.

**TTL bắt buộc với mọi record, trừ Alias record** (bài sau).

### Demo
- Tạo record **`demo.stephanetheteacher.com`**, loại A, giá trị = IP instance **eu-central-1**, **TTL = 120 giây** (bấm nút "1m" hai lần) → Create.
- Firefox gặp vấn đề nên dùng **Chrome**: mở `demo.stephanetheteacher.com` → tới instance eu-central-1 → record A hoạt động.
- CloudShell: `nslookup` → đúng địa chỉ; `dig` → phần ANSWER hiển thị TTL **115**. Chạy lại `dig` → **98** → TTL đang **đếm ngược** – trong 98 giây tiếp theo vẫn nhận cùng câu trả lời vì đang được cache.
- Nhanh tay **sửa record** sang IP **ap-southeast-1** → Save.
- Chạy `dig` lại → **vẫn IP cũ**, còn 66 giây cache. Refresh Chrome → **vẫn eu-central-1** – vì record được cache 2 phút.
- Chỉ khi cache hết hạn, CLI/trình duyệt mới hỏi lại Route 53 và nhận IP mới.
- Đợi khoảng 1 phút → refresh Chrome → "Hello World from **ap-southeast-1b**"; `dig` → **TTL mới 120**, **IP mới**.

---

## 2. Tóm tắt kiến thức

| TTL | Traffic tới Route 53 | Chi phí | Tốc độ cập nhật record |
|---|---|---|---|
| **Cao** (24h) | Thấp | Thấp | **Chậm** (record cũ lâu) |
| **Thấp** (60s) | Cao | Cao | **Nhanh** |

### Chiến lược đổi record
1. Hạ TTL xuống thấp → đợi TTL cũ hết hạn.
2. Đổi giá trị record.
3. Tăng TTL trở lại.

### Mẹo thi SAA
- TTL **bắt buộc** cho mọi record **trừ Alias**.
- Đã đổi record mà client vẫn vào IP cũ → do **TTL cache** chưa hết hạn.
- `dig` hiển thị **TTL còn lại** (đếm ngược).
