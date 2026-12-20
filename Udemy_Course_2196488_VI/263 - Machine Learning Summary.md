# Bài 263 – Tóm tắt các dịch vụ Machine Learning

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tóm tắt các dịch vụ **machine learning** trên AWS – bạn phải **nhớ hết** khi đi thi.

- **Rekognition**: **phát hiện khuôn mặt**, **gắn nhãn**, **nhận diện người nổi tiếng**.
- **Transcribe**: tạo **phụ đề** – chuyển **audio thành văn bản**.
- **Polly**: ngược lại – dùng **văn bản tạo ra audio**.
- **Translate**: **dịch thuật**.
- **Lex**: xây **bot hội thoại / chatbot**; kết hợp với **Connect** thì tạo được **contact center trên cloud**.
- **Comprehend**: **xử lý ngôn ngữ tự nhiên (NLP)**.
- **SageMaker**: dịch vụ ML **đầy đủ tính năng** cho **developer và data scientist**.
- **Kendra**: **công cụ tìm kiếm tài liệu** chạy bằng ML.
- **Personalize**: **gợi ý cá nhân hóa thời gian thực** cho khách hàng.
- **Textract**: **phát hiện và trích xuất văn bản, dữ liệu** từ nhiều loại tài liệu.

Hy vọng bạn nhớ được cả danh sách – sẽ giúp bạn ăn vài điểm trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Bảng tra nhanh (học thuộc)

| Từ khóa trong đề | Dịch vụ |
|---|---|
| Khuôn mặt, vật thể, người nổi tiếng, **kiểm duyệt ảnh/video** | **Rekognition** |
| **Audio → text**, phụ đề, phiên âm cuộc gọi | **Transcribe** |
| **Text → audio**, ứng dụng biết nói | **Polly** |
| Dịch ngôn ngữ, localization | **Translate** |
| **Chatbot**, hiểu intent | **Lex** |
| **Contact center / call center** | **Connect** |
| **NLP**, sentiment, entity, topic | **Comprehend** |
| NLP **y tế**, PHI | **Comprehend Medical** |
| Tự **build/train/deploy** mô hình ML | **SageMaker** |
| **Tìm kiếm tài liệu** bằng ngôn ngữ tự nhiên | **Kendra** |
| **Gợi ý cá nhân hóa** | **Personalize** |
| **Trích xuất văn bản/form/table** từ tài liệu scan | **Textract** |

### Mẹo nhớ theo cặp
```text
Transcribe (nói → chữ)   ⟷   Polly (chữ → nói)
Lex (bot hiểu lời nói)   +   Connect (tổng đài)
Comprehend (hiểu chữ)    →   Comprehend Medical (hiểu chữ y tế)
Rekognition (ảnh/video)  vs  Textract (tài liệu)
```
