# Bài 223 – API Gateway: Thực hành cơ bản

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Mở **API Gateway console**. Có các loại API: **HTTP API**, **WebSocket API**, **REST API** (public hoặc private). Ta chỉ làm **REST API**. Dùng console mới (sắp thành mặc định). Chọn **REST API → Build**.

### Tạo API
Lựa chọn: **New API**, **Import** từ file OpenAPI, **Clone** API có sẵn, hoặc **Example API**. Chọn **New API**, tên **MyFirstAPI**.

**API endpoint type**: **Regional** (triển khai ở một region), **Edge-optimized** (triển khai tại edge ở nhiều nơi, nhưng API vẫn sống ở một region), **Private** (không expose ra web). Chọn **Regional**. Create API.

### Tạo method GET trên root (/)
**Create method** → method type **GET**. **Integration type** – 5 lựa chọn: **Lambda function, HTTP, Mock, AWS service, VPC link**. (Với AWS service: chọn region và dịch vụ để expose dịch vụ AWS thành API.) Ta dùng **Lambda function** – nhưng cần tạo function trước.

**Tạo Lambda:** tên **api-gateway-route-gets**, runtime **Python 3.11**. Code (`lambda-code.py`): function đơn giản trả về **body = "Hello from Lambda!"**, **statusCode 200**, **header Content-Type: application/json** để trình duyệt biết là JSON. Dán code, **Deploy**, tạo test event **DemoTest**, Test → "Hello from Lambda" với 200.

**Gắn Lambda vào API Gateway:** copy **function ARN**, dán vào method. Bật **Lambda proxy integration** để thấy toàn bộ request được truyền cho Lambda và response từ Lambda.

**Timeout:** dù Lambda có thể chạy tới 5 hay 15 phút, **API Gateway có timeout giới hạn, mặc định 29 giây**. Có thể đặt **ít hơn** 29 giây, nhưng mặc định là 29 giây bất kể Lambda chạy bao lâu.

**Create method** → API Gateway **tự động được cấp quyền gọi Lambda**. Kiểm tra: Lambda → **Configuration → Permissions → Resource-based policy statements → View policy**: API Gateway được phép invoke Lambda nếu **source** là API này, route GET. Đây là phần diễn ra phía sau để bảo mật.

### Xem luồng & test
Luồng của method: **Method request → Integration request** (Lambda, proxy bật) → **Integration response** (proxy – API Gateway diễn giải những gì Lambda trả về) → **Method response** (application/json).

**Test** (không query string/header) → response body "Hello from Lambda", **status 200** (lấy từ code), **Content-Type JSON** (từ header trong code). Có cả **execution log** của API Gateway – rất tốt để debug.

### Xem event mà Lambda nhận
Thêm `print(event)` vào code, deploy, test lại từ API Gateway. Vào **Monitor → CloudWatch Logs**, log stream mới nhất: thấy event nhận từ API Gateway – **resource** `/`, **path** `/`, **httpMethod** GET, **headers**, **queryStringParameters**… Lambda dùng thông tin này để tạo response gửi lại API Gateway.

### Thêm resource /houses
**Create resource** tên **houses** → `/houses`. Tạo method **GET**, Lambda proxy integration. Tạo Lambda mới (tên tương tự, cho houses), Python, cùng code nhưng message **"Hello from my pretty house!"**. Deploy, dán ARN, create method. Test → **200 "Hello from my pretty house"**.

Giờ có **GET /** và **GET /houses** gọi **hai Lambda khác nhau**.

### Deploy API
Muốn truy cập từ trình duyệt chứ không chỉ test trong UI: **Deploy API** → **New stage** tên **dev** → Deploy. Có **Invoke URL**. Dán vào trình duyệt:
- `/dev` → "Hello from Lambda";
- `/dev/houses` → "Hello from my pretty house";
- `/dev/wrong` → lỗi **"Missing Authentication Token"**.

Đã deploy API lên API Gateway, với hai Lambda trả lời phía sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Các loại API trong API Gateway

| Loại | Dùng khi |
|---|---|
| **REST API** | Đầy đủ tính năng (API key, usage plan, cache, transform…) |
| **HTTP API** | Đơn giản hơn, **rẻ hơn**, độ trễ thấp hơn |
| **WebSocket API** | Kết nối 2 chiều real-time (chat, game…) |

### Integration types

| Type | Ý nghĩa |
|---|---|
| **Lambda function** | Gọi Lambda (proxy hoặc non-proxy) |
| **HTTP** | Chuyển tiếp tới HTTP endpoint |
| **Mock** | Trả response giả, không có backend |
| **AWS service** | Gọi API của dịch vụ AWS (SQS, Kinesis, Step Functions…) |
| **VPC link** | Tới tài nguyên private trong VPC (qua NLB/ALB) |

### Code Lambda trả về (proxy integration)
```python
import json

def lambda_handler(event, context):
    print(event)  # xem request API Gateway gửi tới
    return {
        "statusCode": 200,
        "body": json.dumps("Hello from Lambda!"),
        "headers": {"Content-Type": "application/json"}
    }
```

### Cấu trúc API trong lab
```text
MyFirstAPI (Regional)  ── stage: dev
 ├─ GET /        → Lambda api-gateway-route-gets   → "Hello from Lambda!"
 └─ GET /houses  → Lambda (houses)                  → "Hello from my pretty house!"
 URL: https://<api-id>.execute-api.<region>.amazonaws.com/dev/houses
```

### Những điểm cần nhớ

| Điểm | Chi tiết |
|---|---|
| **Timeout tích hợp** | Mặc định & tối đa **29 giây** (dù Lambda chạy tới 15 phút) |
| Quyền gọi Lambda | API Gateway tự thêm **resource-based policy** vào Lambda |
| Phải **Deploy** vào **stage** | Mới có Invoke URL |
| Route không tồn tại | Lỗi **"Missing Authentication Token"** (403) |

> 📝 Ghi chú: Từ 2024, REST API **Regional/Private** có thể **xin tăng** timeout tích hợp vượt 29 giây qua Service Quotas (đổi lại giảm throttle quota). Trong đề SAA, nhớ **29 giây**.

### 💡 Mẹo thi SAA
- **"Xử lý lâu hơn 29 giây sau API Gateway"** → chuyển sang **bất đồng bộ** (API Gateway → SQS / Step Functions, trả về ngay, client poll kết quả).
- Lambda chạy lâu nhưng API Gateway vẫn timeout ở **29 s**.
