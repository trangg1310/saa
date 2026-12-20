# Bài 328 – Regional NAT Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói nhanh về **Regional NAT Gateway** (RNAT) – **loại NAT Gateway mới**, **high availability** và **gắn trực tiếp với VPC**.

- **Trước đây**: NAT Gateway phải tạo **trong từng public subnet**.
- **Giờ**: chỉ cần tạo **ở cấp VPC**, rồi **nối với Internet Gateway** bằng **route table** – tạo NAT Gateway trong VPC và bảo nó rằng mọi thứ ra Internet thì đi qua IGW.

### Lợi ích
- **Không cần triển khai NAT Gateway mỗi AZ** – **tự động dùng chung cho mọi AZ**.
- **Không cần duy trì public subnet** trong VPC để chứa NAT Gateway → **không có rủi ro** ai đó tạo tài nguyên trong public subnet mà bạn vốn không muốn dùng.
- Nối **private subnet trực tiếp** tới NAT Gateway bằng route table là xong – instance trong private subnet có Internet qua NAT Gateway.
- Tự động: nếu thêm **AZ khác**, **private subnet khác** ở AZ khác, nó được **phát hiện** và NAT Gateway **tự scale**.

→ **Đơn giản hóa kiến trúc**: **một NAT Gateway trung tâm mỗi VPC** thay vì một NAT Gateway mỗi AZ.

---

## 2. Phân tích & tóm tắt kiến thức

### Zonal NAT Gateway vs Regional NAT Gateway

| | **NAT Gateway (zonal, cổ điển)** | **Regional NAT Gateway** |
|---|---|---|
| Phạm vi | **Một AZ** | **Cả VPC (mọi AZ)** |
| HA đa AZ | Phải tạo **mỗi AZ một cái** | **Có sẵn** |
| Public subnet | **Cần** | **Không cần** |
| Mở rộng AZ mới | Tạo thêm NAT GW + route table | **Tự phát hiện & scale** |
| Route | Private RT mỗi AZ → NAT GW cùng AZ | Private RT → **NAT GW chung** |

### Sơ đồ
```text
VPC
 ├─ Regional NAT Gateway (cấp VPC) ──► Internet Gateway ──► Internet
 ├─ Private subnet AZ-a ─┐
 ├─ Private subnet AZ-b ─┼─ route 0.0.0.0/0 → Regional NAT GW
 └─ Private subnet AZ-c ─┘
 (không cần public subnet)
```

### 💡 Mẹo thi SAA
- Đây là tính năng **mới**; các câu hỏi cũ vẫn có đáp án "**NAT Gateway ở mỗi AZ**" cho HA. Nếu đáp án có **Regional NAT Gateway** và đề nhấn mạnh **đơn giản hóa / không cần public subnet** → chọn Regional NAT Gateway.
