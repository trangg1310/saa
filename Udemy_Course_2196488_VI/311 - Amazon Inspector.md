# Bài 311 – Amazon Inspector

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Inspector** – chạy **đánh giá bảo mật tự động** trên một số thứ:

### 1. EC2 instance
- Dùng **Systems Manager (SSM) agent** trên EC2; Inspector bắt đầu đánh giá bảo mật instance.
- Phân tích **khả năng truy cập mạng ngoài ý muốn (network reachability)** và **hệ điều hành đang chạy** với các **lỗ hổng đã biết**.
- Thực hiện **liên tục**.

### 2. Container image trên Amazon ECR
Ví dụ Docker image: khi được **push lên ECR**, Inspector phân tích với các **lỗ hổng đã biết**.

### 3. Lambda function
Khi **deploy**, Lambda được Inspector phân tích **lỗ hổng phần mềm** trong **code** và **package dependency**.

### Báo cáo
Inspector báo **findings** vào **AWS Security Hub**, và gửi **sự kiện** vào **Amazon EventBridge** → xem tập trung các lỗ hổng trên hạ tầng, và tự động hóa bằng EventBridge.

### Inspector đánh giá gì
Nhớ: Inspector **chỉ cho**: **EC2 đang chạy**, **container image trên ECR**, **Lambda function**.
- **Quét liên tục** hạ tầng, **chỉ khi cần**.
- Dùng **database lỗ hổng (CVE)** để tìm lỗ hổng package cho EC2, ECR, Lambda.
- **Network reachability** cho EC2.
- Khi **database CVE được cập nhật**, Inspector **tự chạy lại** để kiểm tra toàn bộ hạ tầng.
- Mỗi lần chạy, gán **điểm rủi ro (risk score)** cho từng lỗ hổng để **ưu tiên xử lý**.

---

## 2. Phân tích & tóm tắt kiến thức

### Inspector trong một bảng

| Đối tượng | Đánh giá | Yêu cầu |
|---|---|---|
| **EC2** | Lỗ hổng OS/package (CVE) + **network reachability** | **SSM Agent** |
| **ECR images** | Lỗ hổng trong image khi push | – |
| **Lambda** | Lỗ hổng code & dependency khi deploy | – |

| Thuộc tính | Giá trị |
|---|---|
| Kiểu quét | **Liên tục**, tự chạy lại khi **CVE database cập nhật** |
| Đầu ra | **Risk score**, findings → **Security Hub**, **EventBridge** |

### GuardDuty vs Inspector vs Macie

| Dịch vụ | Trả lời câu hỏi |
|---|---|
| **GuardDuty** | Có **hoạt động độc hại** trong account không? |
| **Inspector** | Workload (EC2/ECR/Lambda) có **lỗ hổng phần mềm** không? |
| **Macie** | S3 có **dữ liệu nhạy cảm (PII)** không? |

### 💡 Mẹo thi SAA
- **"Quét lỗ hổng EC2 / container image / Lambda (CVE)"** → **Inspector**.
- **"Kiểm tra EC2 có port mở ra Internet ngoài ý muốn"** → Inspector **network reachability**.
