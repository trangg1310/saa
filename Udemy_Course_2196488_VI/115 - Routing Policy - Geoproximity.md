# Bài 115 – Routing Policy: Geoproximity

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Geoproximity Routing** có thể hơi khó hiểu, nên sẽ giải thích bằng sơ đồ.

- Định tuyến traffic dựa trên **vị trí địa lý của user VÀ của tài nguyên**.
- Dùng một con số gọi là **bias** để **dịch chuyển thêm traffic** tới tài nguyên tại vị trí cụ thể.
- Để thay đổi "kích thước" vùng địa lý, chỉ định **bias**:
  - Muốn **nhiều traffic hơn** tới tài nguyên → **tăng bias** (giá trị dương: 1 → 99).
  - Muốn **ít traffic hơn** → **giảm bias** xuống **giá trị âm** (−1 → −99).
- Tài nguyên có thể là:
  - **Tài nguyên AWS** → chỉ định **AWS Region**, Route 53 tự tính định tuyến.
  - **Tài nguyên không phải AWS** (vd. data center on-premises) → chỉ định **vĩ độ (latitude)** và **kinh độ (longitude)**.
- (Trước đây) phải dùng **Route 53 Traffic Flow** (nâng cao) để dùng được bias.

### Sơ đồ (cần nhớ)
**Không có bias:** tài nguyên ở **us-west-1** và **us-east-1**, **bias = 0** cả hai. User khắp nước Mỹ → có một **đường chia đôi** nước Mỹ: user **bên trái** đường → us-west-1; **bên phải** → us-east-1. Giống như đi tới Region gần nhất theo vị trí user.

**Có bias:** us-west-1 **bias = 0**, us-east-1 **bias = +50**. Bias làm **nhiều user/traffic hơn** đổ về tài nguyên đó: **đường chia dịch sang trái** → vùng của us-east-1 lớn hơn → nhiều user hơn được chuyển tới us-east-1.

**Vì sao dùng?** Tài nguyên khắp thế giới, cần **dịch thêm traffic sang một Region** cụ thể → **tăng bias** của Region đó → kéo thêm user/traffic về đó.

→ Nhớ khi đi thi: **Geoproximity hữu ích khi cần dịch chuyển traffic từ Region này sang Region khác bằng cách tăng bias**.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Geoproximity |
|---|---|
| Tiêu chí | Vị trí **user + tài nguyên** |
| Điều chỉnh | **Bias**: dương (1..99) mở rộng vùng; âm (−1..−99) thu hẹp |
| Tài nguyên AWS | Chỉ định **Region** |
| Ngoài AWS | Chỉ định **latitude/longitude** |
| Công cụ | (Route 53 Traffic Flow) – nay cấu hình trực tiếp được |

### So sánh 3 policy "địa lý"
| Policy | Quyết định dựa trên |
|---|---|
| **Latency** | Độ trễ mạng thấp nhất |
| **Geolocation** | Châu lục/quốc gia/bang của user (chính xác, rời rạc) |
| **Geoproximity** | Khoảng cách địa lý + **bias** để dịch chuyển vùng |

### Mẹo thi SAA
- "**Dịch chuyển thêm traffic** sang Region X dựa trên địa lý" → **Geoproximity + tăng bias**.
