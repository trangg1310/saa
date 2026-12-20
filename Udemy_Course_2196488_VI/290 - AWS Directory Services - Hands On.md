# Bài 290 – AWS Directory Services: Thực hành (tổng quan console)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào console, gõ **Directory Service** để thấy các lựa chọn. Tôi chỉ đi qua ở mức cao vì từng loại khá phức tạp để thiết lập.

Có **bốn lựa chọn**, nhưng cái thứ tư là **Amazon Cognito User Pool** – chuyển hướng sang dịch vụ Cognito, **không tính** là directory service.

- **AWS Managed Microsoft AD**: Active Directory tích hợp với AWS Cloud, có thể có **trust relationship** với directory on-prem. Hai phiên bản: **Standard Edition** (tới **30.000 object**) và **Enterprise Edition** (tới **500.000 object**). Thiết lập mang tính đặc thù AD, không cần cho đề thi.
- **Simple AD**: managed directory **độc lập**, có API **tương thích Active Directory**, nhưng **không kết nối được** với AD on-prem.
- **AD Connector**: **proxy** chuyển hướng yêu cầu directory tới **Microsoft AD có sẵn on-prem**. Hai mức: connector cho tới **500 user**, hoặc tới **5.000 user**.

Nhớ: cái đầu **hỗ trợ MFA**; cái thứ hai **độc lập**; **AD Connector là proxy**.

---

## 2. Phân tích & tóm tắt kiến thức

| Loại | Kích cỡ | Ghi chú |
|---|---|---|
| **AWS Managed Microsoft AD** | Standard ≤ **30.000** object · Enterprise ≤ **500.000** object | Trust với on-prem, MFA |
| **Simple AD** | (Small / Large) | Độc lập, không nối on-prem |
| **AD Connector** | Small ≤ **500** user · Large ≤ **5.000** user | Proxy tới on-prem |
| Cognito User Pool | – | Chỉ là lối tắt sang Cognito |
