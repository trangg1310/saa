# Bài 340 – Direct Connect + Site-to-Site VPN (dự phòng)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài rất ngắn về một kiến trúc có thể ra đề.

Data center công ty kết nối VPC bằng **Direct Connect** – đó là **kết nối chính (primary)**, và **đắt**. Đôi khi Direct Connect gặp sự cố, và tất nhiên bạn không muốn **mất kết nối** tới VPC.

- Có thể dùng **Direct Connect thứ hai** làm kết nối phụ, nhưng **khá đắt**.
- Hoặc thiết lập **Site-to-Site VPN** làm **kết nối dự phòng (backup)**: nếu kết nối chính hỏng, VPN **tự kích hoạt** → kết nối qua **Internet công cộng** bằng Site-to-Site VPN – có thể đáng tin cậy hơn vì Internet công cộng gần như luôn truy cập được.

Kiến trúc này có thể ra đề – tôi chỉ muốn cho bạn thấy một lần để biết mà chờ đợi.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Corporate DC ══ Direct Connect (PRIMARY, private, băng thông cao) ══► VPC
            └── Site-to-Site VPN (BACKUP, qua Internet, mã hóa) ──► VPC
            (BGP ưu tiên DX; khi DX lỗi tự chuyển sang VPN)
```

### So sánh phương án dự phòng

| Phương án | Chi phí | Ghi chú |
|---|---|---|
| **DX thứ hai** | Cao | Hiệu năng ngang DX chính |
| **Site-to-Site VPN backup** | **Thấp** | Băng thông thấp hơn, qua Internet |

### 💡 Mẹo thi SAA
- **"DX là kết nối chính, cần dự phòng tiết kiệm chi phí"** → **Site-to-Site VPN làm backup**.
