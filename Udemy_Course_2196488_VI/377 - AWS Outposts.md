# Bài 377 – AWS Outposts

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Hybrid cloud
Doanh nghiệp giữ **hạ tầng on-prem** song song với **hạ tầng cloud** gọi là **hybrid cloud**. Khi đó có **hai cách** xử lý hệ thống IT:
- Một cho **cloud AWS**: console, CLI, API của AWS;
- Một dành cho **hạ tầng on-prem**.

→ **Hai bộ kỹ năng**, **hai loại API** khác nhau – có thể phức tạp.

### AWS Outposts
AWS nhận ra nhiều công ty sẽ chạy hybrid cloud → tạo **Outposts**: **rack server** cung cấp **cùng hạ tầng, dịch vụ, API và công cụ AWS** để xây ứng dụng **on-prem giống hệt trên cloud**.
- AWS tới **lắp đặt và quản lý** các **Outposts rack** – server nằm **trong hạ tầng on-prem** của bạn.
- Server **cài sẵn dịch vụ AWS**, dùng được ngay tại on-prem.
- Data center công ty có Outposts rack do AWS dựng → **mở rộng dịch vụ AWS vào data center** – mang tính cách mạng.

**Khác biệt:** EC2 chạy trên Outposts nằm trong data center của bạn → **bạn chịu trách nhiệm bảo mật vật lý** của rack.

### Lợi ích
- **Truy cập latency thấp** tới hệ thống on-prem;
- **Xử lý dữ liệu cục bộ** – dữ liệu có thể **không bao giờ rời on-prem** lên cloud;
- **Data residency** – dữ liệu nằm trong data center của bạn;
- **Migration dễ hơn**: từ on-prem sang Outposts, rồi khi sẵn sàng thì từ Outposts lên cloud;
- **Dịch vụ fully managed** – AWS quản lý.

### Dịch vụ chạy trên Outposts
**EC2, EBS, S3, EKS, ECS, RDS, EMR**…

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Corporate DC
 └─ Outposts rack (AWS lắp đặt, quản lý)
      EC2 / EBS / S3 on Outposts / ECS / EKS / RDS / EMR
      │  dùng cùng Console, CLI, API, công cụ AWS
      └─ Service link ═══► AWS Region (control plane)
```

### Shared responsibility trên Outposts

| AWS | Khách hàng |
|---|---|
| Phần cứng, phần mềm dịch vụ, bảo trì, thay thế | **Bảo mật vật lý**, điện, mạng, môi trường của data center |

### So sánh lựa chọn "gần người dùng / on-prem"

| Dịch vụ | Đặt ở đâu | Dùng khi |
|---|---|---|
| **Outposts** | **Data center của bạn** | Latency thấp tới hệ thống on-prem, **data residency**, xử lý cục bộ |
| **Local Zones** | Thành phố gần người dùng (AWS vận hành) | Latency 1 chữ số ms tới end-user |
| **Wavelength** | Mạng 5G của nhà mạng | Ứng dụng 5G edge |
| **Snowball Edge** | Thiết bị di động | Edge computing ngắt kết nối, chuyển dữ liệu |

### 💡 Mẹo thi SAA
- **"Chạy dịch vụ AWS on-prem với cùng API, dữ liệu phải ở lại data center"** → **AWS Outposts**.
- Trên Outposts, **bảo mật vật lý** là trách nhiệm **khách hàng**.

> 📝 Ghi chú: Outposts có dạng **rack** (42U) và **server** (1U/2U); danh sách dịch vụ hỗ trợ khác nhau giữa hai dạng.
