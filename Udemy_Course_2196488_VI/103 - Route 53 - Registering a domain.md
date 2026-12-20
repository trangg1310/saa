# Bài 103 – Route 53: Đăng ký tên miền

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trong Route 53, giảng viên đã có sẵn 1 hosted zone và 1 domain (vì dùng từ trước); bạn sẽ chưa có gì.

⚠️ Đăng ký domain **tốn tiền** (khoảng **$12–13/năm**). Nếu không muốn trả, **chỉ xem** cả section.

### Các bước
1. Menu trái → **Registered domains → Register domains** (dùng giao diện console mới).
2. Nhập tên miền **chưa ai đăng ký** → nếu khả dụng, ví dụ giá **US$13/năm** → **Select** → vào giỏ → **Proceed to checkout**.
3. **Duration**: vd. **1 năm**; **Auto-renew**:
   - Muốn giữ domain lâu → **để bật** (nếu không, người khác có thể mua khi bạn mất domain).
   - Chỉ dùng cho khóa học → **tắt**.
4. **Contact information**: thông tin tài khoản điền sẵn; admin contact và tech contact có thể giống registrant contact.
5. Bật **Privacy protection** – để không bị spam và **ẩn thông tin cá nhân** (địa chỉ, số điện thoại…) khỏi internet.
6. **Review** → tick điều khoản → **Submit** (sẽ bị tính tiền).

Domain được đăng ký sau vài phút đến vài giờ.

### Kiểm tra
Menu trái → **Hosted zones** → chọn domain vừa đăng ký. Nên có **2 record**:
- **NS** – chỉ ra rằng phải dùng **DNS của AWS (Route 53)** để trả lời truy vấn DNS.
- **SOA** (Start of Authority).

→ Từ giờ, mọi DNS record ta thêm vào hosted zone thì **Route 53 là nguồn chuẩn (source of truth)**.

---

## 2. Tóm tắt

| Bước | Lưu ý |
|---|---|
| Register domains | Chọn tên chưa ai dùng, ~$12–13/năm |
| Auto-renew | Bật nếu giữ lâu, tắt nếu chỉ học |
| Privacy protection | **Bật** – ẩn thông tin cá nhân |
| Kết quả | Tự tạo **public hosted zone** với **NS** + **SOA** |

💡 Hosted zone tự tạo tốn **$0.50/tháng**. Nếu dùng domain từ nhà cung cấp khác (GoDaddy…), xem bài 118.
