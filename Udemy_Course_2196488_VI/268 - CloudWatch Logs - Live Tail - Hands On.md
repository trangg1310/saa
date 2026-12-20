# Bài 268 – CloudWatch Logs Live Tail: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tính năng rất hay của CloudWatch Logs: **Live Tail**.

1. Tạo log group **demo-log-group**, vào trong và tạo **log stream** **DemoLogStream**.
2. Bấm **Start tailing** (giữ tab log stream mở phía sau). Giao diện **Live Tail** lọc theo log group demo, và log stream (tùy chọn – có thể chỉ định hoặc không). **Apply filter** → chờ các sự kiện log khớp filter. Nghĩa là **khi sự kiện được ghi vào CloudWatch Logs, chúng hiện ngay** trong Live Tail – rất hữu ích để **debug**.
3. Thử: vào DemoLogStream → **Actions → Create log event**, nhập "hello world" → post. Quay lại Live Tail → **sự kiện đã hiện ra**. Nếu log đổ về rất nhanh, tất cả đều hiện ở đây. Xem được thời điểm, group…, và bấm link để tới thẳng log stream chứa sự kiện.

**Giá:** chỉ có **khoảng 1 giờ dùng miễn phí mỗi ngày**. Nhớ **hủy/đóng phiên Live Tail** để không phát sinh chi phí.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | Xem log **real-time** khi chúng được ghi vào |
| Lọc | Log group (bắt buộc), log stream (tùy chọn), filter pattern |
| Dùng cho | **Debug / troubleshoot** nhanh |
| Giá | ~**1 giờ miễn phí/ngày**, sau đó tính theo phút phiên |

### So sánh nhanh
| Công cụ | Thời điểm dữ liệu |
|---|---|
| **Live Tail** | **Real-time** |
| Logs Insights | Lịch sử (query) |
| Subscription Filter | Real-time, gửi tới hệ thống khác |
