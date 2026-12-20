# Bài 380 – AWS Amplify

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**AWS Amplify** là dịch vụ phức tạp, nhưng cốt lõi hãy nghĩ nó là **công cụ phát triển ứng dụng web và mobile**. Amplify **tích hợp nhiều thành phần AWS vào một nơi** để xây ứng dụng web và mobile.

### Quy trình của developer
1. **Tạo backend**: dùng **Amplify CLI** tạo **Amplify Backend**. Backend bên trong dùng nhiều tài nguyên AWS quen thuộc:
   - **S3** – lưu dữ liệu;
   - **Cognito** – định danh;
   - **AppSync** và **API Gateway** – API;
   - **SageMaker** – machine learning;
   - **Lex** – xử lý văn bản/hội thoại;
   - **Lambda** – function;
   - **DynamoDB** – dữ liệu…

   → **Một nơi** để cấu hình **authentication, storage, API (REST hoặc GraphQL), CI/CD, PubSub, analytics, dự đoán AI/ML, monitoring**…
2. **Kết nối code**: từ **GitHub, CodeCommit, Bitbucket, GitLab**, hoặc upload trực tiếp.
3. Thêm **Amplify Frontend Libraries** để kết nối với Amplify Backend – có thư viện cho **web**, **mobile**, và nhiều framework.
4. **Triển khai** bằng **Amplify Console** lên Amplify và **CloudFront** để web/mobile app sẵn sàng.

Hãy nghĩ **Amplify như Elastic Beanstalk cho ứng dụng web và mobile** – **one-stop shop** cho developer.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Amplify Backend (CLI / Gen 2 code-first)
 ├─ Auth: Cognito         ├─ API: AppSync (GraphQL) / API Gateway (REST)
 ├─ Storage: S3           ├─ Data: DynamoDB        ├─ Functions: Lambda
 └─ Predictions: AI/ML    └─ Analytics, PubSub
Amplify Frontend Libraries (React, Vue, Angular, iOS, Android, Flutter, React Native...)
Amplify Hosting: Git (GitHub/GitLab/Bitbucket) ─► CI/CD ─► CloudFront
```

### So sánh "dịch vụ triển khai trọn gói"

| | **Elastic Beanstalk** | **Amplify** |
|---|---|---|
| Dành cho | App server-side (Java, .NET, Node, Python…) trên EC2 | **Web & mobile** full-stack |
| Backend | EC2, ELB, ASG, RDS | **Cognito, AppSync, DynamoDB, S3, Lambda** |
| Frontend hosting | – | ✅ CloudFront + CI/CD |

### 💡 Mẹo thi SAA
- **"Developer muốn nhanh chóng xây web/mobile app với auth, storage, API, hosting tích hợp"** → **AWS Amplify**.

> 📝 Ghi chú: **AWS CodeCommit** đã ngừng nhận khách hàng mới (07/2024). Amplify hiện có **Amplify Gen 2** – backend định nghĩa bằng **TypeScript** (code-first) thay cho Amplify CLI.
