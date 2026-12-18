# Quản lý chất thải y tế nguy hại và kiểm soát nhiễm khuẩn phòng khám

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-medical-waste-infection-ctrl` | **Giấy phép:** MIT

Xây dựng quy trình phân loại chất thải y tế tại nguồn theo mã màu quy định, lưu giữ - bàn giao rác thải nguy hại, khử khuẩn - tiệt khuẩn dụng cụ y tế và phòng ngừa phơi nhiễm nghề nghiệp tại phòng khám.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quản lý chất thải y tế nguy hại và kiểm soát nhiễm khuẩn phòng khám** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Phòng khám chuyên khoa, nha khoa, thẩm mỹ viện có xâm lấn hoặc nhà thuốc có dịch vụ tiêm truyền cần tuân thủ quy định quản lý chất thải y tế.
- Cần chuẩn bị hồ sơ môi trường, sổ giao nhận chất thải nguy hại và quy trình kiểm soát nhiễm khuẩn để tiếp đoàn kiểm tra Sở Y tế / Sở TN&MT.
- Cần đào tạo điều dưỡng, hộ lý về quy trình tiệt khuẩn dụng cụ tái sử dụng và xử trí khi bị kim tiêm đâm (phơi nhiễm máu/dịch).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-medical-waste-infection-ctrl` để thực hiện: Quản lý chất thải y tế nguy hại và kiểm soát nhiễm khuẩn phòng khám."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quản lý chất thải y tế nguy hại và kiểm soát nhiễm khuẩn phòng khám."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quản lý chất thải y tế nguy hại và kiểm soát nhiễm khuẩn phòng khám."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 20/2021/TT-BYT của Bộ Y tế quy định về quản lý chất thải y tế trong phạm vi khuôn viên cơ sở y tế.
- Thông tư 16/2018/TT-BYT quy định về kiểm soát nhiễm khuẩn trong các cơ sở khám bệnh, chữa bệnh.
- Luật Bảo vệ môi trường 2020 và Nghị định 08/2022/NĐ-CP (quy định chứng từ chất thải nguy hại và đơn vị thu gom có giấy phép).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình dịch vụ & Chất thải phát sinh** | Khối lượng ước tính chất thải lây nhiễm sắc nhọn (kim tiêm), lây nhiễm không sắc nhọn (bông băng dính máu), chất thải hóa học và rác sinh hoạt. |
| **Khu vực lưu giữ & Dụng cụ phân loại** | Hệ thống thùng rác/túi đựng theo mã màu, hộp đựng vật sắc nhọn, kho lưu giữ tạm thời và phòng tiệt khuẩn. |
| **Thiết bị tiệt khuẩn hiện có** | Nồi hấp tiệt trùng hơi nước (Autoclave), máy đóng gói dụng cụ, bồn ngâm hóa chất khử khuẩn. |
| **Hợp đồng thu gom rác thải y tế** | Thông tin đơn vị có Giấy phép môi trường thu gom, vận chuyển và xử lý chất thải y tế nguy hại. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại hình dịch vụ & Chất thải phát sinh": "<Khối lượng ước tính chất thải lây nhiễm sắc nhọn>",
  "Khu vực lưu giữ & Dụng cụ phân loại": "<Hệ thống thùng rác/túi đựng theo mã màu, hộp đựn>",
  "Thiết bị tiệt khuẩn hiện có": "<Nồi hấp tiệt trùng hơi nước (Autoclave), máy đón>",
  "Hợp đồng thu gom rác thải y tế": "<Thông tin đơn vị có Giấy phép môi trường thu gom>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân loại chất thải y tế tại nguồn theo đúng 4 mã màu
  - Trang bị thùng/túi đúng quy chuẩn Thông tư 20/2021/TT-BYT có biểu tượng cảnh báo tại từng phòng thủ thuật: Màu VÀNG (chất thải lây nhiễm & hộp kháng thủng màu vàng đựng vật sắc nhọn); Màu ĐEN (chất thải nguy hại không lây nhiễm như thuốc hủy, hóa chất, bóng đèn); Màu XANH (chất thải thông thường); Màu TRẮNG (chất thải tái chế không dính máu/dịch).
  - Dán hướng dẫn phân loại bằng hình ảnh ngay phía trên vị trí đặt thùng rác; không đổ rác đầy quá 3/4 túi hoặc 3/4 hộp sắc nhọn.

### Bước 2: Thu gom, lưu giữ tạm thời và Bàn giao có chứng từ
  - Thu gom rác thải lây nhiễm về khu lưu giữ tạm thời (có mái che, khóa, biển cảnh báo, chống côn trùng) hàng ngày; nếu lưu giữ > 48 giờ phải bảo quản lạnh theo quy định.
  - Ký hợp đồng với đơn vị xử lý có đủ giấy phép và lưu giữ đầy đủ Sổ theo dõi bàn giao / Chứng từ chất thải nguy hại mỗi lần giao rác.

