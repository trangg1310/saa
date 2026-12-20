# Bài 137 – Ghi chú về S3 Replication

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một vài lưu ý về S3 Replication:

- Sau khi bật Replication, **chỉ object MỚI** được sao chép.
- Muốn sao chép **object đã có sẵn** → dùng **S3 Batch Replication**: sao chép **object có sẵn** và **object sao chép thất bại**.
- **Thao tác xóa**:
  - Có thể **sao chép delete marker** từ bucket nguồn sang đích – **thiết lập tùy chọn**.
  - **Xóa kèm version ID** (xóa vĩnh viễn) **không được sao chép** – để tránh **xóa độc hại** lan từ bucket này sang bucket khác.
- **Không có chuỗi sao chép (no chaining)**: nếu bucket 1 sao chép sang bucket 2, và bucket 2 sao chép sang bucket 3, thì object của bucket 1 **không** được sao chép sang bucket 3.

---

## 2. Tóm tắt kiến thức

| Tình huống | Hành vi |
|---|---|
| Object mới sau khi bật | ✅ Được sao chép |
| Object có sẵn / sao chép lỗi | Dùng **S3 Batch Replication** |
| Delete marker | **Tùy chọn** sao chép |
| Xóa kèm **version ID** | ❌ **Không** sao chép (chống xóa độc hại) |
| Chaining (1→2→3) | ❌ Không – object bucket 1 không tới bucket 3 |

### Mẹo thi SAA
- "Bật replication rồi nhưng object cũ không sang" → **S3 Batch Replication**.
- "Xóa vĩnh viễn ở nguồn có xóa ở đích không?" → **Không**.
