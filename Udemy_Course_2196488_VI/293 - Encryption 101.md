# Bài 293 – Mã hóa căn bản (Encryption 101)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nếu bạn chưa quen với cách mã hóa hoạt động, đây là giải thích ở mức cao.

### 1. Mã hóa khi truyền (Encryption in flight) – TLS/SSL
- **TLS** là phiên bản mới của **SSL**.
- Dữ liệu được **mã hóa trước khi gửi** và **giải mã sau khi nhận** – cho giao tiếp client ↔ server qua mạng.
- Dùng **TLS certificate** để mã hóa; đó là thứ bạn thấy khi website hiện **HTTPS**.
- **Vì sao cần?** Dữ liệu đi qua mạng (có thể là mạng công cộng) và qua nhiều server. Không muốn bị **tấn công man-in-the-middle** – một server trung gian nhận và xem gói tin. Với HTTPS/TLS, **chỉ server đích giải mã được**.

**Ví dụ:** client muốn đăng nhập server an toàn bằng username/password, chỉ server đích được nhận. Client **tự động mã hóa TLS** → gửi qua mạng → không server trung gian nào giải mã được → chỉ server đích dùng cơ chế giải mã TLS để đọc username/password → đăng nhập an toàn.

### 2. Mã hóa phía server khi lưu trữ (Server-side encryption at rest)
- Dữ liệu được **mã hóa sau khi server nhận** để lưu an toàn, và **giải mã trước khi gửi lại** cho client.
- Lưu ở dạng mã hóa nhờ một **key** – thường là **data key**. Việc quản lý key phải diễn ra ở đâu đó, và server phải truy cập được key.

**Ví dụ S3:** gửi object qua HTTP (hoặc HTTPS cho in-flight). Dịch vụ nhận object đã giải mã → dùng **data key** để **mã hóa object khi lưu**. Khi gửi lại cho client, dùng object đã mã hóa + data key để **giải mã** → gửi object qua HTTPS. Toàn bộ mã hóa/giải mã **diễn ra ở server**.

### 3. Mã hóa phía client (Client-side encryption)
- Dữ liệu được **mã hóa và giải mã ở phía client**.
- **Server không bao giờ giải mã được** dữ liệu – vì trong trường hợp này ta **không tin server**.

**Ví dụ:** client có object và **data key ở phía client** → mã hóa → object mã hóa được gửi tới bất kỳ dịch vụ lưu trữ nào (FTP server, S3, EBS…) và lưu ở dạng mã hóa – server **không đọc được nội dung**. Khi lấy lại, nhận object mã hóa; nếu client vẫn có data key thì **giải mã** được.

---

## 2. Phân tích & tóm tắt kiến thức

### Ba cơ chế mã hóa

| Cơ chế | Mã hóa ở đâu | Chống lại | Ví dụ AWS |
|---|---|---|---|
| **In-flight (TLS/SSL)** | Khi truyền qua mạng | **Man-in-the-middle** | HTTPS, ALB/CloudFront + ACM |
| **Server-side at rest** | **Server** mã hóa khi lưu | Truy cập trái phép vào storage | **SSE-S3, SSE-KMS**, EBS/RDS encryption |
| **Client-side** | **Client** mã hóa trước khi gửi | **Không tin server / admin** | S3 client-side, DynamoDB Encryption Client, AWS Encryption SDK |

### Sơ đồ
```text
In-flight:    Client ──TLS (encrypted)──► Server
At rest:      Client ──HTTPS──► Server [encrypt với data key] ──► Storage
Client-side:  Client [encrypt với data key] ──► Storage (server không giải mã được)
```

### 💡 Mẹo thi SAA
- **"Không tin nhà cung cấp lưu trữ / admin không được đọc dữ liệu"** → **client-side encryption**.
- **"Chống nghe lén khi truyền"** → **TLS (in-flight)**.
