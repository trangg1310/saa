# Bài 262 – Tổng quan Amazon Textract

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon Textract** – dùng để **trích xuất văn bản** (vì thế mới có tên này). Trích xuất **văn bản, chữ viết tay, hoặc dữ liệu** từ **bất kỳ tài liệu scan nào**; phía sau dùng **AI/machine learning**.

Ví dụ có một **bằng lái xe**, upload vào Textract → tự động được phân tích → kết quả trả về dưới dạng **file dữ liệu** → trích xuất được **ngày sinh**, **số giấy tờ**…

Có thể trích xuất mọi dữ liệu, kể cả từ **biểu mẫu (forms)** và **bảng (tables)**; đọc được **PDF, ảnh**…

### Use case
- **Dịch vụ tài chính**: xử lý **hóa đơn**, **báo cáo tài chính**;
- **Y tế**: **hồ sơ bệnh án**, **yêu cầu bảo hiểm**;
- **Khu vực công**: **tờ khai thuế**, **giấy tờ tùy thân**, **hộ chiếu**.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **OCR thông minh**: văn bản, **chữ viết tay**, **forms**, **tables** |
| Đầu vào | PDF, ảnh scan |
| Use case | Hóa đơn, báo cáo tài chính, hồ sơ y tế, bảo hiểm, thuế, ID, hộ chiếu |

### Textract vs Rekognition (text)

| | **Textract** | **Rekognition text detection** |
|---|---|---|
| Đối tượng | **Tài liệu** (forms, tables, PDF) | Chữ trong **ảnh/video** (biển báo, số áo) |

### 💡 Mẹo thi SAA
- **"Trích xuất dữ liệu từ tài liệu scan / form / hóa đơn"** → **Textract**.
