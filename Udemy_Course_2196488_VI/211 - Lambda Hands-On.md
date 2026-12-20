# Bài 211 – AWS Lambda: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng thực hành Lambda. Nếu vào **Lambda console** mà thấy màn hình khác, sửa URL thành **/begin** – tôi thích giao diện nhỏ này vì nó minh họa cách Lambda hoạt động.

### Trang giới thiệu (/begin)
- Lambda function có thể viết bằng nhiều ngôn ngữ: **.NET, Java, Node.js, Python, Ruby**, hoặc **custom runtime**. Chọn Node.js, bấm **Run** → "Hello from Lambda".
- **Lambda responds to events**: có nhiều nguồn sự kiện kích hoạt Lambda. Hiện có **streaming analytics** gửi dữ liệu vào Lambda. Bấm nhiều vào các nguồn (điện thoại, camera…) → Lambda **scale lên**: từ một cặp bánh răng thành 8–9 → Lambda **scale liền mạch** mà không phải quản lý server. Lambda phản ứng với sự kiện như streaming analytics, điện thoại gửi dữ liệu vào backend mobile/IoT, ảnh được thả vào S3 – theo thời gian thực.
- Chi phí: số lần invoke càng nhiều, ban đầu miễn phí nhờ free tier, nhưng khi nhiều sự kiện thì chi phí cộng dồn. Lambda có thể rẻ, nhưng bạn cần ước lượng workload để biết tốn bao nhiêu.

### Tạo function
**Create function** → **Use a blueprint** → **hello world** (Python). Tên **HelloWorld**.

**Execution role**: Lambda function có **execution role** – tương tự role gán cho EC2, nhưng cho Lambda. Chọn **Create a new role with basic Lambda permissions**. Code được tạo tự động. **Create function**.

### Code và test
Có code: load function, và **handler** – thứ được gọi khi có **event** truyền vào; in ra value1, value2, value3 rồi trả về giá trị key đầu tiên. Không cần hiểu code, chỉ biết đây là code chạy mỗi lần Lambda được gọi.

Bấm **Test** → **thành công**, kết quả **value1**. JSON đầu vào là template hello-world: `key1: value1, key2: value2, key3: value3`. Có log thực thi.

Gây lỗi: tạm xóa một key rồi test → code **thất bại** vì không xử lý ngoại lệ. Thêm lại, test lại OK. **Lưu test event** tên **HelloWorld** để test bao nhiêu lần cũng được.

### Monitoring
Tab **Monitor**: số lần invoke từ **CloudWatch** (cần thời gian để có dữ liệu). **View CloudWatch Logs** → log của function: thấy lần chạy đầu (value1…), và **lỗi** đã xảy ra khi ta cố tình gây lỗi → **debug trực tiếp từ CloudWatch Logs**.

### Configuration
- **General configuration**: **memory** (rất lớn hoặc rất nhỏ), **ephemeral storage**, **timeout** (chạy bao lâu thì coi là lỗi), **execution role**.
- Execution role là **AWSLambdaBasicExecutionRole**, quyền liên quan tới **CloudWatch Logs** – cho phép Lambda **ghi log**. Muốn Lambda làm việc với **S3**… thì **thêm quyền vào IAM role** này.
- **Permissions**: tóm tắt role – CloudWatch Logs được phép với **3 action**; xem theo resource hoặc theo action.
- **Triggers**: chưa có, nhưng **Add trigger** liệt kê mọi nguồn sự kiện có thể kích hoạt Lambda – rất nhiều, cả AWS lẫn đối tác. **S3** là một use case chính: chọn bucket và loại sự kiện.

Ta đã thấy Lambda hoạt động từ đầu tới cuối. Dịch vụ rất đầy đủ nhưng vậy là đủ cho phần giới thiệu.

---

## 2. Phân tích & tóm tắt kiến thức

### Các khái niệm trong lab

| Khái niệm | Ý nghĩa |
|---|---|
| **Handler** | Hàm được gọi khi có event (vd `lambda_handler(event, context)`) |
| **Event** | JSON đầu vào (từ test, S3, API Gateway…) |
| **Execution role** | IAM role Lambda **đảm nhận** để gọi dịch vụ AWS |
| **AWSLambdaBasicExecutionRole** | Quyền tối thiểu: tạo log group/stream, ghi log vào **CloudWatch Logs** |
| **Trigger** | Nguồn sự kiện gọi Lambda (S3, SQS, API Gateway, EventBridge…) |
| **Timeout** | Thời gian tối đa mỗi lần chạy (≤ 15 phút) |

### Code mẫu (Python blueprint)
```python
import json

def lambda_handler(event, context):
    print("value1 = " + event['key1'])
    print("value2 = " + event['key2'])
    print("value3 = " + event['key3'])
    return event['key1']
```

### 💡 Mẹo thi SAA
- Lambda cần truy cập S3/DynamoDB… → **sửa execution role** (không dùng access key trong code).
- Log của Lambda nằm ở **CloudWatch Logs** (cần quyền trong execution role).
- Lỗi chưa xử lý trong code → invoke **thất bại**, thấy rõ trong CloudWatch Logs.
