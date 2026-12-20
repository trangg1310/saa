# Bài 354 – DMS: Thực hành (tổng quan console)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào **AWS DMS → Get started** – trang tổng quan những gì làm được. Giao diện có thể thay đổi nhưng ý tưởng giữ nguyên. Bên trái có:
- **Discover and assess**: tạo **data collector**, tìm database, phân tích inventory, dùng **recommendations**.
- **Convert or move to managed**: **chuyển đổi schema** bằng **DMS Schema Conversion**, đưa dữ liệu vào AWS và chuyển sang dịch vụ managed.
- **Migrate or replicate data**: chọn **endpoint**, tạo **provisioned instance**, tạo **task** replication. Một số tùy chọn có **Provisioned** hoặc **Serverless**. Không chuyển schema thì có **homogeneous data migration**.

### Endpoints
Dữ liệu đi **từ source tới target** → phải tạo **endpoint cho source và target**.
- **Source endpoint**: nhập identifier, chọn **source engine** (ví dụ **Amazon Aurora MySQL**), nhập thông tin kết nối. Không làm được vì chưa có Aurora, nhưng hiểu ý. Có tùy chọn **test endpoint connection** – xem replication instance có kết nối được nguồn không.
- **Target endpoint**: chọn **target engine** (ví dụ **DynamoDB** → cần **service role access**, endpoint setting…), test kết nối. Bên phải có nhiều thông tin và best practice.

### Replication instance hoặc Serverless
- **Provisioned replication instance**: tạo **server vật lý** – chọn **kích thước** (task lớn → server lớn hơn; có công cụ **ước tính instance class và storage**), **high availability** (Multi-AZ), networking, **subnet group**, **security group**…
- **Serverless**: không cần provision instance.

### Task
**Tasks → Create task**: chọn **source endpoint**, **target endpoint**, **task mode**:
- **Provisioned** → chọn replication instance đã tạo;
- **Serverless** → DMS **tự điều chỉnh compute** cho task – dễ hơn.

**Loại task:**
- **Migrate data once** (chỉ full load);
- **Migrate and replicate**: full load rồi mỗi khi nguồn thay đổi thì replicate – **CDC**;
- **Replicate only**.
Rồi chọn thời gian chạy và các thiết lập logging, kết nối… tùy source/target. Dịch vụ khá đầy đủ; đi sâu mất thời gian, nhưng bạn đã nắm các bước.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước migrate bằng DMS
```text
1. (Tùy chọn) Discover & assess → Fleet Advisor / recommendations
2. (Nếu khác engine) Schema Conversion (DMS SC / SCT)
3. Tạo Source endpoint + Target endpoint → Test connection
4. Chọn compute: Provisioned replication instance (size, Multi-AZ, subnet group, SG) hoặc Serverless
5. Tạo Task: Full load | Full load + CDC | CDC only
6. Theo dõi, cutover
```

### Provisioned vs Serverless

| | **Provisioned** | **Serverless** |
|---|---|---|
| Compute | Tự chọn instance class | **Tự động scale** |
| Quản lý | Nhiều hơn | Ít hơn |
