# Bài 054 – EC2 Hibernate

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về một tính năng ít được biết: **EC2 Hibernate** (ngủ đông).

### Nhắc lại Stop / Terminate / Start
- **Stop**: dữ liệu trên đĩa **EBS được giữ nguyên** cho tới lần start tiếp theo.
- **Terminate**: root volume (nếu cấu hình xóa cùng instance) sẽ **bị xóa**; volume nào không đặt xóa khi terminate thì **được giữ**.
- **Start**: **hệ điều hành boot**, chạy **EC2 User Data** (nếu là lần đầu), rồi **ứng dụng khởi động**, **cache được làm nóng (warm up)** → **có thể mất thời gian**.

### Hibernate là gì
Với Hibernate, ta đạt một trạng thái mới: **nội dung trong RAM (trạng thái in-memory) được bảo toàn**.
- Instance **khởi động nhanh hơn nhiều** vì **hệ điều hành không bị dừng hay khởi động lại** – nó chỉ **đóng băng (ngủ đông)**.
- Phía sau: **trạng thái RAM được ghi vào một file trên root EBS volume**.
- → **Root EBS volume phải được mã hóa** và **phải đủ dung lượng để chứa RAM**.

### Quy trình
1. Instance đang chạy, có dữ liệu trong RAM → bắt đầu hibernate.
2. Instance vào trạng thái **stopping**, **RAM được dump vào EBS volume**.
3. Instance **shut down**, RAM biến mất (khi stop, RAM luôn mất), nhưng **EBS vẫn chứa bản dump RAM**.
4. Khi **start** lại, **RAM được nạp từ đĩa** vào bộ nhớ EC2 → như thể instance **chưa từng bị dừng**.

### Use cases
- **Tiến trình chạy dài (long-running)** không muốn bị dừng.
- **Lưu trạng thái RAM**.
- **Khởi động nhanh** khi có dịch vụ **mất nhiều thời gian khởi tạo** – không muốn khởi tạo lại, muốn chúng vẫn "đang chạy" kể cả khi hibernate.

### Những điều cần biết
- Hỗ trợ nhiều **instance family** (C, M, R, T…).
- **RAM của instance phải < 150 GB** (có thể thay đổi; đề thi không hỏi giới hạn).
- **Không hỗ trợ bare metal**.
- Hỗ trợ nhiều OS: **Linux, Windows**…
- Root volume: phải là **EBS**, **được mã hóa**, và **đủ lớn** để chứa RAM.
- Dùng được cho **On-Demand, Reserved và Spot**.
- Một instance **không được hibernate quá 60 ngày** (giới hạn hiện tại).

---

## 2. Phân tích & tóm tắt kiến thức

| | Stop | **Hibernate** | Terminate |
|---|---|---|---|
| RAM | Mất | **Ghi xuống root EBS, nạp lại khi start** | Mất |
| OS | Boot lại từ đầu | **Tiếp tục như cũ** | — |
| Tốc độ khởi động | Chậm (boot + init app + warm cache) | **Nhanh** | — |
| Dữ liệu EBS | Giữ | Giữ | Root bị xóa (mặc định) |

### Điều kiện bắt buộc
✅ Root volume là **EBS** · ✅ **Encrypted** · ✅ Dung lượng **≥ RAM** · ✅ RAM < 150 GB · ❌ Bare metal · ⏱ ≤ 60 ngày

### Mẹo thi SAA
- "Cần **giữ trạng thái in-memory** / **khởi động nhanh** cho ứng dụng init lâu" → **EC2 Hibernate**.
- Câu hỏi về điều kiện → nhớ **root EBS phải mã hóa và đủ chỗ chứa RAM**.
