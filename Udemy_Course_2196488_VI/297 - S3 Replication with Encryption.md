# Bài 297 – S3 Replication với object mã hóa

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **S3 Replication** và quan hệ với **object mã hóa**.

Bật replication từ bucket này sang bucket khác:
- Object **không mã hóa** và object **SSE-S3** được **nhân bản mặc định**.
- Object **SSE-C** (key do khách hàng cung cấp) **cũng nhân bản được**.
- Object **SSE-KMS**: **mặc định không nhân bản**, phải **bật tùy chọn**:
  - Chỉ định **KMS key** để mã hóa object ở **bucket đích**;
  - Điều chỉnh **KMS key policy** cho key đích;
  - Tạo **IAM role** cho phép dịch vụ S3 Replication **giải mã** dữ liệu ở bucket nguồn và **mã hóa lại** ở bucket đích bằng KMS key đích.
- Vì có rất nhiều thao tác mã hóa/giải mã, có thể gặp **lỗi KMS throttling** → cần **xin tăng service quota**.

**Có nên dùng multi-region key với S3 Replication?** Tài liệu nói **dùng được**, nhưng hiện S3 **coi chúng là key độc lập** → object **vẫn bị giải mã rồi mã hóa lại** bằng cùng key, dù là multi-region key.

---

## 2. Phân tích & tóm tắt kiến thức

| Loại mã hóa | Nhân bản mặc định? | Ghi chú |
|---|---|---|
| Không mã hóa | ✅ | – |
| **SSE-S3** | ✅ | – |
| **SSE-C** | ✅ (có thể) | – |
| **SSE-KMS** | ❌ → **phải bật** | Chỉ định **KMS key đích**, sửa **key policy**, **IAM role** (Decrypt nguồn + Encrypt đích) |

### Luồng SSE-KMS
```text
Source bucket (SSE-KMS key A) ─► S3 Replication (IAM role: kms:Decrypt key A, kms:Encrypt key B) ─► Dest bucket (SSE-KMS key B)
```

### 💡 Mẹo thi SAA
- **"Object SSE-KMS không được nhân bản"** → bật **replicate objects encrypted with AWS KMS** + key đích + quyền IAM.
- **KMS throttling** khi replication khối lượng lớn → **tăng KMS quota**.
- Multi-region key **không giúp tránh** decrypt/re-encrypt trong S3 Replication.
