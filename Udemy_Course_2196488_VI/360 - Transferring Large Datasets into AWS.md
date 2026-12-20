# Bài 360 – Chuyển dataset lớn vào AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài tóm tắt nhanh các cách chuyển **lượng dữ liệu lớn** vào AWS và cách nào phù hợp theo ràng buộc.

**Ví dụ:** chuyển **200 TB** dữ liệu lên cloud, hiện có đường Internet **100 Mbps**.

### Cách 1: Internet công cộng / Site-to-Site VPN
- Ưu điểm: **thiết lập ngay lập tức**, dùng kết nối hiện có.
- Tính nhanh: 200 TB → GB → MB → **×8** ra megabit → chia cho **100 Mbps** → khoảng **16 triệu giây ≈ 185 ngày** – gần **nửa năm**.
- Tùy kích thước dữ liệu mà có phù hợp hay không; trường hợp này có lẽ tôi sẽ không bao giờ chuyển 200 TB qua đường này.

### Cách 2: Direct Connect 1 Gbps
- **Thiết lập lâu, một lần**: chưa có Direct Connect thì mất **khoảng một tháng**.
- Có kết nối rồi thì **nhanh gấp 10** → **≈ 18,5 ngày**. Nhanh hơn nhiều nhưng vẫn khá lâu.

### Cách 3: Snowball
- Đặt Snowball → giao tới → nạp dữ liệu → gửi lại AWS → chuyển dữ liệu: **khoảng 1 tuần** end-to-end.
- Nếu có database, có thể **kết hợp với DMS** để chuyển phần dữ liệu còn lại sau đó.

### Replication liên tục
Trên đây là chuyển **một lần**. Với **replication liên tục** (lượng dữ liệu nhỏ hơn mỗi lần): **Site-to-Site VPN**, **Direct Connect**, **DMS**, hoặc **DataSync**.

**Snowball** dùng cho **chuyển một lần lượng lớn**, rất hữu ích để tăng tốc **lần chuyển đầu tiên** vào AWS.

Trong đề sẽ hỏi cách **dễ nhất, nhanh nhất, hoặc tin cậy nhất** để gửi dữ liệu vào AWS, với dataset nhỏ hay lớn.

---

## 2. Phân tích & tóm tắt kiến thức

### Phép tính
```text
200 TB = 200 × 1000 × 1000 MB = 2×10^8 MB = 1,6×10^9 Mb
1,6×10^9 Mb ÷ 100 Mbps = 1,6×10^7 s ≈ 185 ngày
1,6×10^9 Mb ÷ 1000 Mbps = 1,6×10^6 s ≈ 18,5 ngày
```

### So sánh (200 TB)

| Phương án | Thời gian setup | Thời gian chuyển | Phù hợp |
|---|---|---|---|
| **Internet / VPN 100 Mbps** | **Ngay** | **~185 ngày** | Dữ liệu nhỏ, liên tục |
| **Direct Connect 1 Gbps** | **~1 tháng** | **~18,5 ngày** | Đã có DX, liên tục |
| **Snowball** | Vài ngày | **~1 tuần** end-to-end | **Một lần, lượng lớn** |

### Một lần vs liên tục

| Nhu cầu | Dịch vụ |
|---|---|
| Một lần, TB–PB | **Snowball Edge** (+ DMS cho phần delta) |
| Liên tục, file | **DataSync** (qua VPN/DX) |
| Liên tục, database | **DMS** (CDC) |
| Liên tục, hybrid storage | **Storage Gateway** |

### 💡 Mẹo thi SAA
- **"Hàng chục/trăm TB, băng thông hạn chế, cần trong vài tuần"** → **Snowball**.
- **"Cần trong 1 tuần, chưa có DX"** → **không chọn Direct Connect** (setup ~1 tháng).

> 📝 Ghi chú: **AWS Snowmobile** đã ngừng; dòng Snow hiện chỉ còn các thiết bị **Snowball Edge**, và AWS đã ngừng nhận khách hàng mới cho một số dòng Snow – với dữ liệu rất lớn, cũng cân nhắc **DataSync qua Direct Connect**.
