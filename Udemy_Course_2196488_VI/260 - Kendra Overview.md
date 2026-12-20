# Bài 260 – Tổng quan Amazon Kendra

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một dịch vụ ML khác trên AWS: **Amazon Kendra** – dịch vụ **tìm kiếm tài liệu (document search)** fully managed, **chạy bằng machine learning**, cho phép **trích xuất câu trả lời từ bên trong tài liệu**. Tài liệu có thể là **text, PDF, HTML, PowerPoint, Microsoft Word, FAQ**…

Có rất nhiều **nguồn dữ liệu** chứa tài liệu (một số hiện trên màn hình); chúng được Kendra **đánh index**, Kendra xây dựng nội bộ một **knowledge index** dựa trên ML.

### Lợi ích cho người dùng cuối
- **Tìm kiếm bằng ngôn ngữ tự nhiên**, giống tìm trên Google. Ví dụ người dùng hỏi Kendra: "**Bàn hỗ trợ IT ở đâu?**" → Kendra trả lời: "**Tầng 1**" – vì Kendra biết, từ mọi tài liệu đã đọc, bàn hỗ trợ IT ở tầng 1. Rất tuyệt.
- Có thể tìm kiếm thông thường, và Kendra **học từ tương tác và phản hồi của người dùng** để **đẩy kết quả được ưa thích** lên – gọi là **incremental learning**.
- **Tinh chỉnh kết quả tìm kiếm** theo **mức độ quan trọng** của dữ liệu, **độ mới**, hoặc **bộ lọc tùy biến**.

Với đề thi: hễ thấy **dịch vụ tìm kiếm tài liệu** → nghĩ **Amazon Kendra**.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **Tìm kiếm tài liệu bằng ML**, trả lời câu hỏi từ nội dung tài liệu |
| Định dạng | Text, PDF, HTML, PowerPoint, Word, FAQ… |
| Tính năng | **Natural language search**, **incremental learning**, tinh chỉnh theo độ quan trọng/độ mới/bộ lọc |

### Kendra vs OpenSearch

| | **Kendra** | **OpenSearch** |
|---|---|---|
| Kiểu | **Hỏi đáp ngôn ngữ tự nhiên** trên tài liệu doanh nghiệp | Full-text search, log analytics |
| ML | Có sẵn | Tự cấu hình |

### 💡 Mẹo thi SAA
- **"Document search", "hỏi đáp từ tài liệu nội bộ"** → **Kendra**.
