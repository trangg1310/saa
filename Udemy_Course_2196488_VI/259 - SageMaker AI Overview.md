# Bài 259 – Tổng quan Amazon SageMaker AI

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon SageMaker** – dịch vụ **fully managed** cho **developer và data scientist** để **xây dựng mô hình machine learning**.

Mọi dịch vụ đã học trong section này là **ML managed có mục đích cụ thể**: dịch văn bản, phiên âm audio, chuyển văn bản thành giọng nói, phân tích văn bản… Còn **SageMaker** là dịch vụ ML **cấp cao hơn**, nơi developer/data scientist trong tổ chức **tự tạo và xây dựng mô hình** – **phức tạp và khó dùng hơn nhiều**.

Xây mô hình ML gồm nhiều bước, khó làm ở một chỗ, và còn phải **provision server** để tính toán tạo mô hình – rất cồng kềnh. SageMaker giúp bạn **suốt cả quy trình**.

### Ví dụ (phiên bản đơn giản hóa)
Muốn xây mô hình **dự đoán điểm thi** chứng chỉ AWS của bạn:
1. **Thu thập dữ liệu** từ kết quả thực của học viên: hỏi khoảng 10.000 học viên về số năm kinh nghiệm IT, kinh nghiệm AWS, thời gian học khóa, số đề luyện tập đã làm… – càng nhiều dữ liệu càng tốt.
2. **Gắn nhãn (label) dữ liệu**: chỉ rõ cột nào tương ứng với gì, và gán **điểm thực tế** mỗi người đạt được – ví dụ có người trượt với 670 (có thể chưa học hết khóa), có người đỗ 990, người khác 934… Việc gắn nhãn trên thực tế có thể khá phức tạp.
3. **Xây dựng mô hình ML**: làm sao dự đoán điểm từ dữ liệu lịch sử.
4. **Huấn luyện (train) và tinh chỉnh (tune)** mô hình – cũng khá khó: tinh chỉnh dần để mô hình khớp dữ liệu và kết quả tốt hơn.
5. **Triển khai (deploy)** mô hình để sử dụng: có dữ liệu mới – ví dụ bạn là học viên mới, tôi khảo sát số năm kinh nghiệm IT, AWS, thời gian học… – áp mô hình đã tạo → mô hình dự đoán, ví dụ: "học viên này sẽ đỗ với 906 điểm".

Toàn bộ quá trình **gắn nhãn, xây dựng, huấn luyện, tinh chỉnh, áp dụng** đều làm được trong **SageMaker**.

---

## 2. Phân tích & tóm tắt kiến thức

### Vòng đời ML với SageMaker
```text
Thu thập dữ liệu ─► Gắn nhãn ─► Xây mô hình ─► Train & Tune ─► Deploy ─► Dự đoán dữ liệu mới
                    (Ground Truth)                               (Endpoint)
```

### SageMaker vs dịch vụ AI chuyên biệt

| | **AI services** (Rekognition, Transcribe, Comprehend…) | **SageMaker** |
|---|---|---|
| Người dùng | Developer bất kỳ | **Data scientist / ML engineer** |
| Mô hình | **Có sẵn** (pre-trained) | **Tự xây, train, deploy** |
| Độ khó | Gọi API | Phức tạp hơn nhiều |
| Dùng khi | Bài toán phổ biến (ảnh, giọng nói, văn bản) | Bài toán **riêng**, dữ liệu riêng |

### 💡 Mẹo thi SAA
- **"Data scientist muốn build/train/deploy mô hình ML tùy biến"** → **SageMaker**.
- Bài toán chuẩn (nhận diện ảnh, dịch, phiên âm) → dùng **AI service chuyên biệt**, không cần SageMaker.
