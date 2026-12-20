# Bài 154 – S3 CORS (Cross-Origin Resource Sharing)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**CORS – Cross-Origin Resource Sharing**. Cần biết cho **một câu hỏi** trong đề thi; giải thích kỹ sẽ giúp trả lời rất dễ.

### Origin là gì?
**Origin** = **scheme (protocol) + host (domain) + port**.
- Ví dụ `https://www.example.com`: port ngầm định **443** (HTTPS), protocol **HTTPS**, domain **www.example.com**.

**CORS** là **cơ chế bảo mật của trình duyệt web** để **cho phép hoặc từ chối** request tới **origin khác** khi đang truy cập origin chính.
- **Same origin**: cùng scheme, host, port – vd. `http://example.com/app1` và `http://example.com/app2`.
- **Different origins**: vd. `http://www.example.com` và `http://other.example.com`.

Nếu trình duyệt đang ở một website và cần gửi request tới website khác, request **không được thực hiện** trừ khi **origin kia cho phép** bằng **CORS headers** – header **`Access-Control-Allow-Origin`**.

### Cơ chế (sơ đồ)
- Web server origin: `https://www.example.com`; web server cross-origin: `https://www.other.com`.
1. Trình duyệt gửi HTTPS request tới origin, nhận `index.html` – trong đó yêu cầu lấy thêm ảnh từ `www.other.com`.
2. Trình duyệt có bảo mật tích hợp → gửi **preflight request** (**OPTIONS**) tới cross-origin: "Cho tôi options của `www.other.com`, origin của tôi là `https://www.example.com`".
3. Cross-origin server (nếu cấu hình CORS) trả lời: "Tôi **cho phép** origin `example.com` với các method **GET, PUT, DELETE**" → đây là **CORS headers**.
4. Trình duyệt hài lòng với CORS headers → gửi request thật để lấy file.

### Áp dụng cho Amazon S3
- Client gửi **cross-origin request** tới S3 bucket → phải **bật đúng CORS headers** trên bucket. **Câu hỏi thi rất phổ biến.**
- Có thể cho phép **một origin cụ thể** hoặc **`*`** (mọi origin).

**Ví dụ:**
- Bucket `my-bucket-html` bật **static website**, chứa `index.html`.
- Bucket `my-bucket-assets` chứa **ảnh**, cũng bật static website.
- Trình duyệt lấy `index.html` từ bucket đầu; trong đó có ảnh ở bucket kia → request tới `images/coffee.jpg` với **host là bucket assets** nhưng **origin là bucket html**.
- Nếu bucket assets **chưa cấu hình CORS** → **từ chối**; nếu có → trả về đúng headers → lấy được ảnh.

→ CORS là bảo mật trình duyệt, cho phép lấy ảnh/asset/file từ một S3 bucket khi request **xuất phát từ origin khác**.

---

## 2. Tóm tắt kiến thức

| Khái niệm | Chi tiết |
|---|---|
| **Origin** | scheme + host + port |
| **CORS** | Bảo mật **phía trình duyệt** |
| **Preflight** | Request **OPTIONS** kèm header `Origin` |
| Header phản hồi | `Access-Control-Allow-Origin`, `Access-Control-Allow-Methods` |
| Trên S3 | Cấu hình **CORS** ở **bucket đích (cross-origin)**, cho phép origin cụ thể hoặc `*` |

### Mẹo thi SAA
- "Website trên bucket A không tải được tài nguyên từ bucket B (lỗi CORS)" → **bật CORS trên bucket B** cho phép origin của bucket A.
- CORS cấu hình ở **bucket nhận request** (cross-origin), không phải bucket gốc.
