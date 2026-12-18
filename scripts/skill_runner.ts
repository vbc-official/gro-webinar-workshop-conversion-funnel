import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
