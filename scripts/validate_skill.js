#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "372",
  "slug": "hpe-medical-waste-infection-ctrl",
  "title": "Quản lý chất thải y tế nguy hại và kiểm soát nhiễm khuẩn phòng khám",
  "description": "Xây dựng quy trình phân loại chất thải y tế tại nguồn theo mã màu quy định, lưu giữ - bàn giao rác thải nguy hại, khử khuẩn - tiệt khuẩn dụng cụ y tế và phòng ngừa phơi nhiễm nghề nghiệp tại phòng khám.",
  "category": "Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại hình dịch vụ & Chất thải phát sinh",
      "detail": "Khối lượng ước tính chất thải lây nhiễm sắc nhọn (kim tiêm), lây nhiễm không sắc nhọn (bông băng dính máu), chất thải hóa học và rác sinh hoạt."
    },
    {
      "field": "Khu vực lưu giữ & Dụng cụ phân loại",
      "detail": "Hệ thống thùng rác/túi đựng theo mã màu, hộp đựng vật sắc nhọn, kho lưu giữ tạm thời và phòng tiệt khuẩn."
    },
    {
      "field": "Thiết bị tiệt khuẩn hiện có",
      "detail": "Nồi hấp tiệt trùng hơi nước (Autoclave), máy đóng gói dụng cụ, bồn ngâm hóa chất khử khuẩn."
    },
    {
      "field": "Hợp đồng thu gom rác thải y tế",
      "detail": "Thông tin đơn vị có Giấy phép môi trường thu gom, vận chuyển và xử lý chất thải y tế nguy hại."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại chất thải y tế tại nguồn theo đúng 4 mã màu",
      "actions": [
        "Trang bị thùng/túi đúng quy chuẩn Thông tư 20/2021/TT-BYT có biểu tượng cảnh báo tại từng phòng thủ thuật: Màu VÀNG (chất thải lây nhiễm & hộp kháng thủng màu vàng đựng vật sắc nhọn); Màu ĐEN (chất thải nguy hại không lây nhiễm như thuốc hủy, hóa chất, bóng đèn); Màu XANH (chất thải thông thường); Màu TRẮNG (chất thải tái chế không dính máu/dịch).",
        "Dán hướng dẫn phân loại bằng hình ảnh ngay phía trên vị trí đặt thùng rác; không đổ rác đầy quá 3/4 túi hoặc 3/4 hộp sắc nhọn."
      ]
    },
    {
      "stepTitle": "Thu gom, lưu giữ tạm thời và Bàn giao có chứng từ",
      "actions": [
        "Thu gom rác thải lây nhiễm về khu lưu giữ tạm thời (có mái che, khóa, biển cảnh báo, chống côn trùng) hàng ngày; nếu lưu giữ > 48 giờ phải bảo quản lạnh theo quy định.",
        "Ký hợp đồng với đơn vị xử lý có đủ giấy phép và lưu giữ đầy đủ Sổ theo dõi bàn giao / Chứng từ chất thải nguy hại mỗi lần giao rác."
      ]
    },
    {
      "stepTitle": "Thực hiện Quy trình Khử khuẩn - Tiệt khuẩn dụng cụ y tế",
      "actions": [
        "Phân loại dụng cụ theo Spaulding (nguy cơ cao, trung bình, thấp); dụng cụ tiếp xúc mô vô khuẩn/máu (kìm nha khoa, kéo phẫu thuật) bắt buộc phải qua 5 bước: Làm sạch -> Ngâm khử khuẩn -> Đóng gói -> Hấp tiệt trùng Autoclave -> Bảo quản vô khuẩn.",
        "Kiểm soát chất lượng mỗi mẻ hấp bằng băng chỉ thị hóa học (bên ngoài và bên trong gói) và kiểm tra chỉ thị sinh học (Spore test) định kỳ hàng tuần/tháng."
      ]
    },
    {
      "stepTitle": "Kiểm soát vệ sinh tay và Bề mặt môi trường phòng khám",
      "actions": [
        "Trang bị dung dịch sát khuẩn tay nhanh tại mọi cửa phòng khám và tuân thủ 5 thời điểm vệ sinh tay của WHO.",
        "Lau khử khuẩn bề mặt giường thủ thuật, ghế nha khoa giữa các ca bệnh và tổng vệ sinh cuối ngày theo nguyên tắc từ vùng sạch đến vùng bẩn."
      ]
    },
    {
      "stepTitle": "Xử trí phơi nhiễm nghề nghiệp (Kim đâm, bắn máu/dịch)",
      "actions": [
        "Niêm yết phác đồ xử trí phơi nhiễm tại phòng thủ thuật: rửa ngay vết thương dưới vòi nước sạch với xà phòng (không nặn bóp), sát khuẩn, lập biên bản tai nạn nghề nghiệp và xét nghiệm/dùng thuốc dự phòng sau phơi nhiễm (PEP) trong vòng 72 giờ (tốt nhất 2-6 giờ đầu).",
        "Tiêm phòng Viêm gan B đầy đủ cho toàn bộ nhân viên y tế trực tiếp làm thủ thuật."
      ]
    }
  ],
  "rules": [
    "Bảng mã màu chất thải y tế (Thông tư 20/2021/TT-BYT): VÀNG = Lây nhiễm | ĐEN = Nguy hại không lây nhiễm | TRẮNG = Tái chế | XANH = Thông thường.",
    "Giới hạn làm đầy an toàn: Túi chất thải và Hộp đựng vật sắc nhọn chỉ được chứa tối đa <= 3/4 (75%) thể tích trước khi buộc kín/đậy nắp niêm phong.",
    "Thời gian vàng xử trí dự phòng phơi nhiễm HIV (PEP): Bắt đầu càng sớm càng tốt trong 2-6 giờ đầu và không muộn hơn 72 giờ sau tai nạn kim đâm."
  ],
  "pitfalls": [
    "Bỏ chung bông băng dính máu hoặc kim tiêm vào thùng rác sinh hoạt màu xanh, hoặc dùng chai nhựa nước suối thay cho hộp kháng thủng chuyên dụng.",
    "Chỉ ngâm dụng cụ xâm lấn bằng cồn hoặc nước sôi thay vì hấp tiệt trùng Autoclave có kiểm tra chỉ thị hóa học/sinh học.",
    "Thiếu sổ theo dõi khối lượng chất thải bàn giao hàng tuần/tháng và chứng từ chất thải nguy hại khi đoàn Sở Y tế kiểm tra."
  ],
  "checklist": [
    "Sơ đồ bố trí thùng rác 4 mã màu và Poster hướng dẫn phân loại tại nguồn theo Thông tư 20/2021/TT-BYT.",
    "Quy trình Khử khuẩn - Tiệt khuẩn dụng cụ y tế 5 bước kèm sổ theo dõi mẻ hấp Autoclave.",
    "Biểu mẫu Sổ theo dõi giao nhận chất thải y tế nguy hại và Checklist kiểm tra hợp đồng đơn vị xử lý.",
    "Phác đồ xử trí nhanh tai nạn phơi nhiễm nghề nghiệp (kim đâm/bắn dịch) dán tại phòng thủ thuật."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
