#!/usr/bin/env python3
"""Python runner and input validator for hpe-medical-waste-infection-ctrl."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
