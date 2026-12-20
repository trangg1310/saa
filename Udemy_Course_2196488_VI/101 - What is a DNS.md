# Bài 101 – DNS là gì?

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trước khi học Route 53, cần hiểu **DNS** là gì. Đây là bài cơ bản, nhưng giúp hiểu cách DNS hoạt động – thứ bạn dùng hằng ngày mà không biết.

**DNS (Domain Name System)** **chuyển đổi hostname thân thiện với con người thành địa chỉ IP** của server đích. Ví dụ gõ `www.google.com` → cuối cùng nhận về một IP → trình duyệt truy cập IP đó để lấy dữ liệu từ Google.

DNS là **xương sống của internet**. DNS có **cấu trúc phân cấp**: `.com` → `example.com` → `www.example.com`, `api.example.com`…

### Thuật ngữ
- **Domain Registrar**: nơi đăng ký tên miền – **Amazon Route 53**, **GoDaddy**…
- **DNS Records**: các loại bản ghi – **A, AAAA, CNAME, NS**… (học trong section).
- **Zone File**: chứa mọi DNS record – cách ánh xạ hostname sang IP/địa chỉ.
- **Name Server**: server thực sự **phân giải** truy vấn DNS (authoritative hoặc non-authoritative).
- **Top Level Domain (TLD)**: `.com`, `.us`, `.in`, `.gov`, `.org`…
- **Second Level Domain (SLD)**: `amazon.com`, `google.com` – hai từ cách nhau một dấu chấm.

**Ví dụ FQDN** `http://api.www.example.com.`:
- Dấu **`.`** cuối cùng: **Root** – gốc của mọi tên miền.
- **`.com`**: **TLD**.
- **`example.com`**: **SLD**.
- **`www.example.com`**: **Subdomain**.
- **`api.www.example.com`**: **FQDN (Fully Qualified Domain Name)**.
- **`http`**: **protocol**.
- Tất cả gộp lại: **URL**.

### DNS hoạt động thế nào
Có web server với public IP **9.10.11.12** (vd. EC2), muốn truy cập bằng `example.com`.
1. Trình duyệt muốn truy cập `example.com` → hỏi **Local DNS Server** ("bạn biết example.com không?"). Local DNS thường do **công ty** quản lý hoặc **ISP** gán động.
2. Nếu chưa từng thấy truy vấn này, Local DNS hỏi **Root DNS Server** (do **ICANN** quản lý). Root: "Chưa thấy, nhưng tôi biết `.com` – bản ghi **NS** của `.com` là **1.2.3.4**" → giúp tiến gần câu trả lời hơn.
3. Local DNS hỏi **TLD DNS Server** `.com` (do **IANA** quản lý) tại 1.2.3.4: "Biết example.com không?" → "Chưa có câu trả lời cụ thể, nhưng server của example.com ở **5.6.7.8**, hãy hỏi đó."
4. Local DNS hỏi **SLD DNS Server** (do **domain registrar** quản lý, vd. **Route 53**): "Biết example.com không?" → "Có! example.com là **bản ghi A**, giá trị **9.10.11.12**."
5. Local DNS **cache** câu trả lời (để lần sau trả lời ngay) và gửi về trình duyệt.
6. Trình duyệt dùng IP đó để truy cập web server.

Đây là cách DNS hoạt động – **hỏi đệ quy** các DNS server cho tới server cụ thể nhất. Tiếp theo sẽ học Route 53 để tự quản lý DNS.

---

## 2. Tóm tắt kiến thức

### Cấu trúc tên miền
```
http :// api . www . example . com .
 │        └── FQDN ────────────┘    └ Root
 │                    └ SLD ──┘└TLD
 protocol        Subdomain: www.example.com
```

### Luồng phân giải DNS
```
Browser → Local DNS (công ty/ISP, có cache)
           → Root DNS (ICANN)        : "hỏi .com ở 1.2.3.4"  (NS)
           → TLD DNS .com (IANA)     : "hỏi example.com ở 5.6.7.8" (NS)
           → SLD DNS (Route 53…)     : "example.com A 9.10.11.12"
         ← cache & trả về IP
```

| Thuật ngữ | Ví dụ |
|---|---|
| Registrar | Route 53, GoDaddy |
| Record | A, AAAA, CNAME, NS |
| TLD | .com, .org, .gov |
| SLD | example.com |
