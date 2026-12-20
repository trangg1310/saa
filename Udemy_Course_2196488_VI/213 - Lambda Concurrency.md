# Bài 213 – Lambda Concurrency và Throttling

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Lambda concurrency** (đồng thời) và **throttling** (bị bóp/giới hạn).

### Concurrency
Gọi Lambda càng nhiều thì càng có nhiều **lần thực thi đồng thời**, vì Lambda scale rất dễ và nhanh. Tải thấp có thể chỉ 2 lần thực thi đồng thời; tải sự kiện rất cao có thể tới **1.000** lần thực thi đồng thời cùng xử lý.

### Reserved concurrency
Có thể (và nên) **giới hạn số lần thực thi đồng thời** của một function bằng **reserved concurrency**, đặt **ở cấp function**. Ví dụ: "function này chỉ được tối đa **50** lần thực thi đồng thời".

Mỗi lần invoke **vượt giới hạn** sẽ bị **throttle**. Hành vi khác nhau:
- **Invoke đồng bộ (synchronous)**: trả về lỗi throttle **429**.
- **Invoke bất đồng bộ (asynchronous)**: **tự động thử lại** rồi chuyển vào **DLQ** (dead-letter queue).

Cần hơn 1.000 lần đồng thời → mở **support ticket** xin tăng giới hạn.

### Vấn đề khi không đặt reserved concurrency
Có ba ứng dụng:
- **ALB** gắn với Lambda function A;
- Vài người dùng gọi **API Gateway** gắn với function B;
- Một ứng dụng dùng **SDK/CLI** gọi function C.

Tải thấp thì ổn. Nhưng giả sử chạy **khuyến mãi lớn**, rất nhiều người dùng dồn vào ALB. ALB gọi Lambda rất nhiều, Lambda tự scale lên **1.000** lần đồng thời. Trông có vẻ tốt – Lambda đã scale. **Nhưng vấn đề là**: **toàn bộ concurrency đã dồn hết cho ứng dụng đầu tiên** → người dùng API Gateway **bị throttle**, và SDK/CLI **cũng bị throttle**.

→ Điều cần nhớ: **giới hạn concurrency áp dụng cho tất cả function trong account**. Phải cẩn thận vì nếu một function vượt giới hạn, **các function khác có thể bị throttle**. Cực kỳ quan trọng.

### Concurrency với invoke bất đồng bộ
Ví dụ **S3 event notification**: upload rất nhiều file cùng lúc → mỗi file tạo một sự kiện gọi Lambda → rất nhiều lần thực thi đồng thời. Nếu function **không đủ concurrency** (đã đạt giới hạn), các request thêm bị **throttle**.

Nhưng vì là request bất đồng bộ, với mọi lỗi throttle và lỗi hệ thống (**429** và **5xx**), Lambda **trả sự kiện về hàng đợi sự kiện nội bộ** (internal event queue) và **thử chạy lại tới 6 giờ**. Khoảng thời gian giữa các lần thử **tăng theo cấp số nhân (exponential backoff)**, từ **1 giây** tới tối đa **mỗi 5 phút**. Nhờ đó function tiếp tục thử lại và hy vọng tìm được concurrency để chạy.

### Cold start và Provisioned Concurrency
**Cold start**: khi tạo **instance mới** của Lambda function, code phải được **load** và code **bên ngoài handler** phải chạy – tức toàn bộ phần **khởi tạo (init)**. Nếu init lớn (nhiều code, nhiều dependency, kết nối nhiều database, tạo nhiều SDK…) thì có thể **mất nhiều thời gian**. → **Request đầu tiên** do instance mới phục vụ có **độ trễ cao hơn**, có thể ảnh hưởng người dùng – ví dụ chờ 3 giây, rất chậm và làm họ khó chịu.

Giải pháp: **Provisioned Concurrency** – **cấp phát concurrency trước khi function được gọi**. Như vậy **cold start không bao giờ xảy ra**, mọi lần invoke đều có độ trễ thấp. Để quản lý provisioned concurrency, có thể dùng **Application Auto Scaling** – ví dụ theo **lịch (schedule)** hoặc **target tracking** – để đảm bảo đủ function sẵn sàng.

**Lưu ý:** trước đây chạy Lambda **trong VPC** khởi động **rất lâu**. AWS đã công bố cải tiến (blog tháng 10–11/2019) **giảm mạnh cold start trong VPC**. Tin tốt: giờ cold start trong VPC **ảnh hưởng rất nhỏ**.

Có hai sơ đồ (link trong slide) minh họa **reserved concurrency** và **provisioned concurrency** – hãy xem khi rảnh.

---

## 2. Phân tích & tóm tắt kiến thức

### Reserved vs Provisioned concurrency

| | **Reserved Concurrency** | **Provisioned Concurrency** |
|---|---|---|
| Mục đích | **Giới hạn** & **dành riêng** concurrency cho function | **Làm nóng trước** instance → **loại bỏ cold start** |
| Ảnh hưởng | Bảo vệ function khác khỏi bị "đói" concurrency; giới hạn tải xuống DB | Độ trễ thấp, ổn định |
| Chi phí | **Miễn phí** | **Tốn tiền** |
| Quản lý | Đặt số cố định | Có thể dùng **Application Auto Scaling** (schedule / target tracking) |
| Áp dụng cho | Function | **Version / Alias** (không áp dụng `$LATEST`) |

### Hành vi khi bị throttle

| Kiểu invoke | Ví dụ | Khi throttle |
|---|---|---|
| **Synchronous** | API Gateway, ALB, SDK/CLI `RequestResponse` | Trả **429 TooManyRequestsException** |
| **Asynchronous** | S3, SNS, EventBridge | Đưa lại internal queue, **retry tới 6 giờ**, backoff 1 s → 5 phút, rồi **DLQ / on-failure destination** |

### Bài toán "một function ăn hết concurrency"
```text
Account limit = 1.000 (dùng chung)
ALB → Lambda A  ── chiếm 1.000 ──┐
API GW → Lambda B ── 429 ❌       │ Giải pháp: đặt Reserved Concurrency
SDK → Lambda C   ── 429 ❌       ┘ cho A (vd 600), B (vd 300)...
```

### 💡 Mẹo thi SAA
- **"Một function làm các function khác bị throttle"** → đặt **Reserved Concurrency**.
- **"Độ trễ cao ở request đầu tiên / cold start"** → **Provisioned Concurrency** (Java có thêm **SnapStart**, bài 215).
- **"Lambda làm quá tải RDS do quá nhiều kết nối"** → giới hạn **reserved concurrency** hoặc dùng **RDS Proxy** (bài 217).
- Code khởi tạo (kết nối DB, SDK client) nên đặt **ngoài handler** để được tái sử dụng giữa các lần invoke "ấm".
