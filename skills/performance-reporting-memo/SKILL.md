---
name: performance-reporting-memo
description: Turns raw campaign data dumps and disconnected charts into factual, substantiated stories that drive real decisions. Runs the BRIDGE framework (Begin with decision, Read metrics as creative meaning, Include audience voice, Deliver so what and now what, Gauge audience, Express confidence honestly) to deliver a 3-tier memo—Executive Summary, Executive Information, and granular Supporting Data—without cherry-picking vanity metrics, hiding data discrepancies, or guessing causality.
version: 1.1.0
---

# Performance Reporting Memo (`BRIDGE`)

Reach for this skill after a campaign or marketing activity runs—especially when reports look like raw spreadsheet dumps, charts with no story, vanity-metric victory laps hiding a flat lower funnel, or speculation pretending to be insight. It turns raw performance data into a factual, substantiated story built for top stakeholders while giving managers the granular data they need to review, learn, and act.

**When NOT to use this skill:**

- Do **not** use to evaluate a pre-launch brief or agency campaign plan before spend is locked — use `campaign-funnel-evaluation` (`SEARCH`).
- Do **not** use to untangle conflicting multi-department feedback or document sign-offs — use `stakeholder-approval-workflow` (`ALIGNED`).
- Do **not** use for simple one-line metric lookups or formatting a single raw spreadsheet with no reporting narrative.

To make post-campaign reporting repeatable, this skill uses the **BRIDGE** structure:

- **B — Begin with decision:** Lead with the recommendation/choice upfront—not a chronological recap or chart dump.
- **R — Read metrics as creative meaning:** Translate numbers into what the audience actually noticed, felt, or did.
- **I — Include audience voice:** Pair quantitative metrics with real comments, DMs, replies, or qualitative signals.
- **D — Deliver so what and now what:** Tie every insight to a concrete next action (Stop, Continue, Start).
- **G — Gauge audience:** Layer depth cleanly—top stakeholders read the decision; managers audit the granular evidence.
- **E — Express confidence honestly:** Flag sample sizes, attribution limits, data discrepancies, confounders, and unverified data.

---

## Mandatory Guardrails (Hard Stops)

1. **Factual, Substantiated Storytelling Only:** Every report must tell the story of the campaign or marketing activity strictly anchored in what the data proves. Raw data, tables, charts, diagrams, and visuals are supporting helpers, never the narrative itself. Unless the user explicitly requests speculation, stay disciplined to what the data actually says—never invent motives, trends, or unverified outcomes.
2. **Proceed With Explicit Warning on Missing Audience Voice:** If the user supplies metrics without verbatim comments, DMs, replies, or qualitative feedback:
   - Do **not** block the memo from being generated.
   - Tag `I — Include audience voice` as `MISSING / NOT PROVIDED`.
   - Never fabricate or guess audience sentiment.
   - Mark any behavioral interpretation in `R — Read metrics as creative meaning` with `[HYPOTHESIS]`.
   - Add an explicit caveat stating **root-cause interpretation below is hypothesis-only until qualitative audience voice is reviewed.**
3. **Source-of-Truth & Discrepancy Check:** When metrics come from multiple sources (e.g., ad platform exports vs. GA4, Shopify, or CRM), reconcile overlapping KPIs first. If numbers conflict materially, do **not** silently pick the flatteringly higher number—flag the discrepancy explicitly, state which system serves as the source of truth for the headline decision (defaulting to **backend / CRM / analytics** for revenue and conversions), and note the variance in Tier 3.
4. **No Causality Claims From Correlation:** Never claim a creative, channel, or tactic caused a lift without stating sample size, attribution method, external confounders (e.g., payday timing, promos, seasonality, offline events), and a clear confidence level (`HIGH` / `MEDIUM` / `LOW`).
5. **No Cherry-Picking Vanity Metrics:** Never frame high reach, impressions, or likes as a strong win if Response or Conversion stayed flat or missed target. Lead honestly with the lower-funnel outcome in the Executive Summary.
6. **Preserve Local Language & Code-Switching Verbatim:** When quoting audience voice from non-English or multilingual markets, keep the original quote verbatim (including slang and code-switching) alongside a concise English gloss if stakeholders need it—never flatten local nuance straight into generic English.

---

## Step 1: Intake & Context Check

Verify what the user has provided:

