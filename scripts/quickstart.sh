#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="372"
SKILL_SLUG="hpe-medical-waste-infection-ctrl"
REPO_URL="https://github.com/vbc-official/hpe-medical-waste-infection-ctrl.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Loại hình dịch vụ & Chất thải phát sinh" "Khối lượng ước tính chất thải lây nhiễm sắc nhọn (kim tiêm), lây nhiễm không sắc nhọn (bông băng dính máu), chất thải hóa học và rác sinh hoạt."
  printf '  - %s: %s\n' "Khu vực lưu giữ & Dụng cụ phân loại" "Hệ thống thùng rác/túi đựng theo mã màu, hộp đựng vật sắc nhọn, kho lưu giữ tạm thời và phòng tiệt khuẩn."
  printf '  - %s: %s\n' "Thiết bị tiệt khuẩn hiện có" "Nồi hấp tiệt trùng hơi nước (Autoclave), máy đóng gói dụng cụ, bồn ngâm hóa chất khử khuẩn."
  printf '  - %s: %s\n' "Hợp đồng thu gom rác thải y tế" "Thông tin đơn vị có Giấy phép môi trường thu gom, vận chuyển và xử lý chất thải y tế nguy hại."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sơ đồ bố trí thùng rác 4 mã màu và Poster hướng dẫn phân loại tại nguồn theo Thông tư 20/2021/TT-BYT."
  printf '%s\n' "2. [ ] Quy trình Khử khuẩn - Tiệt khuẩn dụng cụ y tế 5 bước kèm sổ theo dõi mẻ hấp Autoclave."
  printf '%s\n' "3. [ ] Biểu mẫu Sổ theo dõi giao nhận chất thải y tế nguy hại và Checklist kiểm tra hợp đồng đơn vị xử lý."
  printf '%s\n' "4. [ ] Phác đồ xử trí nhanh tai nạn phơi nhiễm nghề nghiệp (kim đâm/bắn dịch) dán tại phòng thủ thuật."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
