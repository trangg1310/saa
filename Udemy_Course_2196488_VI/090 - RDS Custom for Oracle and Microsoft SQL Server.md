# Bài 090 – RDS Custom cho Oracle và Microsoft SQL Server

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Với RDS thông thường, ta **không truy cập được hệ điều hành** bên dưới hay tùy biến, nhưng với **RDS Custom** thì **được**.

**RDS Custom** dành cho **hai loại database**: **Oracle** và **Microsoft SQL Server**. Nhờ RDS Custom, ta có quyền truy cập **hệ điều hành** và **tùy biến database**.

- Vẫn có mọi lợi ích của RDS: **tự động thiết lập, vận hành, mở rộng** database trên AWS.
- Phần "Custom": có quyền truy cập **database và OS bên dưới**:
  - **Cấu hình các thiết lập nội bộ**,
  - **Cài bản vá (patches)**,
  - **Bật các tính năng native**,
  - **Truy cập EC2 instance** bên dưới RDS bằng **SSH** hoặc **SSM Session Manager**.

**Khuyến nghị:**
- Khi tùy biến, nên **tắt Automation mode** để RDS **không** thực hiện tự động hóa, bảo trì, scaling… trong lúc bạn tùy biến.
- Vì có thể **làm hỏng** mọi thứ khi truy cập EC2 bên dưới, nên **chụp DB snapshot trước**, nếu không sẽ **không khôi phục** được.

### Tóm lại: RDS vs RDS Custom
- **RDS**: quản lý **toàn bộ database và hệ điều hành** – AWS lo hết, bạn không phải làm gì.
- **RDS Custom**: **chỉ cho Oracle và Microsoft SQL Server**, bạn có **toàn quyền admin** với OS và database.

---

## 2. Tóm tắt kiến thức

| | **RDS** | **RDS Custom** |
|---|---|---|
| Engine | Mọi engine RDS | **Chỉ Oracle & SQL Server** |
| Truy cập OS | ❌ | ✅ (**SSH / SSM Session Manager**) |
| Tùy biến | Hạn chế (parameter group) | Cài patch, cấu hình nội bộ, tính năng native |
| Quản lý | AWS quản lý toàn bộ | AWS tự động hóa + bạn có full admin |

### Best practice khi dùng RDS Custom
1. **Pause automation mode** trước khi tùy biến.
2. **Chụp DB snapshot** trước để có thể khôi phục.

### Mẹo thi SAA
- "Oracle/SQL Server cần truy cập OS, cài agent/patch tùy chỉnh, nhưng vẫn muốn managed" → **RDS Custom**.
- Engine khác (MySQL, PostgreSQL…) cần truy cập OS → tự cài trên **EC2**.
