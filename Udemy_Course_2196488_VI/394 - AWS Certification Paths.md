# Bài 394 – Lộ trình chứng chỉ AWS

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chúc mừng, bạn sắp thi một chứng chỉ AWS – nhưng hành trình còn dài. AWS có các cấp: **Foundational**, **Associate**, **Professional**, **Specialty**. Tùy vai trò, AWS khuyến nghị các lộ trình khác nhau (tài liệu có link ở góc dưới bên phải).

### Kiến trúc
- **Solutions Architect** (thiết kế, phát triển, quản lý hạ tầng và tài sản cloud): **Cloud Practitioner** (không bắt buộc nếu đã biết cloud và IT, nhưng vẫn nên) → **AI Practitioner** nếu muốn tận dụng AI → **Solutions Architect Associate** → **Solutions Architect Professional**. Đi sâu: **Security Specialty**.
- **Application Architect** (giao diện, middleware, hạ tầng…): như trên + **Developer Associate** → **DevOps Engineer Professional**; đi sâu: **Solutions Architect Professional**.

### Vận hành
- **Systems Administrator** (cài đặt, nâng cấp, bảo trì thành phần và phần mềm, tích hợp tự động hóa): **Cloud Practitioner** → **SysOps Administrator Associate**; đi sâu: **DevOps Engineer Professional**.
- **Cloud Engineer** (triển khai và vận hành hạ tầng mạng/compute, hệ thống bảo mật): **Cloud Practitioner** → **SysOps Administrator** → **Security Specialty**; đi sâu: **DevOps Engineer Professional**, **Advanced Networking Specialty**.

### DevOps
- **Test Engineer** (đưa best practice kiểm thử/chất lượng vào toàn vòng đời): **Cloud Practitioner** → **Developer** → **DevOps Engineer**.
- **Cloud DevOps Engineer** (thiết kế, triển khai, vận hành môi trường hybrid toàn cầu quy mô lớn, CI/CD tự động): **Cloud Practitioner** → **Developer Associate** → (tùy chọn) **SysOps** → **Machine Learning Engineer Associate** nếu làm ML; đi sâu: **DevOps Engineer Professional**.
- **DevSecOps Engineer** (tăng tốc áp dụng cloud với CI/CD nhanh và ổn định): **Cloud Practitioner** → **SysOps Associate** → **ML Engineer Associate** nếu làm AI/ML → **DevOps Engineer** → **Security Specialty**.

### Bảo mật
- **Cloud Security Engineer** (thiết kế kiến trúc bảo mật, theo dõi hiệu quả hệ thống bảo mật): **Cloud Practitioner** → **AI Practitioner** nếu làm AI/ML → **SysOps Administrator** → **Security Specialty**; đi sâu: **DevOps Engineer Professional**, **Advanced Networking Specialty**.
- **Cloud Security Architect** (thiết kế giải pháp cloud doanh nghiệp, áp dụng governance để giảm rủi ro): **Cloud Practitioner** → **AI Practitioner** → **Solutions Architect Associate** → **Security Specialty**; đi sâu: **Solutions Architect Professional**.

### Phát triển & mạng
- **Software Development Engineer**: **Cloud Practitioner** → **AI Practitioner** → **Developer Associate** → **DevOps Engineer**.
- **Network Engineer** (thiết kế LAN, WAN): **Cloud Practitioner** → **Solutions Architect Associate** → **Advanced Networking Specialty**; đi sâu: **Security Specialty**.

### Dữ liệu
- **Cloud Data Engineer** (tự động thu thập, xử lý dữ liệu có cấu trúc/bán cấu trúc, giám sát pipeline): **Cloud Practitioner** → **Solutions Architect Associate** → **Data Engineer Associate**; đi sâu: **Security Specialty**; làm AI/ML: **ML Engineer Associate**.

### AI / Machine Learning
- **Machine Learning Engineer** (nghiên cứu, xây dựng hệ thống AI, mô hình dự đoán): **Cloud Practitioner** → **AI Practitioner** → **Solutions Architect Associate** → **ML Engineer Associate**; đi sâu: **Data Engineer Associate**, **Machine Learning Specialty**.
- **Prompt Engineer** (thiết kế, kiểm thử, tinh chỉnh prompt cho mô hình ngôn ngữ): **Cloud Practitioner** → **AI Practitioner** (rất quan trọng) → **ML Engineer Associate**; đi sâu: **ML Specialty**.
- **MLOps Engineer** (vận hành nền tảng và hạ tầng): **Cloud Practitioner** → **AI Practitioner** → **Solutions Architect Associate** → **ML Engineer Associate**; đi sâu: **Data Engineer**, **DevOps Engineer**.
- **Data Scientist** (phát triển, duy trì, huấn luyện và tinh chỉnh mô hình AI/ML): **Cloud Practitioner** → **AI Practitioner** → **Solutions Architect Associate** → **ML Engineer Associate** → **ML Specialty**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các chứng chỉ AWS (theo cấp)

| Cấp | Chứng chỉ |
|---|---|
| **Foundational** | Cloud Practitioner (CLF), **AI Practitioner (AIF)** |
| **Associate** | **Solutions Architect (SAA)**, Developer (DVA), SysOps/CloudOps Engineer (SOA), Data Engineer (DEA), Machine Learning Engineer (MLA) |
| **Professional** | Solutions Architect Pro (SAP), DevOps Engineer Pro (DOP), **Generative AI Developer Pro** |
| **Specialty** | Security (SCS), Advanced Networking (ANS) |

### Lộ trình gợi ý sau SAA

| Hướng đi | Tiếp theo |
|---|---|
| **Kiến trúc sư** | **SAP** (Solutions Architect Professional) |
| **Bảo mật** | **Security Specialty** |
| **Mạng** | **Advanced Networking Specialty** |
| **DevOps** | Developer / SysOps Associate → **DevOps Pro** |
| **Dữ liệu** | **Data Engineer Associate** |
| **AI/ML** | AI Practitioner → **ML Engineer Associate** |

**Mẹo tiết kiệm:** ngay sau khi đỗ SAA, dùng **voucher 50%** (bài 391) cho **Developer** hoặc **SysOps/CloudOps Associate** – nội dung trùng khoảng 60–70% với SAA.

> 📝 Ghi chú: Danh mục chứng chỉ AWS thay đổi thường xuyên. **Data Analytics Specialty** và **Database Specialty** đã ngừng (2024); **Machine Learning Specialty** đã ngừng năm 2026; **SysOps Administrator Associate** được đổi thành **CloudOps Engineer Associate**; AWS bổ sung **Generative AI Developer Professional**. Hãy kiểm tra trang AWS Certification để có danh sách mới nhất.
