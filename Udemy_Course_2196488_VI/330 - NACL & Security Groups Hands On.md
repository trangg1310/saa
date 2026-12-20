# Bài 330 – NACL & Security Group: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Default NACL
**Network ACLs**: VPC có một NACL – **default NACL**, gắn với **4 subnet**.
- **Inbound**: rule 100 **allow all traffic** mọi port từ mọi nơi; rule cuối `*` **deny** nhưng không bao giờ có hiệu lực vì rule 100 khớp trước.
- **Outbound**: tương tự.
→ Default NACL luôn **cho phép mọi traffic inbound và outbound**, và được gắn với mọi subnet bạn tạo.

### Dựng web server trên bastion host
EC2 Instance Connect vào **BastionHost**:
```bash
sudo yum install -y httpd
sudo systemctl enable httpd
sudo systemctl start httpd
sudo su
echo "hello world" > /var/www/html/index.html
```
SG của bastion chỉ có port 22 → **Edit inbound rules**: thêm **HTTP từ mọi nơi**. Mở public IP trên trình duyệt → "**hello world**".

### Thí nghiệm 1: Thứ tự rule NACL
- Default NACL → **Edit inbound rules** → thêm **rule 80**, type **HTTP**, từ mọi nơi, **Deny**. Sắp theo số: rule 80 **ưu tiên hơn** rule 100.
- Refresh trang → **tải mãi (timeout)** → NACL chặn request như firewall.
- Đổi số rule thành **140** → giờ rule 140 sau rule 100. Refresh → **vào được** – dù có deny tường minh, rule **100** ưu tiên hơn đã **allow** traffic.
→ Minh họa tầm quan trọng của **số thứ tự rule**.

### Thí nghiệm 2: NACL stateless
- **Outbound rules** → sửa rule allow all thành **Deny**.
- Inbound cho phép traffic vào, nhưng outbound chặn. Refresh → **tải mãi** – NACL **không cho traffic trả về** vì không có rule tường minh cho phép.
- Đúng **bất kể SG** của EC2 có cho port 80 vào hay không. **NACL và SG phối hợp**: SG đúng không có nghĩa NACL đúng → **kiểm tra thêm khi có sự cố mạng**.
- Đổi lại thành **Allow**.

### Thí nghiệm 3: Security Group stateful
- SG của instance: inbound port 80 từ mọi nơi, outbound allow mọi nơi.
- **Xóa outbound rule** → SG **không cho phép outbound** gì cả.
- Refresh → **vẫn vào được**! SG **stateful**: traffic khởi tạo từ ngoài và được phép inbound thì **traffic trả về tự động được phép**.
- Nhưng nếu EC2 **tự khởi tạo** kết nối, ví dụ tới google.com, sẽ **bị chặn** vì không có outbound rule. Nếu có thì traffic trả về tự động được phép.
- Khôi phục outbound rule (**All traffic → 0.0.0.0/0**).

Rất quan trọng nắm được khác biệt giữa **Security Group** và **Network ACL**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kết quả các thí nghiệm

| Thí nghiệm | Cấu hình | Kết quả | Bài học |
|---|---|---|---|
| 1a | NACL in: **80 DENY HTTP**, 100 ALLOW all | ❌ Timeout | Số nhỏ thắng |
| 1b | NACL in: 100 ALLOW all, **140 DENY HTTP** | ✅ | Khớp đầu tiên quyết định |
| 2 | NACL in ALLOW, **NACL out DENY** | ❌ Timeout | **NACL stateless** |
| 3 | SG in HTTP, **SG out: không có rule** | ✅ | **SG stateful** |

### Troubleshooting checklist
```text
Không kết nối được?
1. Route table (IGW / NAT / local)?
2. Security Group inbound (và outbound nếu instance khởi tạo)?
3. NACL inbound **và** outbound (ephemeral ports!)?
4. Ứng dụng có đang lắng nghe port?
```
