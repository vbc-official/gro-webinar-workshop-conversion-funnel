# High-Show-Up Webinar and Live Workshop Conversion Funnels (Phễu chuyển đổi Webinar và Workshop trực tuyến có tỷ lệ tham dự cao)

> **Category / Danh mục:** Growth, Paid Ads & CRO | **Repository:** `vbc-official/gro-webinar-workshop-conversion-funnel` | **License:** MIT

- **EN:** Designs end-to-end webinar and live workshop funnels that maximize registration conversion, live show-up rates, and post-event pipeline or sales.
- **VI:** **Phễu chuyển đổi Webinar và Workshop trực tuyến có tỷ lệ tham dự cao** - Thiết kế phễu webinar và workshop khép kín từ trang đăng ký, chuỗi nhắc lịch tăng tỷ lệ tham dự trực tiếp đến chuyển đổi pipeline hoặc doanh số sau sự kiện.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **High-Show-Up Webinar and Live Workshop Conversion Funnels** (**Phễu chuyển đổi Webinar và Workshop trực tuyến có tỷ lệ tham dự cao**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Webinars attract registrations but live attendance drops below 20-25%.
- Live attendees enjoy the content but fail to book demos, start trials, or buy the offer.
- Building a repeatable B2B or high-ticket education funnel to convert warm leads.

**Sample Prompts (EN / VI):**
- *"Use `gro-webinar-workshop-conversion-funnel` to execute High-Show-Up Webinar and Live Workshop Conversion Funnels for my current project."*
- *"Áp dụng skill `gro-webinar-workshop-conversion-funnel` (Phễu chuyển đổi Webinar và Workshop trực tuyến có tỷ lệ tham dự cao) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for High-Show-Up Webinar and Live Workshop Conversion Funnels."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- A webinar's #1 leak is usually show-up rate, not registration cost.
- Teach the 'what' and 'why' with real proof; pitch the 'how faster/easier' as the natural next step.
- Segment post-webinar follow-up sharply between Live Attendees, Early Drop-offs, and No-Shows.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Topic, Speaker & Target Audience** | Specific pain point solved, speaker credibility, and ICP. |
| **Target Offer / Next Step** | Primary post-event CTA (Strategy Call, Free Trial, Cohort Seat, Discounted Bundle). |
| **Acquisition Channels** | Email list size, paid social budget, partner co-marketing, and registration page URL. |
| **Historical Show-Up & Replay Data** | Baseline live attendance rate, average watch duration, and replay-to-CTA conversion rate. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Topic, Speaker & Target Audience": "<Specific pain point solved, speaker credibility,>",
  "Target Offer / Next Step": "<Primary post-event CTA (Strategy Call, Free Tria>",
  "Acquisition Channels": "<Email list size, paid social budget, partner co->",
  "Historical Show-Up & Replay Data": "<Baseline live attendance rate, average watch dur>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Craft a Specific, Outcome-Driven Registration Page
  - Write a headline promising one concrete transformation in 45 minutes (avoid vague 'Thought Leadership' titles).
  - Keep registration form fields minimal (Name + Work Email + 1 qualification question) and show clear date/time in local timezone.

### Step 2: Engineer a High-Show-Up Reminder Cadence
  - Trigger immediate calendar invite (.ics) + 'Add to Google/Outlook Calendar' button on the thank-you page.
  - Send reminders at T-24h, T-1h, and T-10m ('We are live now') via email and optional SMS opt-in.

### Step 3: Structure the 45-Minute Run-of-Show
  - Minutes 0-5: Hook + Agenda + Poll to drive early chat engagement. Minutes 5-30: 3 actionable frameworks with live case examples.
  - Minutes 30-38: Transition cleanly to the offer/CTA with a time-boxed attendee bonus. Minutes 38-45: Live Q&A.

### Step 4: Deploy Segmented Post-Event Follow-Up
  - Attended >= 50%: Send direct CTA + bonus deadline + Q&A recap within 2 hours.
  - No-Shows / Early Drop-offs: Send timestamped replay link highlighting the top 2 takeaways and CTA within 4 hours.

### Step 5: Track Unit Economics per Attendee
  - Measure Cost per Registrant, Show-Up Rate %, Offer Click/Call-Book Rate %, and Pipeline/Revenue per Registrant.
  - Turn top-performing live workshops into evergreen on-demand assets if replay conversion holds.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Target Registration Page CVR: 25-45% (warm traffic), 15-25% (cold paid traffic).
- Target Live Show-Up Rate: 35-50% for tactical workshops with calendar + T-10m reminders.
- Schedule Live B2B Workshops on Tuesday-Thursday between 11:00 AM and 2:00 PM target-buyer time.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Spending 15 minutes on company history and speaker bios before delivering any value.
- [!] Sending the exact same 'Thanks for attending!' email to people who never showed up.
- [!] Forgetting to include an automatic calendar invite on the confirmation page.

### Verification Checklist
- [ ] Registration and thank-you page copy + calendar-invite spec.
- [ ] T-24h / T-1h / T-10m reminder sequence.
- [ ] 45-minute slide-by-slide run-of-show outline.
- [ ] Segmented Attended vs. No-Show 5-day post-event follow-up sequence.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/gro-webinar-workshop-conversion-funnel.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\gro-webinar-workshop-conversion-funnel` (Windows) or `~/.gemini/config/plugins/gro-webinar-workshop-conversion-funnel` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/gro-webinar-workshop-conversion-funnel/` into `.agents/skills/gro-webinar-workshop-conversion-funnel` or `.claude/skills/gro-webinar-workshop-conversion-funnel`.

### Repository Layout / Cấu trúc tệp
```text
gro-webinar-workshop-conversion-funnel/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/gro-webinar-workshop-conversion-funnel/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
