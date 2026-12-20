# Bài 258 – Tổng quan Amazon Comprehend Medical

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Comprehend Medical** – **phát hiện và trả về thông tin hữu ích** trong **văn bản lâm sàng không cấu trúc**: ví dụ **ghi chú của bác sĩ**, **tóm tắt xuất viện**, **kết quả xét nghiệm**, **ghi chú ca bệnh**.

Dùng **NLP** để phát hiện mọi **thông tin sức khỏe được bảo vệ (PHI – Protected Health Information)** trong tài liệu, qua **API DetectPHI**.

### Kiến trúc
- Lưu tài liệu trong **Amazon S3**, rồi gọi **API Comprehend Medical**;
- Hoặc dùng **Kinesis Data Firehose** để phân tích **thời gian thực**;
- Hoặc dùng **Amazon Transcribe** để **chuyển giọng nói thành văn bản** trước, rồi đưa văn bản vào Comprehend Medical.

### Demo
Vào Comprehend Medical → **Real-time analysis**. Input text giả lập **ghi chú của bác sĩ**. Phân tích → ra các **entity**: tuổi, nghề nghiệp (giáo viên trung học), **tên thủ thuật** và thời điểm, ngày tháng…; **tên thuốc**, **hàm lượng**, **liều dùng**, **đường dùng**, **tần suất**… Dữ liệu trở nên **có tổ chức** – bắt đầu **cấu trúc hóa dữ liệu sức khỏe** từ văn bản không cấu trúc bằng machine learning.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Đầu vào | **Văn bản lâm sàng** không cấu trúc |
| Kỹ thuật | **NLP** chuyên ngành y |
| Đầu ra | Entity: bệnh, thuốc, liều, thủ thuật…; **PHI** (API **DetectPHI**) |

### Kiến trúc
```text
Tài liệu ─► S3 ────────────────┐
Stream   ─► Data Firehose ─────┼─► Comprehend Medical ─► dữ liệu y tế có cấu trúc
Giọng nói ─► Transcribe (text) ┘
```

### 💡 Mẹo thi SAA
- **"Trích xuất thông tin y tế / phát hiện PHI trong ghi chú bác sĩ"** → **Comprehend Medical**.