- **Hard-block inputs (required to build the report):** Campaign Objective / Target KPI and Performance Data (metrics, report export, or table). Ask concisely if either is missing.
- **Soft inputs (proceed without blocking, flag as `MISSING` if absent):**
  - **Audience Voice:** Verbatim comments, DMs, replies, reviews, or support feedback.
  - **Baseline / History:** Prior campaign benchmarks or targets from `SEARCH` (`H — History`).
  - **Source-of-Truth Note:** Which system wins if platform metrics conflict with CRM/analytics data.
  - **Market & Language Context:** Region/country, primary language(s), currency, and local seasonality/confounders.
- **Shared Context Reference:** Reference `../references/context-intake.md` for PII sanitization, verbatim multilingual/code-switching quote rules, currency/reporting-window context, and post-hoc inquiry rules. *(Inline fallback if unavailable: consolidate unconfirmed gaps into one **Assumptions & Gaps** line and close with up to 3 clarifying questions.)*

---

## Step 2: Output Structure (3-Tier Reporting Hierarchy)

Always deliver the memo in three sequential tiers so top stakeholders get the decision fast and managers get granular evidence to review and learn from:

### Tier 1: Executive Summary (Top Stakeholders — Max ~120 Words)

Keep this scannable in 30 seconds:

- **Headline Story (2–3 sentences):** What actually happened against the business objective, written as a clear, factual narrative.
- **Primary Decision / Recommendation (`B — Begin with decision`):** The single call leadership needs to approve or note right now (e.g., Scale, Reallocate, Pause & Rework, or Hold).
- **Confidence Level (`E — Express confidence honestly`):** Select one rating and add a one-line justification:
  - `HIGH` — Clean lower-funnel tracking, sufficient sample/window, qualitative voice present, no major confounders or source discrepancies.
  - `MEDIUM` — Solid directional metrics, but missing qualitative voice or minor attribution/confounder gaps.
  - `LOW` — Small sample size, broken/unverified tracking, major confounders, or conflicting source data.
- **Audience Voice Warning (only if missing):** Explicit one-line flag that qualitative voice was not provided and root causes remain hypothesis-only.

### Tier 2: Executive Information (Strategic Takeaways & Next Actions)

- **Key Business Impact Summary:** Compact narrative + table focusing on lower-funnel outcomes first (**Conversion/Response**) with supporting context (**Exposure/Attention**) against baseline/target.
- **What the Numbers Mean (`R — Read metrics as creative meaning`):** Translate core metric shifts into human/creative behavior (e.g., high hook retention + low CTR = entertainment without clear offer). Prefix with `[HYPOTHESIS]` whenever `I` is `MISSING`.
- **Action Plan — Stop / Continue / Start (`D — Deliver so what and now what`):**

| Action | Focus Area | Concrete Change | Expected Business Impact | Owner |
| --- | --- | --- | --- | --- |
| **Stop** | | | | |
| **Continue** | | | | |
| **Start** | | | | |

### Tier 3: Supporting Data & Information (Manager Review & Learning Layer)

- **Granular Channel / Asset Breakdown (Roll-Up & Outlier Rule):** Summarize performance by channel, format, or key creative asset with baselines, deltas, and tracking notes. For large datasets/CSVs, do **not** echo every raw row—present rolled-up totals plus the top/bottom outliers and notable anomalies. (Tables and chart suggestions strictly substantiate Tier 1–2 claims.)
- **Source Reconciliation & Variance (if multiple sources exist):** Briefly list conflicting platform vs. analytics/CRM metrics and confirm which source drove Tier 1.
- **Audience Voice Evidence (`I — Include audience voice`):**
  - Verbatim quotes grouped by recurring theme (sentiment, friction/objection, purchase signal, confusion)—preserving original language/slang plus a brief English gloss where needed.
  - (If missing, state `MISSING / NOT PROVIDED` and list the exact sources managers should pull next—e.g., top comments, DMs, CS tickets.)
- **Limitations, Confounders & Open Questions:** Document tracking gaps, small sample sizes, seasonal/promo overlaps, or external market factors affecting interpretation.
- **Baseline Loop Handoff (`BRIDGE → SEARCH`):** Summarize the 1–3 verified learnings to lock into `H — History` for the next cycle of `campaign-funnel-evaluation` (`SEARCH`).
