# Bài 215 – Lambda SnapStart

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Lambda SnapStart** – tính năng **cải thiện hiệu năng Lambda tới 10 lần**, **không tốn thêm chi phí**, cho **Java, Python và .NET**. Ý tưởng là ta muốn Lambda chạy thật nhanh.

**Khi SnapStart tắt:** Lambda được gọi và đi qua **ba giai đoạn vòng đời**:
1. **Initialize** – function được khởi tạo;
2. **Invoke** – được gọi;
3. **Shutdown** – tắt.

Giai đoạn **initialize có thể mất nhiều thời gian**, ví dụ một function **Java** khởi tạo toàn bộ môi trường của nó.

**Khi dùng SnapStart:** có một tối ưu là function được **khởi tạo trước (pre-initialized)**. Khi đã khởi tạo trước, nó có thể **đi thẳng vào giai đoạn invoke** rồi tới shutdown.

Điều kỳ diệu: khi bạn **publish một version mới** của Lambda, Lambda **tự động khởi tạo** function, rồi **chụp snapshot trạng thái bộ nhớ và đĩa**. Snapshot đó được dùng để truy cập độ trễ thấp, đi thẳng vào giai đoạn invoke.

---

## 2. Phân tích & tóm tắt kiến thức

### So sánh vòng đời
```text
SnapStart TẮT:   Invoke → [Initialize (chậm)] → Invoke → Shutdown
SnapStart BẬT:   Publish version → Initialize 1 lần → Snapshot (memory + disk)
                 Invoke → [Restore từ snapshot (nhanh)] → Invoke → Shutdown
```

### Đặc điểm

| Thuộc tính | Giá trị |
|---|---|
| Hiệu năng | Khởi động nhanh hơn tới **10×** |
| Runtime | **Java**, **Python**, **.NET** |
| Kích hoạt | Khi **publish version** |
| Chi phí | Java: **không thêm phí**; 📝 Python/.NET: có phí cache & restore snapshot |

### SnapStart vs Provisioned Concurrency

| | **SnapStart** | **Provisioned Concurrency** |
|---|---|---|
| Cách làm | Restore từ **snapshot** đã khởi tạo | Giữ instance **luôn ấm** |
| Chi phí | Thấp / miễn phí (Java) | **Trả phí theo giờ** |
| Runtime | Java, Python, .NET | Mọi runtime |

### 💡 Mẹo thi SAA
- **"Cold start của Lambda Java chậm, muốn giảm mà không tốn thêm"** → **SnapStart**.
- Muốn độ trễ thấp nhất bất kể runtime và chấp nhận trả phí → **Provisioned Concurrency**.
