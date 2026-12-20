# Bài 245 – Amazon QuickSight

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Amazon QuickSight** – dịch vụ **business intelligence (BI)** **serverless**, hỗ trợ **machine learning**. BI nghĩa là bạn tạo **dashboard tương tác**. Dashboard kết nối với **nguồn dữ liệu** của bạn để tạo các biểu đồ đẹp.

### Đặc điểm
- **Nhanh**, **tự động scale**, **nhúng được vào website**, **tính giá theo phiên (per-session)**.
- **Use case:** **business analytics**, **dựng trực quan hóa**, **phân tích ad hoc** trực quan, lấy **insight kinh doanh** từ dữ liệu.
- Kết nối nhiều nguồn: **RDS, Aurora, Athena, Redshift, S3**…
- **SPICE engine** – cần nhớ: engine **tính toán in-memory**, **chỉ hoạt động nếu import dữ liệu trực tiếp vào QuickSight**; **không hoạt động** khi QuickSight kết nối tới database khác.
- Tính năng cấp người dùng: bản **Enterprise** có **Column-Level Security (CLS)** – ẩn một số cột với người dùng không đủ quyền.

### Tích hợp
- **Nguồn AWS**: **RDS**, **Aurora**, **Redshift** (data warehouse), **Athena** (ad hoc query trên S3), **S3** (import dữ liệu), **OpenSearch**, **Timestream** (trực quan hóa time series tối ưu).
- **SaaS bên thứ ba**: ví dụ **Salesforce**, **Jira** (danh sách đầy đủ trên website QuickSight).
- **Database bên thứ ba**: **Teradata**, hoặc database **on-premises** dùng **JDBC**.
- **Import trực tiếp**: **Excel, CSV, JSON, TSV**, định dạng log **ELF/CLF**. Khi import vào QuickSight, dùng được **SPICE** để tính toán in-memory rất nhanh.

Trong đề thường thấy **QuickSight + Athena** hoặc **QuickSight + Redshift**, nhưng các kết hợp khác đều có thể.

### Dashboard, Analysis, Users
- QuickSight có **users** (bản **Standard**) và **groups** (chỉ bản **Enterprise**). Users và groups **chỉ tồn tại trong QuickSight**, **không tương đương IAM user** – IAM user chỉ dùng cho **quản trị**.
- **Dashboard** là **snapshot chỉ đọc** của một **analysis** để chia sẻ; giữ nguyên cấu hình của analysis: **filter, parameter, control, sort**.
- **Analysis** đầy đủ hơn. Có thể **chia sẻ analysis hoặc dashboard** với user/group cụ thể; muốn chia sẻ dashboard phải **publish** trước.
- Người dùng có quyền xem dashboard thì **cũng thấy dữ liệu bên dưới**.

---

## 2. Phân tích & tóm tắt kiến thức

### QuickSight trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Loại | **BI serverless**, dashboard tương tác, ML insights |
| Giá | **Per-session** (reader) |
| **SPICE** | Engine **in-memory**, chỉ khi **import** dữ liệu vào QuickSight |
| Bảo mật | **Column-Level Security** (Enterprise) |
| User/Group | Quản lý **trong QuickSight** (Group chỉ Enterprise), ≠ IAM |
| Chia sẻ | **Publish dashboard** → share với user/group |

### Nguồn dữ liệu

| Nhóm | Ví dụ |
|---|---|
| AWS | RDS, Aurora, **Redshift**, **Athena**, S3, OpenSearch, Timestream |
| SaaS | Salesforce, Jira |
| DB bên thứ ba | Teradata, on-prem (JDBC) |
| Import file (dùng SPICE) | Excel, CSV, JSON, TSV, ELF/CLF |

### Dashboard vs Analysis

| | **Analysis** | **Dashboard** |
|---|---|---|
| Quyền | Chỉnh sửa | **Chỉ đọc** |
| Nội dung | Đầy đủ | Snapshot của analysis (giữ filter, parameter, control, sort) |

> 📝 Ghi chú: Từ cuối 2025, AWS đưa QuickSight vào bộ **Amazon Quick Suite** (tên mới **Amazon Quick Sight**); khái niệm trong đề vẫn như trên.

### 💡 Mẹo thi SAA
- **"Dashboard / BI / visualization"** → **QuickSight** (thường kèm **Athena** hoặc **Redshift**).
- **"Ẩn một số cột với một số người dùng dashboard"** → **Column-Level Security (Enterprise)**.
- **SPICE** chỉ dùng khi **import dữ liệu**.
