# Bài 253 – Tổng quan Amazon Transcribe

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Transcribe** – như tên gọi, **tự động chuyển giọng nói thành văn bản (speech-to-text)**. Bạn đưa vào audio, nó tự **phiên âm** ra văn bản, ví dụ: "Hello, my name is Stephane and I hope you're enjoying the course."

**Cách làm:** dùng quá trình **deep learning** gọi là **ASR – Automatic Speech Recognition** để chuyển giọng nói thành văn bản **nhanh và chính xác**.

### Tính năng cần biết
- **Tự động loại bỏ PII** (thông tin định danh cá nhân) bằng **Redaction**: ví dụ tuổi, tên, số an sinh xã hội… được tự động xóa.
- **Tự động nhận diện ngôn ngữ** cho **audio đa ngôn ngữ**: ví dụ có tiếng Pháp, tiếng Anh, tiếng Tây Ban Nha – Transcribe đủ thông minh để nhận ra.

### Use case
- **Phiên âm cuộc gọi chăm sóc khách hàng**;
- **Tự động tạo phụ đề (closed captioning, subtitling)**;
- **Sinh metadata** cho tài sản media để tạo **kho lưu trữ tìm kiếm được hoàn toàn**.

### Demo
- **Create transcript**, ngôn ngữ English (US), **Start streaming**: nói "Hello, I really like this course" → audio được phiên âm ngay thành văn bản.
- Bật **PII identification & redaction**: nói tên, tuổi, số điện thoại → **tên và số điện thoại bị ẩn**.
- **Automatic language identification**: chọn tiếng Anh và tiếng Pháp, nói câu tiếng Anh rồi câu tiếng Pháp → cả hai đều được nhận diện và phiên âm.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **Speech → Text** (ASR) |
| Tính năng | **PII Redaction**, **Automatic language identification** (đa ngôn ngữ), streaming & batch |
| Use case | Phiên âm call center, **phụ đề**, metadata để tìm kiếm media |

### 💡 Mẹo thi SAA
- **"Chuyển audio thành text / tạo phụ đề"** → **Transcribe**.
- **"Phiên âm cuộc gọi nhưng phải ẩn thông tin cá nhân"** → **Transcribe PII Redaction**.
- Transcribe (speech → text) **ngược** với **Polly** (text → speech).
