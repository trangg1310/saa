# Bài 214 – Lambda Concurrency: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem nhanh các thiết lập **concurrency** trong Lambda function. Vào **Configuration**, bên trái có tab **Concurrency**.

### Reserved concurrency
Hiện function dùng **unreserved account concurrency** mỗi khi chạy. Account có **1.000 unreserved account concurrency**, **dùng chung cho mọi Lambda function** trong account.

Có thể **Edit**: "function này chắc cần concurrency **20**" → **reserve**. Lưu lại: function có **20 reserved concurrency**, còn account còn **980 unreserved** cho tất cả function khác.

### Thử throttle
Để test, đặt **reserved concurrency = 0** → function **luôn bị throttle** – use case tốt để thử. Bấm **Test** → lỗi: *"Calling the Invoke API action failed... Rate exceeded"*. Đây là thông báo lỗi bạn sẽ nhận khi vượt reserved concurrency. Đặt 0 giúp bạn kiểm tra cách ứng dụng xử lý trường hợp này.

Sửa lại: quay về **Use unreserved account concurrency** hoặc reserve một số cụ thể. Test lại → chạy thành công, có kết quả ngay.

### Provisioned concurrency
Cũng có thể **provision concurrency** để **loại bỏ cold start** – lúc ứng dụng khởi động lần đầu mất thời gian khởi tạo. Ta muốn giữ một **"warm pool"** function sẵn sàng.

Đó là **Provisioned concurrency configurations** → **Add configuration**. Có thể đặt cho một **alias** hoặc một **version** (sẽ học về alias và version sau). Hiện chưa có alias. Với version, **không áp dụng được cho `$LATEST`** – phải **publish một version**. Giờ chỉ muốn cho bạn thấy chỗ cài đặt.

Ví dụ provisioned concurrency = **5** sẽ **phát sinh chi phí** – hãy đặt con số hợp lý, **không miễn phí**. (Hiện ta không lưu được vì chưa có version.)

---

## 2. Phân tích & tóm tắt kiến thức

### Phép tính concurrency trong account
```text
Account concurrency = 1.000
Function A reserved = 20
→ Unreserved còn lại = 980 (cho mọi function khác)
```
> 📝 AWS luôn giữ tối thiểu **100 unreserved** cho các function không đặt reserved, nên không thể reserve hết 1.000.

### Các thiết lập trong tab Concurrency

| Thiết lập | Giá trị đặc biệt | Ý nghĩa |
|---|---|---|
| Reserved concurrency | **0** | Function **luôn bị throttle** (= "tắt" function) |
| Reserved concurrency | N | Tối đa N lần chạy đồng thời, và luôn được dành sẵn N |
| Provisioned concurrency | N trên **version/alias** | N môi trường đã khởi tạo sẵn, **có phí** |

### 💡 Mẹo thi SAA
- **Đặt reserved concurrency = 0** là cách nhanh để **ngừng mọi lần invoke** của một function.
- **Provisioned concurrency** chỉ áp dụng cho **published version hoặc alias**, không cho `$LATEST`.
