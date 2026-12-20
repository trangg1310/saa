# Bài 329 – NACL & Security Group

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài dài về **Security Group** và **Network ACL (NACL)**.

Ta biết EC2 có **security group**. Nhưng còn một lớp bảo vệ ở **cấp subnet**: **NACL**.

### Request đi vào (incoming)
1. Request tới **NACL** trước khi vào subnet → **NACL inbound rules** được đánh giá; không được phép thì không vào.
2. Vào subnet, qua **SG inbound rules**; không được phép tường minh thì bị từ chối.
3. EC2 trả lời. **SG là stateful** → cái gì đã được phép vào thì **tự động được phép ra** – **SG outbound rules không được đánh giá**.
4. **NACL là stateless** → **NACL outbound rules được đánh giá**; không qua thì response không ra được.

### Request đi ra (outgoing)
EC2 gửi request ra ngoài, ví dụ tới google.com:
1. **SG outbound rules** được đánh giá.
2. **NACL outbound rules** được đánh giá.
3. Response quay về → **NACL inbound rules** được đánh giá (stateless).
4. Vào subnet → **SG inbound tự động cho phép** (stateful), **không đánh giá** SG inbound rules.

### NACL là gì
- Như **firewall** kiểm soát traffic **vào và ra subnet**.
- **Một NACL mỗi subnet**; subnet mới được gán **default NACL**.
- **Rule có số từ 1 đến 32766**; **số nhỏ hơn = ưu tiên cao hơn**.
- **Rule khớp đầu tiên quyết định**. Ví dụ: allow CIDR X với số 100, deny cùng X với số 200 → **được phép** vì 100 ưu tiên hơn.
- Rule cuối là **`*`** – **deny** mọi request nếu không có rule nào khớp.
- AWS khuyến nghị thêm rule theo **bước 100** để dễ chèn rule giữa.
- **NACL mới tạo deny mọi thứ** theo mặc định.
- Use case rất tốt: **chặn một IP cụ thể** ở cấp subnet.

### Default NACL (có thể ra đề)
**Cho phép mọi thứ inbound và outbound** với các subnet nó gắn. Hợp lý – nếu không thì người mới dùng AWS sẽ phải debug rất nhiều. Khuyến nghị: **đừng sửa default NACL**; muốn NACL tùy biến thì **tạo NACL mới**.

### Ephemeral Ports (cổng tạm)
Client kết nối server qua **port xác định** (HTTP 80, HTTPS 443, SSH 22…). Server cần **trả lời** client, nhưng client **không mở port mặc định** → khi kết nối, client **mở một port ngẫu nhiên** trên chính nó, chỉ tồn tại trong thời gian kết nối → **ephemeral port**.
- **Windows 10**: **49152 – 65535**;
- **Linux**: **32768 – 60999**.

**Ví dụ:** client `11.22.33.44` kết nối web server; mở ephemeral port **50105**. Request: destination IP + port server, payload, **source IP** và **source port 50105**. Server trả response: source IP/port của server, **destination `11.22.33.44:50105`** – dùng lại ephemeral port client đã gửi.

### Vì sao ephemeral port quan trọng với NACL
Client ở **public subnet** (Web NACL) kết nối **database** ở **private subnet** (DB NACL):
- **Web NACL**: allow **outbound TCP 3306** tới **CIDR DB subnet**.
- **DB NACL**: allow **inbound TCP 3306** từ **CIDR Web subnet**.
- Phần khó: DB trả lời về **ephemeral port** ngẫu nhiên của client →
  - **DB NACL**: allow **outbound TCP 1024–65535** tới **CIDR Web subnet**;
  - **Web NACL**: allow **inbound TCP 1024–65535** từ **CIDR DB subnet**.

Nếu có **nhiều NACL và nhiều subnet**, phải cho phép **mọi tổ hợp** trong NACL (vì dùng CIDR, mỗi subnet một CIDR). Khi **thêm subnet**, phải **cập nhật NACL rule** để các tổ hợp kết nối vẫn được phép.

### So sánh Security Group vs NACL
- **Cấp**: SG – **instance**; NACL – **subnet**.
- **Rule**: SG – **chỉ allow**; NACL – **allow và deny** (nên chặn được IP cụ thể).
- **Trạng thái**: SG – **stateful** (traffic trả về tự động được phép); NACL – **stateless** (luôn đánh giá inbound và outbound; nhớ ephemeral port).
- **Đánh giá**: SG – **mọi rule** được đánh giá; NACL – theo **thứ tự ưu tiên**, **khớp đầu tiên thắng**.
- **Áp dụng**: SG – cho EC2 **khi có người chỉ định**; NACL – cho **mọi EC2 trong subnet** gắn với nó.

---

## 2. Phân tích & tóm tắt kiến thức

### Security Group vs NACL (học thuộc)

| | **Security Group** | **NACL** |
|---|---|---|
| Cấp | **Instance (ENI)** | **Subnet** |
| Rule | **Chỉ Allow** | **Allow + Deny** |
| Trạng thái | **Stateful** | **Stateless** |
| Đánh giá | **Tất cả rule** | **Theo số thứ tự**, khớp đầu thắng |
| Áp dụng | Instance được gán SG | **Mọi instance** trong subnet |
| Mặc định (mới tạo) | Deny inbound, allow outbound | **Deny all** (default NACL: **allow all**) |
| Chặn 1 IP | ❌ | ✅ |

### Luồng đánh giá
```text
INBOUND request:   NACL in ─► SG in ─► EC2 ─► (SG out: tự động OK) ─► NACL out (phải allow!)
OUTBOUND request:  SG out ─► NACL out ─► Internet ─► NACL in (phải allow!) ─► (SG in: tự động OK)
```

### Ví dụ NACL Web ↔ DB (MySQL 3306)

| NACL | Hướng | Port | Đối tác |
|---|---|---|---|
| **Web NACL** | Outbound | **3306** | DB subnet CIDR |
| **DB NACL** | Inbound | **3306** | Web subnet CIDR |
| **DB NACL** | Outbound | **1024–65535** | Web subnet CIDR |
| **Web NACL** | Inbound | **1024–65535** | DB subnet CIDR |

### Ephemeral port

| OS | Dải |
|---|---|
| Linux | 32768 – 60999 |
| Windows 10 | 49152 – 65535 |
| Khuyến nghị cho NACL | **1024 – 65535** |

### 💡 Mẹo thi SAA
- **"Chặn một IP cụ thể"** → **NACL deny** (SG không deny được).
- **"SG cho phép nhưng vẫn không kết nối được"** → kiểm tra **NACL** (stateless, **ephemeral port outbound/inbound**).
- **Default NACL allow all**; **custom NACL mới deny all**.
- NACL: **số nhỏ thắng**, khớp đầu tiên dừng.
