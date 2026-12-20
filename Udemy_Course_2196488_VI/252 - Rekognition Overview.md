# Bài 252 – Tổng quan Amazon Rekognition

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Rekognition** – dịch vụ dùng **machine learning** để tìm **vật thể, người, văn bản, cảnh** trong **ảnh và video**.

Có thể **phân tích khuôn mặt** và **tìm kiếm khuôn mặt** để **xác minh người dùng**, **đếm số người** trong ảnh… Có thể tạo **database khuôn mặt quen thuộc** riêng, hoặc so với **database người nổi tiếng** để tìm người trong ảnh.

### Use case
- **Gắn nhãn (labeling)** ảnh và video;
- **Kiểm duyệt nội dung (content moderation)**;
- **Phát hiện văn bản** (text detection);
- **Phát hiện và phân tích khuôn mặt**: giới tính, độ tuổi, cảm xúc;
- **Tìm kiếm và xác minh khuôn mặt**;
- **Nhận diện người nổi tiếng**;
- **Pathing** – theo dõi đường đi, ví dụ phân tích video trận đấu thể thao.

Nhớ: **Rekognition là về ảnh và video**.

### Ví dụ trên website Rekognition
- Nhận diện thành phần ảnh: người, đá, xe đạp địa hình, đỉnh núi, ngoài trời;
- Gắn nhãn: chó golden retriever, chó;
- Kiểm duyệt nội dung: ảnh có phù hợp mọi lứa tuổi không;
- Phát hiện văn bản: ví dụ số áo của vận động viên trong một cuộc chạy;
- Phân tích khuôn mặt: người này trông vui, đang cười, mắt mở, là nữ;
- Tìm kiếm/xác minh khuôn mặt cho ứng dụng bảo mật;
- Nhận diện người nổi tiếng: chụp ảnh và nhận ra họ;
- Pathing: theo dõi cầu thủ trong trận bóng để phân tích real-time.

### Content Moderation – cần biết cho đề thi
Dùng để phát hiện nội dung **không phù hợp, không mong muốn hoặc xúc phạm** trong ảnh/video. Dùng cho **mạng xã hội**, **truyền thông**, **quảng cáo**, **thương mại điện tử** – tạo trải nghiệm **an toàn**, đảm bảo ảnh hiển thị không chứa nội dung bị coi là xúc phạm (phân biệt chủng tộc, khiêu dâm…).

Cách hoạt động:
1. Ảnh được Rekognition phân tích.
2. Đặt **Minimum Confidence Threshold** cho các mục bị gắn cờ – phần trăm tùy chọn. **Ngưỡng càng thấp thì càng nhiều kết quả khớp**. Độ tin cậy thể hiện Rekognition chắc chắn đến đâu rằng ảnh bị gắn cờ thực sự không phù hợp.
3. Với ảnh bị gắn cờ, có thể **duyệt thủ công bởi con người** bằng **Amazon Augmented AI (A2I)** (tùy chọn).

Quy trình này giúp **tự động gắn cờ** ảnh nhạy cảm rồi **duyệt thủ công lần cuối** để quyết định giữ hay xóa – giúp **tuân thủ quy định** nếu phải phát hiện nội dung này trước khi đăng lên ứng dụng.

---

## 2. Phân tích & tóm tắt kiến thức

### Rekognition trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Đầu vào | **Ảnh & video** |
| Tính năng | Labeling, **content moderation**, text detection, **face detection/analysis**, face search/verification, **celebrity recognition**, pathing |
| Đặc biệt | **Minimum Confidence Threshold** + **Amazon A2I** (human review) |

### Luồng content moderation
```text
Image/Video ─► Rekognition (DetectModerationLabels, Minimum Confidence = X%)
                 │ flagged
                 ▼
          Amazon A2I (human review, tùy chọn) ─► Giữ / Xóa
```

### 💡 Mẹo thi SAA
- **"Nhận diện khuôn mặt, vật thể, người nổi tiếng trong ảnh/video"** → **Rekognition**.
- **"Tự động lọc ảnh không phù hợp do người dùng upload + người duyệt lại"** → **Rekognition Content Moderation + A2I**.
- Ngưỡng confidence **thấp → nhiều cờ hơn** (an toàn hơn nhưng nhiều báo động giả).
