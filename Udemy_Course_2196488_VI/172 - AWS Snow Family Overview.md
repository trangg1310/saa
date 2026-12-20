# Bài 172 – Tổng quan AWS Snow Family

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Snowball** là **thiết bị di động, bảo mật cao**, cho phép **thu thập và xử lý dữ liệu tại edge** và **di chuyển dữ liệu vào/ra AWS**. Di chuyển **hàng petabyte** dữ liệu → Snowball là use case tốt.

### Hai loại Snowball Edge
- **Snowball Edge Storage Optimized**: **210 TB** – cho **lưu trữ**.
- **Snowball Edge Compute Optimized**: **28 TB** – cho **tính toán**.

### Use case 1 – Data Migration
Truyền dữ liệu qua mạng **tốn nhiều thời gian**: vd. **100 TB** qua đường **1 Gbps** mất **~12 ngày**.

Thách thức khi truyền qua mạng:
- **Kết nối hạn chế**, **băng thông hạn chế**,
- **Chi phí mạng cao**,
- **Băng thông dùng chung** với ứng dụng khác,
- **Kết nối không ổn định**.

→ Gặp các thách thức này, hoặc **truyền qua mạng mất hơn một tuần** → **khuyến nghị dùng Snowball**.

So sánh:
- **Upload trực tiếp lên S3**: đơn giản nhưng có thể **chiếm hết băng thông**.
- **Snowball**: AWS **gửi thiết bị vật lý** tới hạ tầng của bạn → bạn **nạp dữ liệu** → **gửi trả** AWS → AWS **import** dữ liệu từ Snowball vào **S3 bucket**.

### Use case 2 – Edge Computing
- **Xử lý dữ liệu ngay khi được tạo ra** tại **edge location**: **xe tải trên đường**, **tàu trên biển**, **trạm khai thác mỏ**…
- Những nơi này có thể **không có hoặc hạn chế internet** hoặc năng lực tính toán.
- Đặt mua thiết bị **Snowball Edge** để **edge computing** – **Compute Optimized** dành cho use case này (Storage Optimized cũng có compute).
- Chạy được **EC2 instances** hoặc **Lambda functions** **trực tiếp trên thiết bị**.
- Ví dụ: **tiền xử lý dữ liệu**, **machine learning tại edge**, **transcode media tại edge** → sau đó gửi dữ liệu về AWS.

---

## 2. Tóm tắt kiến thức

| Thiết bị | Dung lượng | Mục đích |
|---|---|---|
| **Snowball Edge Storage Optimized** | **210 TB** | Data migration (lưu trữ lớn) |
| **Snowball Edge Compute Optimized** | **28 TB** | **Edge computing** (EC2, Lambda) |

| Use case | Khi nào |
|---|---|
| **Data migration** | Dữ liệu **TB–PB**, mạng chậm/đắt/không ổn định, truyền mạng **> 1 tuần** |
| **Edge computing** | Không/ít internet: tàu, xe tải, mỏ – tiền xử lý, ML, transcoding |

### Mẹo thi SAA
- "Chuyển **hàng trăm TB/PB** lên AWS, mạng hạn chế" → **Snowball**.
- "Xử lý dữ liệu tại nơi **không có internet**" → **Snowball Edge (Compute Optimized)**.
- Quy tắc nhanh: truyền qua mạng **> 1 tuần** → dùng Snowball.
