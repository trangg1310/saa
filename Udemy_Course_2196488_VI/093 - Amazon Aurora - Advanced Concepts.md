# Bài 093 – Aurora: Các khái niệm nâng cao

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### 1. Replica Auto Scaling
Client với 3 Aurora instance: một ghi qua **writer endpoint**, hai đọc qua **reader endpoint**. Khi có **rất nhiều request đọc**, CPU các instance tăng. Thiết lập **replica auto scaling** → **thêm Aurora replica**, **reader endpoint tự mở rộng** để bao gồm replica mới → replica mới nhận traffic, đọc được phân phối đều hơn → CPU tổng giảm.

### 2. Custom Endpoints
Cùng setup nhưng có **hai loại replica**: **db.r3.large** và **db.r5.2xlarge** – một số replica mạnh hơn.
- Định nghĩa **một tập con** Aurora instance làm **custom endpoint** – vd. trên **2 instance lớn hơn**.
- Lý do: các instance đó mạnh hơn → tốt hơn để chạy **truy vấn phân tích (analytical queries)**.
- Khi đã định nghĩa custom endpoint, thường **không dùng reader endpoint nữa** (nó không biến mất nhưng không dùng).
- Thực tế: tạo **nhiều custom endpoint** cho nhiều loại workload khác nhau → mỗi loại truy vấn chỉ tới một tập con replica.

### 3. Aurora Serverless
- **Tự động khởi tạo** database và **auto scaling theo mức sử dụng thực tế**.
- Phù hợp workload **không thường xuyên, gián đoạn, khó đoán (infrequent, intermittent, unpredictable)**.
- **Không cần lập kế hoạch dung lượng**.
- **Trả tiền theo giây** cho mỗi Aurora instance được tạo → có thể **tiết kiệm hơn nhiều**.
- Cơ chế: client nói chuyện với **proxy fleet do Aurora quản lý**; phía sau, nhiều Aurora instance được tạo theo workload theo kiểu serverless.

### 4. Global Aurora
- **Aurora Cross-Region Read Replicas**: hữu ích cho **disaster recovery**, dễ thiết lập.
- **Aurora Global Database** (**cách được khuyến nghị** hiện nay):
  - **1 Region chính (primary)** – nơi đọc/ghi.
  - Tới **10 Region phụ (secondary) chỉ đọc**, **độ trễ replication < 1 giây**.
  - Tới **16 read replica mỗi Region phụ**.
  - Giúp **giảm độ trễ đọc** trên toàn cầu, và hỗ trợ khi mất database ở một Region.
  - **Promote Region khác** để DR có **RTO < 1 phút** (khôi phục sang Region khác dưới 1 phút).
- 🔑 Câu cần để ý trong đề: "**trung bình mất dưới 1 giây để sao chép dữ liệu qua Region**" → gợi ý dùng **Aurora Global Database**.
- Ví dụ: **us-east-1** là primary (ứng dụng đọc/ghi), **eu-west-1** là secondary (ứng dụng chỉ đọc). us-east-1 hỏng → **failover** sang eu-west-1 bằng cách **promote** thành cluster đọc/ghi.

### 5. Aurora Machine Learning
- Đưa **dự đoán dựa trên ML** vào ứng dụng **qua giao diện SQL**.
- Tích hợp đơn giản, tối ưu, an toàn giữa Aurora và dịch vụ ML của AWS:
  - **Amazon SageMaker** – dùng bất kỳ mô hình ML nào.
  - **Amazon Comprehend** – **phân tích cảm xúc (sentiment analysis)**.
- **Không cần kinh nghiệm ML**.
- Use case: **phát hiện gian lận (fraud detection)**, **nhắm mục tiêu quảng cáo**, **phân tích cảm xúc**, **gợi ý sản phẩm**.
- Kiến trúc: ứng dụng chạy SQL đơn giản (vd. "sản phẩm gợi ý là gì?") → Aurora gửi dữ liệu (hồ sơ user, lịch sử mua hàng…) tới dịch vụ ML → ML trả dự đoán (vd. "áo đỏ và quần xanh") → Aurora trả kết quả cho ứng dụng như kết quả truy vấn SQL.

### 6. Babelfish for Aurora PostgreSQL
- Cho phép **Aurora PostgreSQL hiểu các lệnh dành cho Microsoft SQL Server** – ngôn ngữ **T-SQL**.
- Hiện tại: ứng dụng dùng **SQL Server**, với **SQL Server client driver**, gửi lệnh **T-SQL**.
- Muốn chuyển lên cloud sang **Aurora PostgreSQL** → bình thường phải đổi sang **PostgreSQL driver** và ngôn ngữ khác (**PL/pgSQL** – không cần nhớ tên).
- Với **Babelfish** bật trên Aurora PostgreSQL: ứng dụng vẫn giao tiếp bằng **T-SQL** qua Babelfish → **gần như không phải sửa code**, **cùng driver**.
- Việc **di chuyển dữ liệu** dùng **AWS SCT** và **DMS** (học sau), còn Babelfish lo **dịch truy vấn T-SQL** sang Aurora PostgreSQL.

---

## 2. Tóm tắt kiến thức

| Tính năng | Ý chính | Từ khóa đề thi |
|---|---|---|
| **Replica Auto Scaling** | Thêm/bớt replica, reader endpoint tự mở rộng | Tải đọc tăng |
| **Custom Endpoints** | Nhóm replica (vd. instance lớn) cho workload riêng | Analytics trên replica mạnh |
| **Aurora Serverless** | Tự scale, trả theo giây | Infrequent, intermittent, unpredictable |
| **Global Database** | 1 primary + **10** secondary, **16** replica/secondary, lag **< 1s**, RTO **< 1 phút** | "replicate across regions < 1 second" |
| **Aurora ML** | SQL → **SageMaker / Comprehend** | Fraud, recommendation, sentiment |
| **Babelfish** | Aurora PostgreSQL hiểu **T-SQL** | Migrate SQL Server, ít sửa code |

### Mẹo thi SAA
- DR toàn cầu, độ trễ đọc thấp khắp thế giới → **Aurora Global Database**.
- Workload thất thường, không muốn capacity planning → **Aurora Serverless**.
- Chuyển ứng dụng SQL Server sang Aurora mà không viết lại → **Babelfish**.
