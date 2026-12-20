# Bài 109 – Routing Policy: Weighted

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Weighted routing policy** cho phép **kiểm soát tỉ lệ phần trăm request** đi tới từng tài nguyên nhờ **trọng số (weight)**.

Ví dụ: Route 53 với 3 EC2 được gán trọng số **70, 20, 10**. Trong ví dụ tổng là 100 nhưng thực tế **không bắt buộc**. Nghĩa là **70%** câu trả lời DNS trỏ tới EC2 thứ nhất, **20%** tới EC2 thứ hai, **10%** tới EC2 thứ ba.

- Gán cho mỗi record một **trọng số tương đối**.
- Tỉ lệ traffic tới mỗi record = **trọng số của record / tổng trọng số mọi record**.
- Trọng số **không cần cộng lại bằng 100**.
- Các DNS record phải có **cùng tên và cùng loại**.
- **Kết hợp được với health check**.

**Use cases:**
- **Cân bằng tải** giữa các Region.
- **Thử nghiệm phiên bản ứng dụng mới** bằng cách gửi một phần nhỏ traffic tới nó.
- Gán **weight = 0** → **ngừng gửi traffic** tới tài nguyên đó → có thể dịch chuyển trọng số dần theo thời gian.
- Nếu **mọi record có weight = 0** → mọi record được trả về **với trọng số bằng nhau**.

### Demo
Tạo record **`weighted.stephanetheteacher.com`**, loại A, routing policy **Weighted**:
1. Giá trị IP **ap-southeast-1**, **weight = 10**, **TTL = 3 giây** (chỉ để demo, thực tế không dùng TTL thấp vậy). Có thể gắn health check (chưa dùng). **Record ID** = `southeast` – định danh record trong tập weighted.
2. **Add another record**: cùng tên, Weighted, IP **us-east-1**, **weight = 70**, record ID `US East`, TTL 3s.
3. Thêm record: cùng tên, Weighted, IP **eu-central-1**, **weight = 20**, record ID `EU`, TTL 3s.
→ Create.

Bảng hiển thị **3 record** – khác với Simple (1 record nhiều giá trị): ở đây **3 record, mỗi record một giá trị**, trọng số 10, 20, 70.

Truy cập `weighted.stephanetheteacher.com` → lần đầu tới **us-east-1a** (hợp lý vì 70%). Refresh mỗi 3 giây → thỉnh thoảng sẽ tới Region khác. `dig` nhiều lần → phần lớn vẫn IP us-east-1, rồi có lần trả về IP khác (`3.70.14…` – ứng với weight 20). Trên trình duyệt cũng có lúc được chuyển tới **eu-central-1c**.

→ Weighted chuyển **phần lớn** truy vấn tới record trọng số cao nhất, nhưng thỉnh thoảng trả về record khác.

---

## 2. Tóm tắt kiến thức

**Công thức:** `% traffic của record = weight(record) / Σ weight(tất cả record)`

| Đặc điểm | Chi tiết |
|---|---|
| Record | **Nhiều record cùng tên & type**, mỗi record 1 giá trị + **Record ID** |
| Trọng số | Tương đối, không cần tổng = 100 |
| Weight = 0 | Ngừng gửi traffic tới record đó |
| Tất cả = 0 | Chia đều |
| Health check | ✅ |

### Use cases (đề thi)
- **Canary / A-B testing** – gửi % nhỏ traffic tới phiên bản mới.
- **Chuyển dịch traffic dần (blue/green)** giữa các môi trường/Region.
- Cân bằng tải đơn giản giữa nhiều Region.
