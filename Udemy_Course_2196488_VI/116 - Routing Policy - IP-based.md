# Bài 116 – Routing Policy: IP-based

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**IP-based Routing** rất trực quan: định tuyến dựa trên **địa chỉ IP của client**.

- Trong Route 53, định nghĩa **danh sách CIDR** – các dải IP của client – và chỉ định với CIDR nào thì traffic được gửi tới **location** nào.
- **Use cases**:
  - **Tối ưu hiệu năng** vì đã biết trước IP.
  - **Giảm chi phí mạng** vì biết IP đến từ đâu.
- Ví dụ: biết một **nhà cung cấp internet (ISP)** cụ thể dùng một dải CIDR nhất định → định tuyến họ tới endpoint cụ thể.

### Ví dụ
Định nghĩa 2 **location** với 2 CIDR block khác nhau (một bắt đầu bằng **203.x**, một bắt đầu bằng **200.x**).

Liên kết location với record `example.com`:
- **Location 1** (CIDR 1) → giá trị **1.2.3.4**.
- **Location 2** (CIDR 2) → giá trị **5.6.7.8**.
(Đây là public IP của 2 EC2.)

- **User A** có IP thuộc CIDR của location 1 → nhận phản hồi DNS trỏ tới EC2 **1.2.3.4**.
- **User B** có IP thuộc location 2 → nhận phản hồi trỏ tới EC2 **5.6.7.8**.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | IP-based Routing |
|---|---|
| Tiêu chí | **IP của client** (danh sách **CIDR**) |
| Cấu hình | CIDR collection → location → record |
| Use case | Tối ưu hiệu năng, **giảm chi phí mạng**, định tuyến user của **ISP** cụ thể |

### Mẹo thi SAA
- "Định tuyến user từ **ISP / dải IP cụ thể** tới endpoint riêng" → **IP-based routing**.
