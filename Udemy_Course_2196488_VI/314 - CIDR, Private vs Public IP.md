# Bài 314 – CIDR, IP Private và Public

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **CIDR – Classless Inter-Domain Routing** – phương pháp **cấp phát địa chỉ IP**. Ta đã gặp khi xem **security group rule**: cột Source có dạng `IP/số` – đó là lần đầu tiếp xúc với CIDR.

CIDR giúp **định nghĩa dải IP**:
- `IP/32` = **một IP duy nhất**;
- `0.0.0.0/0` = **mọi IP**;
- `192.168.0.0/26` = dải **64 IP**.

### Hai thành phần
- **Base IP**: một IP trong dải, thường là đầu dải, ví dụ `10.0.0.0`, `192.168.0.0`.
- **Subnet mask**: định nghĩa **bao nhiêu bit có thể thay đổi** trong IP. Từ `/0`, `/24` đến `/32`. Hai dạng: `/8` = `255.0.0.0`, `/16` = `255.255.0.0`… Trong AWS dùng phổ biến dạng `/`.

### Subnet mask chi tiết
- `/32` → **1 IP** (2⁰);
- `/31` → **2 IP** (`.0`, `.1`);
- `/30` → **4 IP** (`.0`–`.3`);
- `/29` → **8 IP** (`.0`–`.7`);
- `/28` → **16 IP** (`.0`–`.15`);
- … 32, 64, 128;
- `/24` → **256 IP** (2⁸, `.0`–`.255`);
- `/16` → **65.536 IP** (2¹⁶) – hai phần cuối thay đổi;
- `/0` → **mọi IP**.

**Mẹo nhớ:** IP gồm **4 octet**. `/32` – không octet nào đổi; `/24` – **octet cuối** đổi; `/16` – **2 octet cuối**; `/8` – **3 octet cuối**; `/0` – **mọi octet**.

### Bài tập
- `192.168.0.0/24` → octet cuối đổi → **256 IP** (`.0` đến `.255`).
- `192.168.0.0/16` → 2 octet cuối đổi → **65.536 IP**.
- `134.56.78.123/32` → **1 IP**.
- `0.0.0.0/0` → **toàn bộ không gian IPv4**.

Khi nghi ngờ, dùng website tính CIDR (ví dụ cidr.xyz / ipaddressguide): **CIDR → dải IP** (vd `10.0.0.0/16`, hay `/17` ≈ 32.000 IP, xem IP đầu/cuối) hoặc **dải IP → CIDR**.

### IP Private vs Public (IPv4)
**IANA** (Internet Assigned Numbers Authority) quy định một số khối IPv4 chỉ dùng cho **mạng LAN private**:
- **`10.0.0.0/8`** – dải rất lớn, dùng cho **mạng lớn**;
- **`172.16.0.0/12`** – **default VPC** của AWS nằm trong dải này;
- **`192.168.0.0/16`** – thường thấy ở **mạng gia đình** (router).

Mọi IP còn lại trên thế giới là **IP public** trên Internet.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng CIDR (học thuộc)

| CIDR | Số IP | Octet thay đổi |
|---|---|---|
| `/32` | 1 | 0 |
| `/28` | 16 | một phần octet cuối |
| `/26` | 64 | một phần octet cuối |
| `/24` | **256** | **octet cuối** |
| `/20` | 4.096 | – |
| `/16` | **65.536** | **2 octet cuối** |
| `/8` | 16.777.216 | 3 octet cuối |
| `/0` | Tất cả | Tất cả |

**Công thức:** số IP = **2^(32 − n)**.

### Dải IP private (RFC 1918)

| Dải | Ghi chú |
|---|---|
| **10.0.0.0/8** | Mạng lớn |
| **172.16.0.0/12** | **Default VPC** (`172.31.0.0/16`) |
| **192.168.0.0/16** | Mạng gia đình |

### 💡 Mẹo thi SAA
- Tính nhanh số IP: **2^(32 − mask)**.
- `0.0.0.0/0` trong SG/route = **mọi nơi / Internet**.
