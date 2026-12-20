# Bài 186 – SQS: Long Polling

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng bàn về **long polling** trong Amazon SQS.

Ý tưởng: consumer yêu cầu message từ queue, và nếu **lúc đó queue chưa có message**, consumer có thể **chờ** message đến. Đó gọi là **long polling**.

Có queue, consumer poll queue nhưng **chờ** message đến. Một message tới, và **ngay khi** message tới, nó được gửi cho consumer.

Lợi ích của long polling:
- Consumer **giảm số lượng API call**, vì mỗi lần gọi là một lần gọi "dài" – consumer hỏi SQS và chờ, ví dụ 10 giây, để có message.
- Cùng với ít API call hơn, ta còn **giảm độ trễ** của ứng dụng: ngay khi SQS nhận được message, nó gửi cho consumer → consumer nhận message với **ít độ trễ nhất**.

Long polling có thể đặt từ **1 đến 20 giây**. Chờ càng lâu càng hiệu quả, càng ít API call tới SQS → thời gian chờ **20 giây** thường được ưa chuộng.

Nhìn chung nên **ưu tiên long polling hơn short polling**. Có thể bật ở **cấp queue** hoặc ở **cấp API** bằng tham số **`WaitTimeSeconds`**.

---

## 2. Phân tích & tóm tắt kiến thức

### Short polling vs Long polling

| | Short polling | Long polling |
|---|---|---|
| Khi queue rỗng | Trả về ngay (rỗng) | **Chờ** tới khi có message hoặc hết thời gian |
| Số API call | Nhiều (tốn tiền, nhiều response rỗng) | **Ít hơn** |
| Độ trễ nhận message | Phụ thuộc tần suất poll | **Thấp** – có message là trả ngay |
| Cấu hình | `WaitTimeSeconds = 0` | `WaitTimeSeconds = 1–20` |

### Cách bật
- **Cấp queue**: thuộc tính **Receive message wait time** (`ReceiveMessageWaitTimeSeconds`).
- **Cấp API**: tham số **`WaitTimeSeconds`** trong `ReceiveMessage`.

```bash
aws sqs receive-message --queue-url <URL> --wait-time-seconds 20 --max-number-of-messages 10
```

### 💡 Mẹo thi SAA
- Đề hỏi **"giảm số API call tới SQS"**, **"giảm chi phí"**, **"giảm empty responses"**, **"giảm latency"** → **bật Long Polling** (WaitTimeSeconds tối đa 20s).
- Giới hạn tối đa là **20 giây**.
