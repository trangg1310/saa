# Bài 118 – Domain bên thứ ba & Route 53

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cần phân biệt **Domain Registrar** và **DNS Service**.

- Có thể mua domain ở **bất kỳ domain registrar** nào, trả phí hằng năm. Trong khóa học ta dùng **Amazon Registrar** qua console Route 53, nhưng có thể dùng **GoDaddy**, **Google Domains**…
- Thường khi đăng ký domain, registrar **cũng cung cấp dịch vụ DNS** để quản lý record. Khi đăng ký với Amazon, ta có **hosted zone Route 53** để quản lý DNS record.
- Nhưng có thể:
  - Đăng ký domain ở Amazon Registrar mà **không dùng Route 53** làm DNS, hoặc
  - Ngược lại: **mua domain ở GoDaddy** (vd. `example.com`) nhưng **dùng Route 53 quản lý DNS record** – hoàn toàn hợp lệ.

### Cách dùng domain GoDaddy với Route 53
1. Trên **Route 53**: tạo **public hosted zone** cho domain.
2. Trong chi tiết hosted zone, bên phải có **4 Name Servers**.
3. Trên **GoDaddy**: mục **Name servers** → chọn **custom name servers** → nhập **4 name server của Route 53**.
4. Khi GoDaddy được hỏi "dùng name server nào?", câu trả lời trỏ tới **name server của Route 53** → mọi DNS record được quản lý từ console Route 53.

### Tóm lại
- Mua domain ở **registrar bên thứ ba** vẫn có thể dùng **Route 53 làm DNS service provider**:
  1. Tạo **public hosted zone** trong Route 53.
  2. Cập nhật **NS records** trên website bên thứ ba để trỏ tới **name servers của Route 53**.
- **Domain registrar ≠ DNS service**, dù hầu hết registrar đều kèm tính năng DNS.

---

## 2. Tóm tắt kiến thức

```
GoDaddy (Registrar) ── NS records ──> Route 53 Name Servers (DNS service)
                                       └─ Public Hosted Zone: A, CNAME, Alias…
```

| Khái niệm | Vai trò |
|---|---|
| **Domain Registrar** | Nơi **mua/đăng ký** domain (Route 53, GoDaddy…) |
| **DNS Service** | Nơi **quản lý record** (Route 53 hosted zone…) |

### Mẹo thi SAA
- "Domain mua ở nhà cung cấp khác, muốn dùng Route 53" → tạo **public hosted zone** + đổi **NS records** tại registrar sang **name servers của Route 53**.