### Bước 3: Thực hiện Quy trình Khử khuẩn - Tiệt khuẩn dụng cụ y tế
  - Phân loại dụng cụ theo Spaulding (nguy cơ cao, trung bình, thấp); dụng cụ tiếp xúc mô vô khuẩn/máu (kìm nha khoa, kéo phẫu thuật) bắt buộc phải qua 5 bước: Làm sạch -> Ngâm khử khuẩn -> Đóng gói -> Hấp tiệt trùng Autoclave -> Bảo quản vô khuẩn.
  - Kiểm soát chất lượng mỗi mẻ hấp bằng băng chỉ thị hóa học (bên ngoài và bên trong gói) và kiểm tra chỉ thị sinh học (Spore test) định kỳ hàng tuần/tháng.

### Bước 4: Kiểm soát vệ sinh tay và Bề mặt môi trường phòng khám
  - Trang bị dung dịch sát khuẩn tay nhanh tại mọi cửa phòng khám và tuân thủ 5 thời điểm vệ sinh tay của WHO.
  - Lau khử khuẩn bề mặt giường thủ thuật, ghế nha khoa giữa các ca bệnh và tổng vệ sinh cuối ngày theo nguyên tắc từ vùng sạch đến vùng bẩn.

### Bước 5: Xử trí phơi nhiễm nghề nghiệp (Kim đâm, bắn máu/dịch)
  - Niêm yết phác đồ xử trí phơi nhiễm tại phòng thủ thuật: rửa ngay vết thương dưới vòi nước sạch với xà phòng (không nặn bóp), sát khuẩn, lập biên bản tai nạn nghề nghiệp và xét nghiệm/dùng thuốc dự phòng sau phơi nhiễm (PEP) trong vòng 72 giờ (tốt nhất 2-6 giờ đầu).
  - Tiêm phòng Viêm gan B đầy đủ cho toàn bộ nhân viên y tế trực tiếp làm thủ thuật.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Bảng mã màu chất thải y tế (Thông tư 20/2021/TT-BYT): VÀNG = Lây nhiễm | ĐEN = Nguy hại không lây nhiễm | TRẮNG = Tái chế | XANH = Thông thường.
- Giới hạn làm đầy an toàn: Túi chất thải và Hộp đựng vật sắc nhọn chỉ được chứa tối đa <= 3/4 (75%) thể tích trước khi buộc kín/đậy nắp niêm phong.
- Thời gian vàng xử trí dự phòng phơi nhiễm HIV (PEP): Bắt đầu càng sớm càng tốt trong 2-6 giờ đầu và không muộn hơn 72 giờ sau tai nạn kim đâm.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Bỏ chung bông băng dính máu hoặc kim tiêm vào thùng rác sinh hoạt màu xanh, hoặc dùng chai nhựa nước suối thay cho hộp kháng thủng chuyên dụng.
- [!] Chỉ ngâm dụng cụ xâm lấn bằng cồn hoặc nước sôi thay vì hấp tiệt trùng Autoclave có kiểm tra chỉ thị hóa học/sinh học.
- [!] Thiếu sổ theo dõi khối lượng chất thải bàn giao hàng tuần/tháng và chứng từ chất thải nguy hại khi đoàn Sở Y tế kiểm tra.

### Checklist đầu ra bắt buộc
- [ ] Sơ đồ bố trí thùng rác 4 mã màu và Poster hướng dẫn phân loại tại nguồn theo Thông tư 20/2021/TT-BYT.
- [ ] Quy trình Khử khuẩn - Tiệt khuẩn dụng cụ y tế 5 bước kèm sổ theo dõi mẻ hấp Autoclave.
- [ ] Biểu mẫu Sổ theo dõi giao nhận chất thải y tế nguy hại và Checklist kiểm tra hợp đồng đơn vị xử lý.
- [ ] Phác đồ xử trí nhanh tai nạn phơi nhiễm nghề nghiệp (kim đâm/bắn dịch) dán tại phòng thủ thuật.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-medical-waste-infection-ctrl.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-medical-waste-infection-ctrl` (Windows) hoặc `~/.gemini/config/plugins/hpe-medical-waste-infection-ctrl` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-medical-waste-infection-ctrl/` vào `.agents/skills/hpe-medical-waste-infection-ctrl` hoặc `.claude/skills/hpe-medical-waste-infection-ctrl`.

### Cấu trúc tệp trong Repository
```text
hpe-medical-waste-infection-ctrl/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-medical-waste-infection-ctrl/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
