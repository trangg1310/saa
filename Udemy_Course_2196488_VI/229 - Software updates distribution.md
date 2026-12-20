# Bài 229 – Kiến trúc: Phân phối bản cập nhật phần mềm

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Thêm một bài về kiến trúc giải pháp: **giảm tải (offloading) việc phân phối bản cập nhật phần mềm**.

### Bối cảnh
Có một ứng dụng chạy trên **EC2**, thỉnh thoảng phát hành **bản cập nhật phần mềm**. Hãy nghĩ tới các máy tính cần tải bản vá từ chúng ta, và bản vá nằm trên EC2.

Khi có bản cập nhật mới, sẽ có **rất nhiều request** vì nhiều người muốn cập nhật. Nội dung được phân phối **ồ ạt qua mạng** → **tốn rất nhiều tiền**. Hơn nữa, ta **không muốn thay đổi hay thiết kế lại** ứng dụng; chỉ muốn **tối ưu chi phí và CPU**. Có cách dễ không? Tất nhiên là có.

### Hiện trạng
Ứng dụng cổ điển **ELB + ASG**, chạy **multi-AZ**; giả sử các instance **M5** phân phối bản cập nhật. Để đơn giản, các bản cập nhật được đặt trong **Amazon EFS**.

### Giải pháp: đặt CloudFront phía trước
Làm sao để ứng dụng scale toàn cầu hơn, **giảm CPU** và **giảm chi phí**? Rất dễ: **đặt CloudFront lên trên**. CloudFront là cứu tinh, vì:
- **Không thay đổi kiến trúc**;
- **Cache file cập nhật tại edge**, vì file cập nhật **không đổi, không động, là tĩnh**;
- EC2 không serverless, nhưng **CloudFront thì có**, và nó **scale cho ta** → ASG **không phải scale nhiều**, ta **tiết kiệm rất nhiều** chi phí **EC2**, **network**, **EFS**…, và cả về tính sẵn sàng.

Nhớ: **CloudFront là cách cực kỳ dễ** để làm một ứng dụng sẵn có **scale tốt hơn và rẻ hơn** nếu nội dung **chủ yếu là tĩnh**, chỉ cần cache tại các edge khắp thế giới. Đôi khi **giải pháp tốt nhất là giải pháp đơn giản nhất**.

---

## 2. Phân tích & tóm tắt kiến thức

### Trước và sau
```text
TRƯỚC:  Clients (hàng triệu) ──► ELB ──► ASG (M5, multi-AZ) ──► EFS (update files)
        → EC2 scale mạnh, tốn CPU, network, EFS throughput

SAU:    Clients ──► CloudFront (cache tại edge) ──(cache miss)──► ELB ──► ASG ──► EFS
        → Phần lớn request trả từ edge; origin gần như "nhàn rỗi"
```

### Lợi ích

| Lợi ích | Vì sao |
|---|---|
| **Không đổi kiến trúc** | Chỉ thêm CloudFront với ELB làm origin |
| **Giảm chi phí EC2 / EFS** | Ít request tới origin → ASG ít scale |
| **Giảm chi phí network** | Data transfer từ CloudFront thường rẻ hơn từ EC2 |
| **Scale toàn cầu, độ trễ thấp** | Cache tại edge gần người dùng |
| **Tính sẵn sàng** | CloudFront hấp thụ đợt tăng tải |

### 💡 Mẹo thi SAA
- **"Nội dung tĩnh, nhiều người tải cùng lúc, không muốn thay đổi ứng dụng, giảm chi phí"** → **thêm CloudFront** trước ELB/EC2.
- Đề thường đặt bẫy bằng các phương án phức tạp (chuyển sang S3, thêm instance lớn hơn…). Khi đề nhấn mạnh **"không re-architect"**, đáp án đơn giản nhất là **CloudFront**.
