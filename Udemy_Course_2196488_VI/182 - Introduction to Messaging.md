# Bài 182 – Giới thiệu về Messaging (tích hợp & truyền thông điệp)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chào mừng đến với section **AWS integration và messaging**. Section này khá thú vị vì ta sẽ thấy cách điều phối (orchestrate) các service với nhau bằng **middleware**.

Khi triển khai nhiều ứng dụng, sớm muộn chúng cũng phải **giao tiếp với nhau**: chia sẻ thông tin, chia sẻ dữ liệu. Có **hai kiểu (pattern)** giao tiếp giữa các ứng dụng:

**1. Giao tiếp đồng bộ (synchronous):** ứng dụng kết nối **trực tiếp** tới ứng dụng khác.
Ví dụ: ta bán hàng online, có **buying service** (dịch vụ mua hàng). Khi có người mua, ta cần gọi **shipping service** (dịch vụ giao hàng) để gửi món hàng đó. Buying service và shipping service kết nối trực tiếp với nhau: "Có đơn mua mới, shipping service, làm đi!".

**2. Giao tiếp bất đồng bộ (asynchronous) hay dựa trên sự kiện (event-based):** có một **middleware** – gọi là **queue** (hàng đợi) hoặc tên khác – nằm giữa các ứng dụng.
Lần này buying service nói: "Có người mua hàng, tôi sẽ bỏ thông tin vào queue", vậy thôi. Shipping service hỏi queue: "Có gì mới được mua không?", queue trả về phần tử đó và shipping service xử lý theo ý mình. Hai service **không kết nối trực tiếp**, có queue ở giữa → đây là **bất đồng bộ**.

**Vấn đề của giao tiếp đồng bộ:** nếu một service bị service kia **làm quá tải** – ví dụ lượng mua tăng đột biến – sẽ là vấn đề lớn. Ví dụ dịch vụ encode video bình thường encode 10 video, bỗng phải encode 1.000 video → service bị quá tải và **sập**.

Vì vậy khi có **traffic tăng đột biến** hoặc **không dự đoán được**, thường tốt hơn là **tách rời (decouple)** ứng dụng và để **lớp decoupling tự scale** thay bạn. Lớp đó có thể là:
- **SQS** – mô hình **queue** (hàng đợi);
- **SNS** – mô hình **pub/sub** (publish/subscribe);
- **Kinesis** – nếu làm **streaming thời gian thực** và có **big data**.

Ta sẽ học cả ba trong section này. Nhờ chúng, các service của bạn có thể **scale độc lập** với nhau, và bản thân SQS, SNS, Kinesis cũng scale rất, rất tốt. Đó là toàn bộ triết lý. Hẹn gặp ở bài sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Đồng bộ vs bất đồng bộ

| | Synchronous | Asynchronous / Event-based |
|---|---|---|
| Kết nối | Trực tiếp A → B | A → **middleware** → B |
| Khi traffic tăng đột biến | B dễ quá tải, lỗi lan sang A | Middleware hấp thụ (buffer), B xử lý theo tốc độ riêng |
| Phụ thuộc | Chặt (tight coupling) | Lỏng (**loose coupling / decoupling**) |
| Scale | Phải scale cùng nhau | Scale **độc lập** |

### Ba dịch vụ decoupling chính

| Dịch vụ | Mô hình | Dùng khi |
|---|---|---|
| **Amazon SQS** | Queue (consumer **kéo – pull** message) | Tách tầng ứng dụng, buffer công việc |
| **Amazon SNS** | Pub/Sub (đẩy – push tới nhiều subscriber) | Một sự kiện → nhiều người nhận |
| **Amazon Kinesis** | Streaming real-time | Big data, clickstream, IoT, log, phân tích thời gian thực |

### 💡 Mẹo thi SAA
- Thấy cụm **"decouple"**, **"sudden spike"**, **"unpredictable traffic"**, **"service bị quá tải / timeout"** → nghĩ ngay tới **SQS / SNS / Kinesis**.
- Chọn dịch vụ theo **mô hình**: hàng đợi → SQS; một-gửi-nhiều-nhận → SNS; dòng dữ liệu real-time lớn → Kinesis.
