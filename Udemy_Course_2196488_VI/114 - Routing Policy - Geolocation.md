# Bài 114 – Routing Policy: Geolocation

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Geolocation** rất khác **Latency-based**: dựa trên **vị trí thực tế của user**.

- Chỉ định theo **châu lục**, **quốc gia**, hoặc chi tiết hơn là **bang của Mỹ (US state)**. **Vị trí chính xác nhất được ưu tiên** chọn trước, rồi định tuyến tới IP tương ứng.
- Nên tạo **Default record** cho trường hợp **không khớp** vị trí nào.
- **Use cases**: **bản địa hóa website (localization)**, **hạn chế phân phối nội dung**, **cân bằng tải**…
- **Kết hợp được với health check**.

**Ví dụ bản đồ châu Âu:**
- User ở **Đức** → IP chứa **phiên bản tiếng Đức** của ứng dụng.
- User ở **Pháp** → IP chứa **phiên bản tiếng Pháp**.
- Mọi nơi khác → **Default** IP, có thể là **phiên bản tiếng Anh**.

### Demo
Tạo record **`geo.stephanetheteacher.com`**, loại A:
1. IP **ap-southeast-1**, routing **Geolocation**, location **Asia** (châu lục) → mọi user ở châu Á tới EC2 Singapore. Record ID tương ứng.
2. IP **us-east-1**, Geolocation, location **United States** (quốc gia). Record ID `US`. (Một cái chỉ định cả châu lục, một cái chỉ định quốc gia – không sao.)
3. IP **eu-central-1**, Geolocation, location **Default** → mọi thứ không khớp châu Á hoặc Mỹ. Record ID `Default EU`.
→ Create.

**Kiểm tra:**
- Giảng viên không ở Mỹ hay châu Á → mở URL → **eu-central-1** → default record hoạt động.
- VPN sang **Ấn Độ** (châu Á) → refresh → **tải mãi** → **timeout**. Gặp timeout trên AWS → nghĩ ngay tới **security group**. Vào security group ở Singapore → nhớ là đã **xóa rule HTTP** (để làm health check fail ở bài trước) → **thêm lại rule HTTP** → refresh → "Hello World from **ap-southeast-1b**" → châu Á hoạt động.
- VPN sang **Mỹ** → "Hello World from **us-east-1a**".
- VPN sang **Mexico** (ngay cạnh Mỹ nhưng không phải Mỹ) → **eu-central-1c** – vì là **default**, Mexico không có rule geolocation.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Geolocation |
|---|---|
| Tiêu chí | **Vị trí của user** (châu lục / quốc gia / bang Mỹ) |
| Ưu tiên | Vị trí **cụ thể nhất** |
| Default | **Nên tạo** cho trường hợp không khớp |
| Health check | ✅ |

### Geolocation vs Latency
| | Geolocation | Latency |
|---|---|---|
| Dựa trên | **Vị trí địa lý** của user | **Độ trễ mạng** |
| Mục đích | Localization, **hạn chế nội dung theo quốc gia**, tuân thủ pháp lý | Hiệu năng tốt nhất |

### Mẹo thi SAA
- "Nội dung bằng ngôn ngữ địa phương / chỉ phục vụ user ở quốc gia X / tuân thủ luật dữ liệu" → **Geolocation**.
- Không có default record và user ở vị trí không khớp → Route 53 trả **"no answer"**.
