# Bài 257 – Tổng quan Amazon Comprehend

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon Comprehend** rất đơn giản với góc nhìn đề thi: Comprehend để **"hiểu"** mọi thứ – tức là **Natural Language Processing (NLP)**. Hễ thấy **NLP** trong đề → nghĩ **Amazon Comprehend**.

### Comprehend là gì
Dịch vụ **fully managed** và **serverless**, dùng **machine learning** để tìm **insight và mối quan hệ** trong văn bản. Ví dụ:
- Nhận biết **ngôn ngữ** của văn bản;
- Trích xuất **cụm từ khóa**, **địa điểm, người, thương hiệu, sự kiện**;
- **Phân tích cảm xúc (sentiment analysis)**: văn bản tích cực hay tiêu cực tới đâu;
- Phân tích văn bản bằng **tokenization** và **từ loại (parts of speech)**;
- **Tự động sắp xếp** một tập file văn bản **theo chủ đề**, tự tìm ra chủ đề.

Comprehend là đưa rất nhiều dữ liệu vào, rồi Comprehend cố hiểu ý nghĩa – tức là lấy **văn bản/dữ liệu không cấu trúc** và **cấu trúc hóa** nó theo các tính năng trên.

### Use case NLP
- **Phân tích tương tác khách hàng**: nhiều email từ khách hàng, muốn hiểu điều gì dẫn tới trải nghiệm **tích cực hay tiêu cực** với dịch vụ hỗ trợ → dùng Comprehend trích xuất đặc trưng → có **insight kinh doanh** để cải thiện.
- **Nhóm bài viết theo chủ đề** mà Comprehend tự phát hiện: thay vì đọc từng bài, đưa vào Comprehend để nó trả về các chủ đề để nhóm.

Với đề thi: **Comprehend = NLP**.

---

## 2. Phân tích & tóm tắt kiến thức

| Tính năng | Ví dụ |
|---|---|
| Language detection | Văn bản là tiếng gì |
| Entity / key phrase extraction | Người, địa điểm, thương hiệu, sự kiện |
| **Sentiment analysis** | Tích cực / tiêu cực / trung tính |
| Syntax analysis | Tokenization, parts of speech |
| **Topic modeling** | Tự nhóm tài liệu theo chủ đề |

### 💡 Mẹo thi SAA
- **"NLP"**, **"phân tích cảm xúc review/email khách hàng"**, **"trích xuất thực thể từ văn bản"** → **Comprehend**.
- Văn bản **y tế** → **Comprehend Medical** (bài 258).
