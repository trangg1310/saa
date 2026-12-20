# Bài 185 – SQS: Message Visibility Timeout

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về một khái niệm quan trọng: **message visibility timeout**.

Khi một message được consumer **poll**, nó trở nên **vô hình (invisible)** với các consumer khác.

Ví dụ: thời gian chạy từ trái sang phải. Một consumer gọi **ReceiveMessage**, một message được trả về. Lúc này **visibility timeout bắt đầu**, mặc định là **30 giây** – nghĩa là trong 30 giây đó message phải được xử lý. Nếu cùng consumer hoặc consumer khác gọi ReceiveMessage trong cửa sổ timeout, message đó **không được trả về**. Nói cách khác, trong thời gian visibility timeout, message vô hình với các consumer khác.

Nhưng khi visibility timeout **hết** mà message **chưa bị xóa**, message sẽ được "đặt lại" vào queue, và consumer khác (hoặc chính consumer cũ) gọi ReceiveMessage sẽ **nhận lại đúng message đó**. Điều này cực kỳ quan trọng phải hiểu.

Nhìn lại sơ đồ: nếu **không xử lý xong** message trong cửa sổ visibility timeout, nó có thể bị **xử lý hai lần** – bởi hai consumer khác nhau hoặc hai lần bởi cùng một consumer.

Vì vậy, nếu consumer đang xử lý một message và biết mình **cần thêm thời gian** (nếu không sẽ vượt quá cửa sổ timeout), có API **`ChangeMessageVisibility`**. Consumer gọi API này để nói với SQS: "đừng làm message này hiện lại lúc này, tôi cần thêm thời gian xử lý".

**Đặt giá trị visibility timeout thế nào?**
- Đặt **rất cao** (ví dụ vài giờ) mà consumer **crash** → phải đợi hàng giờ message mới hiện lại trong queue → mất rất nhiều thời gian.
- Đặt **rất thấp** (vài giây) mà consumer không đủ thời gian xử lý → message bị nhiều consumer đọc nhiều lần → **xử lý trùng lặp**.

→ Visibility timeout nên đặt ở **mức hợp lý** với ứng dụng, và consumer nên được lập trình để gọi **ChangeMessageVisibility** khi cần thêm thời gian. Hiểu khái niệm này rất quan trọng vì **đề thi có các tình huống về nó**.

### Demo trên console
Mở **hai cửa sổ** "Send and receive messages" (hai consumer). Ở cửa sổ thứ nhất gửi "hello world" vào queue (timeout mặc định 30s).

Ở cửa sổ thứ nhất **poll** → message xuất hiện. Ở cửa sổ thứ hai poll → **message không xuất hiện**, vì đang trong visibility timeout: trong 30 giây đó consumer thứ nhất đang xử lý nên consumer thứ hai không thấy.

Giả sử consumer thứ nhất ngừng lại, **không xóa** message. Sau khi hết timeout, ở cửa sổ thứ hai message **đã được nhận** vì nó được đặt lại vào queue. Giờ ta làm đúng: **xóa** message → xử lý xong hoàn toàn. Nhưng chú ý **receive count = 2** – message đã được nhận hai lần.

Muốn đổi mặc định: vào **Edit** → **Visibility timeout** có thể đặt từ **0 giây** (hoàn toàn không khuyến nghị) đến **12 giờ**. 30 giây là ổn, và nhớ: nếu consumer cần thêm thời gian cho một message, hãy gọi **ChangeMessageVisibility** để tăng visibility của riêng message đó.

---

## 2. Phân tích & tóm tắt kiến thức

### Dòng thời gian visibility timeout
```text
t=0   ReceiveMessage (consumer A) ──┐
                                    │  Message INVISIBLE (mặc định 30s)
      ReceiveMessage (B) → không thấy│
                                    │
      A gọi DeleteMessage  → ✅ xong, không ai thấy nữa
      HOẶC
      A gọi ChangeMessageVisibility → kéo dài thời gian ẩn
      HOẶC
t=30s hết timeout, chưa Delete → message VISIBLE lại → B nhận → xử lý trùng ⚠️
```

### Thông số

| Thuộc tính | Giá trị |
|---|---|
| Mặc định | **30 giây** |
| Khoảng cho phép | **0 giây → 12 giờ** |
| API kéo dài | **`ChangeMessageVisibility`** |

### Chọn giá trị

| Đặt quá cao | Đặt quá thấp |
|---|---|
| Consumer crash → message bị "kẹt" lâu mới xử lý lại | Chưa xử lý xong đã hiện lại → **xử lý trùng** |

### 💡 Mẹo thi SAA
- Tình huống **"message bị xử lý nhiều lần / duplicate processing"** → tăng **visibility timeout** hoặc consumer gọi **ChangeMessageVisibility**.
- Tình huống **"consumer crash, message rất lâu mới được xử lý lại"** → visibility timeout đặt **quá cao**.
- Visibility timeout ≠ retention period ≠ delivery delay – đừng nhầm.
