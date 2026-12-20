# Bài 136 – S3 Replication (CRR & SRR)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon S3 Replication** có hai loại:
- **CRR – Cross-Region Replication** (sao chép khác Region).
- **SRR – Same-Region Replication** (sao chép cùng Region).

Ý tưởng: có S3 bucket ở một Region và bucket đích ở Region khác (hoặc cùng Region), thiết lập **sao chép bất đồng bộ (asynchronous)** giữa hai bucket.

**Điều kiện & đặc điểm:**
- **Phải bật Versioning** ở **cả bucket nguồn và đích**.
- **CRR**: hai Region **khác nhau**; **SRR**: **cùng** Region.
- Bucket có thể ở **tài khoản AWS khác nhau**.
- Sao chép **bất đồng bộ**, diễn ra **ngầm phía sau**.
- Phải cấp **IAM permissions** đúng cho **dịch vụ S3** để có quyền đọc/ghi các bucket chỉ định.

**Use cases:**
- **CRR**: **tuân thủ (compliance)**, **truy cập độ trễ thấp hơn** (dữ liệu ở Region khác gần user), **sao chép qua tài khoản**.
- **SRR**: **gộp log** từ nhiều S3 bucket, **sao chép trực tiếp (live replication)** giữa tài khoản **production và test**.

---

## 2. Tóm tắt kiến thức

| | **CRR** | **SRR** |
|---|---|---|
| Region | Khác nhau | Giống nhau |
| Use case | Compliance, **low latency**, cross-account, DR | **Gộp log**, **prod → test** |

**Điều kiện chung:** Versioning **bật ở cả 2 bucket** · **IAM role** cho S3 · Async · Có thể **cross-account**

### Mẹo thi SAA
- "Sao chép dữ liệu sang Region khác cho DR/compliance" → **CRR**.
- "Gộp log nhiều bucket cùng Region" / "đồng bộ prod sang test" → **SRR**.
- Replication không chạy → kiểm tra **versioning** và **IAM role**.
