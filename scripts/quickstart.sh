#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="343"
SKILL_SLUG="gro-webinar-workshop-conversion-funnel"
REPO_URL="https://github.com/vbc-official/gro-webinar-workshop-conversion-funnel.git"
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
  printf '  - %s: %s\n' "Topic, Speaker & Target Audience" "Specific pain point solved, speaker credibility, and ICP."
  printf '  - %s: %s\n' "Target Offer / Next Step" "Primary post-event CTA (Strategy Call, Free Trial, Cohort Seat, Discounted Bundle)."
  printf '  - %s: %s\n' "Acquisition Channels" "Email list size, paid social budget, partner co-marketing, and registration page URL."
  printf '  - %s: %s\n' "Historical Show-Up & Replay Data" "Baseline live attendance rate, average watch duration, and replay-to-CTA conversion rate."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Registration and thank-you page copy + calendar-invite spec."
  printf '%s\n' "2. [ ] T-24h / T-1h / T-10m reminder sequence."
  printf '%s\n' "3. [ ] 45-minute slide-by-slide run-of-show outline."
  printf '%s\n' "4. [ ] Segmented Attended vs. No-Show 5-day post-event follow-up sequence."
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
