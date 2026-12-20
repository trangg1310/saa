# Bài 284 – Organizations: Tag Policies

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một loại policy khác trong organization: **Tag Policy**. Ý tưởng là **chuẩn hóa tag** trên tài nguyên trong một AWS organization.

- Dùng để đảm bảo **tagging nhất quán**, **audit tài nguyên có tag**, duy trì **phân loại tài nguyên** đúng…
- Định nghĩa **tag key** và **giá trị được phép**, rồi gán trực tiếp cho tài nguyên hoặc **ràng buộc cách gán** trên mọi account → duy trì nhất quán.
- Kết hợp rất tốt với **cost allocation tags** và **attribute-based access control (ABAC)**: giữ tag nhất quán giữa các account → **tính chi phí theo tag** và **kiểm soát truy cập theo tag**.
- Có thể **ngăn các thao tác tag không tuân thủ** trên dịch vụ và tài nguyên chỉ định, nhưng **không ảnh hưởng tài nguyên không có tag**.
- Tạo **danh sách / báo cáo** mọi tài nguyên có tag, không có tag, hoặc không tuân thủ.
- Muốn theo dõi tag không tuân thủ → dùng **EventBridge**.

Nếu đề hỏi **duy trì tag nhất quán giữa các account** → nghĩ **Tag Policies trong AWS Organizations**.

---

## 2. Phân tích & tóm tắt kiến thức

### Ví dụ tag policy
```json
{
  "tags": {
    "CostCenter": {
      "tag_key": { "@@assign": "CostCenter" },
      "tag_value": { "@@assign": ["100", "200", "300"] },
      "enforced_for": { "@@assign": ["ec2:instance", "s3:bucket"] }
    }
  }
}
```

### Tag policy trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Mục đích | **Chuẩn hóa tag** toàn org (key, giá trị cho phép) |
| Enforcement | Ngăn thao tác tag **không tuân thủ** (dịch vụ chỉ định); **không tác động tài nguyên không có tag** |
| Báo cáo | Tài nguyên tuân thủ / không tuân thủ |
| Theo dõi | **EventBridge** |
| Kết hợp | **Cost allocation tags**, **ABAC** |

### 💡 Mẹo thi SAA
- **"Tag nhất quán trên nhiều account"** → **Tag Policies**.
- Tag policy **không bắt buộc phải có tag** – muốn bắt buộc gắn tag khi tạo tài nguyên → **SCP với condition `aws:RequestTag`**.
