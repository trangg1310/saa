# Bài 308 – WAF & Shield: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### WAF – tạo protection pack (luồng mới)
WAF bảo vệ ứng dụng web khỏi lỗ hổng phổ biến, cho nhiều loại tài nguyên: **CloudFront**, **API Gateway**, **ALB**…
1. **Mô tả ứng dụng**: ví dụ chọn "gần như mọi thứ" để có lựa chọn tốt nhất; bảo vệ **API và web**, chỉ API, hay chỉ web → chọn cả hai.
2. **Tài nguyên cần bảo vệ** (xem Info): **CloudFront distribution**, **Amplify app**, **API Gateway**, **AppSync API**, **load balancer** (lọc traffic độc hại trước khi tới server), **Cognito User Pool**, **App Runner**… Account chưa có tài nguyên nào nên **Skip for now**.
3. **Loại tài nguyên Web ACL**: Amplify / CloudFront / CloudFront distribution tenant (**global**), hoặc các dịch vụ còn lại (regional) → chọn loại thứ hai.
4. **Initial protections**:
   - **Recommended**: rate limit cho GET, rate limit cho POST/PUT/DELETE, **Amazon IP reputation list**, **anonymous IP protection**, **managed IP DDoS protection**, **bot control**.
   - Cần **IP allow list/block list** hay **geo restriction** → dùng **Essentials pack** hoặc **tự xây pack**.
   - **Custom rule**: IP-based, **geo-based**, **rate-based**, hoặc tùy biến. Ví dụ geo rule: chọn quốc gia và **Block**.
   - **AWS managed rules**: miễn phí (ví dụ bảo vệ ứng dụng **PHP** khỏi injection và hàm PHP không an toàn) hoặc **trả phí** (**bot control**, **account takeover prevention**, tấn công **Layer 7**) – ví dụ khoảng **$62–63 / 10 triệu request**.
5. Đặt tên **MyWebACL**, tùy chỉnh logging → **Create protection pack**: tính **$5/tháng/Web ACL**. (Không tạo để khỏi tốn tiền.)

### Shield
**Managed DDoS** với giảm thiểu tự động. Hai tier: **Standard** (đã bao gồm) và **Advanced** – subscribe sẽ trả khoảng **$3.000/tháng** – bảo vệ hạ tầng toàn cầu. Không làm.

### Firewall Manager
**Quản lý bảo mật tập trung**: một **admin account** với **Firewall Manager policy** áp cho mọi account và ứng dụng – khoảng **$100/tháng/policy**. Chỉ cần biết ở mức cao.

**Tóm lại:** **WAF** bảo vệ **từng ứng dụng**; **Shield** bảo vệ account khỏi **DDoS**; **Firewall Manager** quản lý **policy bảo mật** (tường lửa…) **trên mọi account**.

---

## 2. Phân tích & tóm tắt kiến thức

### Chi phí tham khảo

| Dịch vụ | Giá |
|---|---|
| WAF Web ACL | **$5/tháng/Web ACL** (+ $1/rule/tháng + phí request) |
| WAF managed rule trả phí (vd Bot Control) | ~$62–63 / 10 triệu request (tùy gói) |
| Shield Advanced | **~$3.000/tháng** |
| Firewall Manager | **~$100/tháng/policy/region** |

### Các loại rule WAF

| Loại | Ví dụ |
|---|---|
| **IP-based** | Allow/Block list |
| **Geo-based** | Chặn quốc gia |
| **Rate-based** | Giới hạn request theo IP |
| **AWS Managed (free)** | Core rule set, SQLi, PHP, Linux, IP reputation, anonymous IP |
| **AWS Managed (paid)** | **Bot Control**, **Account Takeover Prevention**, Fraud Control |
