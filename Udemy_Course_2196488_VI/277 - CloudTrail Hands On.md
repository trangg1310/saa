# Bài 277 – CloudTrail: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

CloudTrail là dịch vụ **ghi lại mọi API call** hay **hoạt động người dùng** trong account.

Bên trái có **Event history** – lịch sử **90 ngày** của **management events**: mọi API call trong account theo thời gian.

**Thử nghiệm:** vào EC2 console, có một instance demo. **Terminate** instance (chuột phải → Terminate). Kiểm tra xem sự kiện có xuất hiện trong CloudTrail không – đợi khoảng **5 phút**.

Refresh trang → thấy API call **TerminateInstances**: **event source** là EC2, **nơi thực hiện**, **access key** đã dùng, **region**… và xem được **toàn bộ sự kiện** (JSON).

Đó là sức mạnh của CloudTrail: xem mọi sự kiện thực sự xảy ra ngay trong giao diện. Đủ để trả lời câu hỏi trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Thông tin trong một sự kiện CloudTrail

| Trường | Ví dụ |
|---|---|
| `eventName` | **TerminateInstances** |
| `eventSource` | `ec2.amazonaws.com` |
| `userIdentity` | IAM user / role, **access key** |
| `sourceIPAddress` | IP gọi API |
| `awsRegion` | us-east-1 |
| `eventTime` | Thời điểm |
| `requestParameters` | Instance ID… |

### Ghi nhớ
- **Event history** = **90 ngày** management events, **miễn phí**, không cần tạo trail.
- Sự kiện xuất hiện sau **vài phút** (thường ≤ 5–15 phút) – không phải tức thì.
