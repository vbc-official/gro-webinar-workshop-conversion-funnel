#!/usr/bin/env python3
"""Python runner and input validator for gro-webinar-workshop-conversion-funnel."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "343",
  "slug": "gro-webinar-workshop-conversion-funnel",
  "title": "High-Show-Up Webinar and Live Workshop Conversion Funnels",
  "description": "Designs end-to-end webinar and live workshop funnels that maximize registration conversion, live show-up rates, and post-event pipeline or sales.",
  "category": "Growth, Paid Ads & CRO",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Topic, Speaker & Target Audience",
      "detail": "Specific pain point solved, speaker credibility, and ICP."
    },
    {
      "field": "Target Offer / Next Step",
      "detail": "Primary post-event CTA (Strategy Call, Free Trial, Cohort Seat, Discounted Bundle)."
    },
    {
      "field": "Acquisition Channels",
      "detail": "Email list size, paid social budget, partner co-marketing, and registration page URL."
    },
    {
      "field": "Historical Show-Up & Replay Data",
      "detail": "Baseline live attendance rate, average watch duration, and replay-to-CTA conversion rate."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Craft a Specific, Outcome-Driven Registration Page",
      "actions": [
        "Write a headline promising one concrete transformation in 45 minutes (avoid vague 'Thought Leadership' titles).",
        "Keep registration form fields minimal (Name + Work Email + 1 qualification question) and show clear date/time in local timezone."
      ]
    },
    {
      "stepTitle": "Engineer a High-Show-Up Reminder Cadence",
      "actions": [
        "Trigger immediate calendar invite (.ics) + 'Add to Google/Outlook Calendar' button on the thank-you page.",
        "Send reminders at T-24h, T-1h, and T-10m ('We are live now') via email and optional SMS opt-in."
      ]
    },
    {
      "stepTitle": "Structure the 45-Minute Run-of-Show",
      "actions": [
        "Minutes 0-5: Hook + Agenda + Poll to drive early chat engagement. Minutes 5-30: 3 actionable frameworks with live case examples.",
        "Minutes 30-38: Transition cleanly to the offer/CTA with a time-boxed attendee bonus. Minutes 38-45: Live Q&A."
      ]
    },
    {
      "stepTitle": "Deploy Segmented Post-Event Follow-Up",
      "actions": [
        "Attended >= 50%: Send direct CTA + bonus deadline + Q&A recap within 2 hours.",
        "No-Shows / Early Drop-offs: Send timestamped replay link highlighting the top 2 takeaways and CTA within 4 hours."
      ]
    },
    {
      "stepTitle": "Track Unit Economics per Attendee",
      "actions": [
        "Measure Cost per Registrant, Show-Up Rate %, Offer Click/Call-Book Rate %, and Pipeline/Revenue per Registrant.",
        "Turn top-performing live workshops into evergreen on-demand assets if replay conversion holds."
      ]
    }
  ],
  "rules": [
    "Target Registration Page CVR: 25-45% (warm traffic), 15-25% (cold paid traffic).",
    "Target Live Show-Up Rate: 35-50% for tactical workshops with calendar + T-10m reminders.",
    "Schedule Live B2B Workshops on Tuesday-Thursday between 11:00 AM and 2:00 PM target-buyer time."
  ],
  "pitfalls": [
    "Spending 15 minutes on company history and speaker bios before delivering any value.",
    "Sending the exact same 'Thanks for attending!' email to people who never showed up.",
    "Forgetting to include an automatic calendar invite on the confirmation page."
  ],
  "checklist": [
    "Registration and thank-you page copy + calendar-invite spec.",
    "T-24h / T-1h / T-10m reminder sequence.",
    "45-minute slide-by-slide run-of-show outline.",
    "Segmented Attended vs. No-Show 5-day post-event follow-up sequence."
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
