# Bài 376 – AWS Cost Anomaly Detection

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài ngắn về **AWS Cost Anomaly Detection** – cái tên nói lên tất cả.

- **Giám sát liên tục** dữ liệu chi phí và sử dụng, dùng **machine learning** để **phát hiện chi tiêu bất thường**.
- **Học từ bạn**: học **mô hình lịch sử riêng** của bạn, rồi phát hiện **đột biến chi phí một lần** và/hoặc **chi phí tăng liên tục**.
- **Không cần định nghĩa gì**, **không cần đặt ngưỡng** – tự biết cái gì trông bất thường.
- Giám sát theo: **dịch vụ AWS**, **member account**, **cost allocation tag**, **cost category**.
- Gửi **báo cáo phát hiện bất thường** kèm **phân tích nguyên nhân gốc (root cause analysis)**.
- Nhận thông báo bằng **cảnh báo riêng lẻ** hoặc **tóm tắt hàng ngày/hàng tuần**, dùng **SNS**.

Tóm lại: dùng ML theo dõi chi phí, được cảnh báo và nhanh chóng phân tích nguyên nhân gốc.

---

## 2. Phân tích & tóm tắt kiến thức

### Cost Anomaly Detection trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Cơ chế | **Machine learning**, học lịch sử chi tiêu |
| Ngưỡng | **Không cần** đặt (có thể lọc theo mức tác động) |
| Phát hiện | Spike một lần, tăng liên tục |
| Monitor theo | Service, member account, cost allocation tag, cost category |
| Kết quả | **Root cause analysis** |
| Thông báo | Alert riêng lẻ (qua **SNS**) / tóm tắt ngày-tuần (email) |

### Budgets vs Anomaly Detection

| | **AWS Budgets** | **Cost Anomaly Detection** |
|---|---|---|
| Ngưỡng | **Tự đặt** (ví dụ $500/tháng) | **Không cần**, ML tự học |
| Phát hiện | Vượt ngân sách | Hành vi **bất thường** so với lịch sử |

### 💡 Mẹo thi SAA
- **"Phát hiện chi tiêu bất thường bằng ML, không cần đặt ngưỡng, có root cause"** → **Cost Anomaly Detection**.
