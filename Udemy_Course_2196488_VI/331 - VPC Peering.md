# Bài 331 – VPC Peering

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **VPC Peering**. Ý tưởng: ta có các VPC ở **region khác nhau, account khác nhau**, và muốn **kết nối chúng qua mạng AWS** để chúng **hoạt động như cùng một mạng**. Có thể là VPC ở region khác, account khác, hay **cùng account**.

### Điều kiện và đặc điểm
- **CIDR của các VPC không được chồng lấn** – nếu overlap thì **không giao tiếp được**.
- Peering diễn ra **giữa hai VPC** và **không bắc cầu (not transitive)**: mỗi cặp VPC muốn giao tiếp **phải có peering riêng**.
  - Ví dụ ba VPC **A, B, C**: peering **A–B** → A và B giao tiếp; peering **B–C** → B và C giao tiếp. Dù A–B và B–C đã nối, **vẫn phải tạo peering A–C** để A và C giao tiếp. **Rất, rất quan trọng.**
- Dù đã peering, vẫn phải **cập nhật route table** trong subnet của **mỗi VPC** để instance ở hai VPC giao tiếp được.

### Thêm điều cần biết
- Peering được **trong cùng account** và **giữa các account**, và **giữa các region** – rất mạnh.
- Có thể **tham chiếu security group** của VPC đã peering **ở account khác** trong **cùng region** – không cần dùng CIDR/IP làm source, tham chiếu luôn SG. Cực kỳ mạnh.

---

## 2. Phân tích & tóm tắt kiến thức

### VPC Peering trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Kết nối | **1–1** giữa hai VPC qua mạng AWS |
| Phạm vi | Cùng account / **cross-account** / **cross-region** |
| CIDR | **Không được overlap** |
| **Transitive** | ❌ **Không** |
| Route table | **Phải sửa ở cả hai phía** |
| Tham chiếu SG | ✅ SG của VPC peer (**cùng region**, kể cả cross-account) |

### Không bắc cầu
```text
A ═══ B ═══ C
A ✗ C  (phải tạo thêm peering A ═══ C)

N VPC full-mesh cần N×(N−1)/2 peering → nhiều VPC → dùng Transit Gateway (bài 341)
```

### 💡 Mẹo thi SAA
- **"VPC A peering B, B peering C, A không tới được C"** → peering **không transitive**, tạo **A–C** hoặc dùng **Transit Gateway**.
- **"Peering thành công nhưng không ping được"** → thiếu **route** (cả hai phía) hoặc **SG/NACL**.
- **CIDR trùng** → không peering được.
