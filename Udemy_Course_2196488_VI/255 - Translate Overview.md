# Bài 255 – Tổng quan Amazon Translate

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Translate** – như tên gọi, là dịch vụ **dịch ngôn ngữ tự nhiên và chính xác**.

Translate cho phép **bản địa hóa (localize)** nội dung – ví dụ **website và ứng dụng** – cho **người dùng quốc tế**, và **dịch khối lượng lớn văn bản** một cách hiệu quả.

Ví dụ câu tiếng Anh "Hi, my name is Stephane" được dịch sang tiếng Pháp, tiếng Bồ Đào Nha, tiếng Hindi… (giảng viên đọc minh họa).

Dịch vụ rất đơn giản.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **Dịch máy** (neural machine translation) |
| Use case | **Localize** website/app, dịch **khối lượng lớn** văn bản |
| Tính năng thêm | Custom terminology, batch & real-time translation |

### 💡 Mẹo thi SAA
- **"Dịch nội dung sang nhiều ngôn ngữ / localization"** → **Translate**.
- Pipeline đa ngôn ngữ: **Transcribe** (audio → text) → **Translate** → **Polly** (text → audio).
