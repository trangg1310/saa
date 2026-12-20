# Bài 104 – Route 53: Tạo record đầu tiên

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào **hosted zone** → **Create record**:
- **Record name**: `test.stephanetheteacher.com` (nhập gì tùy bạn – đây là cách tạo tên miền).
- **Record type**: có nhiều loại; chọn **A** – định tuyến domain tới **IPv4**.
- **Value**: `11.22.33.44` – một giá trị ngẫu nhiên, không phải IP ta sở hữu (sau này sẽ trỏ tới EC2 thật).
- **TTL**: **300 giây** (giữ nguyên).
- **Routing policy**: **Simple routing** (xem sau).
→ **Create records**.

Khi truy cập `test.stephanetheteacher.com`, hosted zone trả lời giá trị **11.22.33.44**. Mở trình duyệt thì **không hiện gì** vì không có server nào ở IP đó.

### Kiểm tra bằng dòng lệnh
Dùng terminal trên máy (Windows: `nslookup`; Mac: `dig`) hoặc **CloudShell** cho thống nhất. Trên CloudShell chưa có các lệnh này → cài:
```bash
sudo yum install -y bind-utils
```
(cài cả `nslookup` và `dig`)

```bash
nslookup test.stephanetheteacher.com
# → 11.22.33.44

dig test.stephanetheteacher.com
# ANSWER SECTION:
# test.stephanetheteacher.com. 300 IN A 11.22.33.44
```
Giảng viên thích `dig` hơn vì hiển thị **TTL** và **loại record (A)**.

Vậy là đã tạo record Route 53 đầu tiên và truy vấn được bằng terminal. Truy cập bằng web chưa được, sẽ làm với server thật ở bài sau.

---

## 2. Tóm tắt

| Trường | Giá trị |
|---|---|
| Record name | `test.<domain>` |
| Type | **A** (IPv4) |
| Value | 11.22.33.44 |
| TTL | 300 giây |
| Routing | Simple |

### Lệnh hữu ích
| Lệnh | Mục đích |
|---|---|
| `sudo yum install -y bind-utils` | Cài `dig`, `nslookup` |
| `nslookup <host>` | Tra IP |
| `dig <host>` | Xem chi tiết: **TTL, type, value** |
