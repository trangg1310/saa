# Bài 296 – KMS Multi-Region Keys

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **KMS Multi-Region keys**.

### Khái niệm
- Có **primary key** ở một region (ví dụ **us-east-1**), được **nhân bản** sang region khác (**us-west-2, eu-west-1, ap-southeast-2**).
- **Key material được nhân bản** – cùng một key ở các region – và **key ID giống hệt nhau**: dạng **`mrk-...`** giống nhau ở mọi region.

### Dùng để làm gì
- Bộ KMS key dùng ở **nhiều region**, **dùng thay thế cho nhau**: **mã hóa ở region này, giải mã ở region khác**.
- Nhờ cùng key ID và key material. Nếu bật **auto rotation** cho primary key, rotation cũng **được nhân bản** sang region khác.
- → **Không cần mã hóa lại** dữ liệu khi chuyển region, hoặc **gọi API cross-region**.

**Lưu ý:** Multi-Region keys **không phải global**: có **Primary** và **Replicas**, mỗi key **quản lý độc lập** với **key policy riêng**… **Không khuyến khích** dùng trừ use case rất cụ thể, vì KMS thích key gắn với một region.

**Use case:**
- **Mã hóa client-side toàn cầu**: mã hóa client-side ở region này, giải mã ở region khác;
- Mã hóa trên **DynamoDB Global Tables** hoặc **Aurora Global Database**.

### DynamoDB Global Tables + Multi-Region key + client-side encryption
Muốn mã hóa không chỉ cả bảng (đó là at-rest), mà mã hóa **thuộc tính cụ thể** để chỉ **client nhất định** đọc được – **kể cả admin database cũng không**. Dùng **Amazon DynamoDB Encryption Client**.
- us-east-1 và ap-southeast-2; KMS có multi-region key nhân bản sang ap-southeast-2.
- Client mã hóa thuộc tính cần bảo vệ bằng **primary multi-region key** trước khi insert. Phần lớn field **không** mã hóa client-side, nhưng ví dụ **Social Security Number (SSN)** được mã hóa.
- Admin database có quyền vào bảng DynamoDB nhưng **không có quyền KMS key** → **không đọc được SSN** → bảo vệ cả trước admin.
- Bảng là **Global Table** → dữ liệu nhân bản sang ap-southeast-2. Client ở ap-southeast-2 lấy hàng, thấy thuộc tính mã hóa, gọi API **giải mã bằng replica multi-region key** – **gọi KMS cục bộ**, độ trễ thấp.
→ Bảo vệ field/thuộc tính cụ thể, chỉ giải mã khi client có quyền dùng key; nhờ Global Tables, dữ liệu và key đều được nhân bản cùng nhau.

### Aurora Global Database
Tương tự, dùng **AWS Encryption SDK**: client mã hóa cột **SSN** bằng multi-region key, insert vào bảng Aurora (các cột khác không mã hóa). Global Database nhân bản bảng sang ap-southeast-2; client ở đó **gọi KMS cục bộ** giải mã → **độ trễ thấp hơn**. Admin database không có quyền KMS key thì **không đọc được** cột SSN.

---

## 2. Phân tích & tóm tắt kiến thức

### Multi-Region key trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Cấu trúc | **Primary** + **Replicas** (không phải global) |
| Key ID | **Giống nhau** (`mrk-...`) |
| Key material | **Giống nhau**, rotation được nhân bản |
| Quản lý | **Độc lập** từng region (key policy riêng) |
| Lợi ích | Encrypt region A, decrypt region B **không re-encrypt**, không cross-region call |
| Khuyến nghị | Chỉ dùng cho use case cụ thể |

### Use case
```text
us-east-1                                  ap-southeast-2
Client ─encrypt SSN (mrk primary)─►         DynamoDB Global Table / Aurora Global DB
DynamoDB / Aurora ═══ replication ═══►      Client ─decrypt SSN (mrk replica, local call)
```

| Use case | Công cụ |
|---|---|
| Client-side encryption toàn cầu | AWS Encryption SDK |
| **DynamoDB Global Tables** (mã hóa thuộc tính) | **DynamoDB Encryption Client** |
| **Aurora Global Database** (mã hóa cột) | **AWS Encryption SDK** |

### 💡 Mẹo thi SAA
- **"Mã hóa một field (SSN) để cả DBA không đọc được, dữ liệu nhân bản đa region, giải mã cục bộ"** → **client-side encryption + KMS Multi-Region keys**.
