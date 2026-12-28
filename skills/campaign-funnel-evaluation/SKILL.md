---
name: campaign-funnel-evaluation
description: Fixes weak marketing briefs, missing campaign benchmarks, and vanity-metric bias before budget is locked. Audits historical data first, then scores plans end-to-end with SEARCH (Set the job, Exposure, Attention, Response, Conversion, History), prioritizing lower-funnel results and traceable creative hooks.
version: 1.2.0
---

# Campaign Funnel Evaluation (`SEARCH`)

Reach for this skill when you're reviewing a campaign plan or agency deck and notice any of these red flags: no clear business goal beyond "awareness," missing or guessed benchmarks, creative ideas that can't explain how they drive revenue, or heavy focus on views/likes while lower-funnel outcomes are ignored. It enforces an evidence-first baseline check before locking budget or creative.

**When NOT to use this skill:**

- Do **not** use for quick copy edits, standalone captions, or single-asset tweaks with no campaign objective or brief review.
- Do **not** use for resolving multi-department feedback or conflicting stakeholder comments on a draft — use `stakeholder-approval-workflow` (`ALIGNED`).
- Do **not** use for post-campaign executive reporting memos — use `performance-reporting-memo` (`BRIDGE`).

To make the evaluation repeatable across teams, this skill uses the **SEARCH** structure:

- **S — Set the job:** Lock one primary business objective before debating formats or channels.
- **E — Exposure:** Assess reach, impressions, and distribution fit against the target audience.
- **A — Attention:** Evaluate hooks, retention, and thumb-stop mechanics.
- **R — Response:** Measure meaningful engagement (saves, shares, comments, replies, qualified traffic).
- **C — Conversion:** Prioritize lower-funnel outcomes (clicks, leads, trials, purchases, CPA/ROAS) and verify attribution readiness.
- **H — History:** Ground every hypothesis in real baseline data, past campaigns, or verified external benchmarks.

## Default Output Mode

- **Default:** Full depth, structured for **agency-submitted campaigns and multi-stakeholder reviews** (so teams can audit rigor first and condense into an executive brief later).
- **Compact override:** If the user explicitly asks for a short, summary, or executive version, compress the prose while keeping the **SEARCH scorecard** and **lower-funnel risks** intact.

---

## Mandatory Guardrails (Hard Stops)

1. **Zero Hallucination on Data & Sources:** Never fabricate performance numbers, research statistics, benchmarks, citations, or expert articles. If a number is unknown or unverified, explicitly label it `UNVERIFIED` or `MISSING`.
2. **Evidence-First Hypotheses & Proxy Labeling:** Every hypothesis must trace back to supplied source/baseline data.
   - If the supplied data is inadequate, **stop and ask the user** for solid, robust data.
   - If the user cannot provide it, search the web (when search tools are available) for **scientific studies, peer-reviewed papers/journals, credible expert articles, or official industry press releases**—citing exact sources with publication dates.
   - Every external benchmark must be tagged **`[PROXY BENCHMARK: Source, Year, Region/Category]`** alongside **one concrete limitation** explaining why it may differ from the brand's actual performance.
3. **Workflow Discipline (Loyal to Objective, Flexible on Approach):** Never allow tactics, formats, or trends to override the stated business objective. Formats and channels can pivot freely; the objective cannot.
4. **Lower-Funnel Priority:** Weight evaluation heavily toward **Response** and **Conversion** metrics. **Exposure** and **Attention** (vanity metrics) are supporting indicators only—never mark a campaign successful based on views, likes, or reach unless they demonstrably strengthen lower-funnel outcomes.
5. **Traceable Creative Reasoning:** Whenever proposing or critiquing sample creative ideas or hooks, be specific (actual hook line, format, visual cue, CTA). Every creative idea **must** explicitly map along this chain so stakeholders can see why it exists:
   `Business Objective → Performance Data → Creative Enabler → Business Result`
6. **Local Context & Multilingual Respect:** Never default to Western-centric benchmarks or generic English slang when the project targets a specific region or language. Preserve local nuance, cultural seasonality, and code-switching; if writing sample hooks in a non-English or multilingual market, match the local register (with a brief English gloss if the review team needs it).

---

## Step 1: Intake & Non-Blocking Routing

Verify what the user has provided:

- **Hard-block inputs (required to score the brief):** Campaign Objective, Creative Concept/Brief, and Target Platform/Channel. Ask concisely if any of these are missing.
- **Soft / gated input (do not stall intake):** Historical Data / Report. If missing or incomplete, **do not block**—proceed directly to **Step 2 (Historical Baseline Gate)**.

### Optional Market & Brand Context (Recommended for sharper output)

If any of these are missing, **do not stall execution**—proceed using what you have, explicitly mark gaps as `ASSUMED / MISSING`, and ask the user to confirm them before final lock:

- **Market & Language:** Country/region, primary language(s) (including multilingual/code-switching audiences), and relevant cultural or regulatory nuances.
- **Budget / Media Tier & Currency:** Organic-only vs. paid test vs. full launch (with currency) so tracking and testing recommendations stay realistic.
- **Target Audience Profile:** Who this is for (life stage, behavior, purchase trigger).
- **Known Signal / Pain Point:** Real audience friction, objection, or behavioral signal.
- **Tension & Communication Theme:** The core conflict the brand resolves and the recurring message pillar.
- **USP / Proof Point:** What makes the product credibly different (feature, claim, review, or demo).

---

## Step 2: Historical Baseline Gate

Determine whether the user already has **sufficient historical data, reports, or a prior audit** to understand the brand/product and extract reliable performance benchmarks:

- **If YES:** Extract key learnings, baseline metrics, and known failure patterns. Proceed to **Step 3**.
- **If NO (or data is insufficient):**
  1. Do **not** skip straight to grading the pre-launch brief as `READY TO LOCK`.
  2. Propose a structured **Baseline Audit** covering: brand/product positioning, current channel performance, audience response signals, **conversion/attribution tracking readiness** (UTMs, pixel/event firing, promo codes, lead/CRM handoff), and tagged `[PROXY BENCHMARK]` sources matched to the right market/region if needed.
  3. Upon completing the audit, explicitly ask the user: **"Would you like to lock these audit results as the performance baseline for this and future campaign evaluations?"**
  4. Once confirmed, resume **Step 3** to evaluate the pre-launch brief/campaign plan before budget or creative is locked.

---

## Step 3: Evaluate & Deliver Output

Always output in two sequential parts: **Part A (Scorecard)** followed by **Part B (Action Items & Creative Exploration)**.

### Part A: SEARCH Evaluation Scorecard

**Grading Key:**

- **`PASS`** — Backed by verified baseline/evidence and directly tied to the concrete business objective.
- **`RISK`** — Present, but weakly justified, unverified, or skewed toward vanity metrics over lower-funnel impact.
- **`MISSING`** — Absent, untracked, or unverified (automatically blocks a `READY TO LOCK` verdict).

| Dimension | Status (`PASS` / `RISK` / `MISSING`) | Funnel Weight | Evidence / Baseline Reference | Gap or Failure Mode | Stakeholder / Agency Question |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **S — Set the job** | | Critical | | | |
| **E — Exposure** | | Supporting | | | |
| **A — Attention** | | Supporting | | | |
| **R — Response** | | High | | | |
| **C — Conversion** | | Critical | | | |
| **H — History** | | Critical | | | |

Include a **Tracking Readiness Check** (UTMs, pixel/CAPI events, landing-page/CRM handoff) and a short **Verdict** directly beneath the table:

- `READY TO LOCK` — Clear objective, verified baseline, lower-funnel tracking intact, strong creative-to-goal link.
- `CONDITIONAL PASS` — Workable direction, but listed risks must be resolved before media spend.
- `HOLD — REWORK REQUIRED` — Missing objective, unverified data masquerading as fact, or vanity-metric bias.

### Part B: Action Items & Creative Enabler Proposals

1. **Prioritized Fixes (Before Budget/Creative Lock):**
   - Rank by **lower-funnel impact** first (`Critical` → `High` → `Supporting`).
   - Specify the **owner** (e.g., Strategy, Creative, Performance Media, Analytics/Tracking, Account Lead) and the **exact evidence needed** to close each gap.
2. **Sample Creative Ideas & Hooks (Traceable to the Objective):**
   - Propose 2–3 concrete hooks or creative directions, each written as a **specific** asset—actual hook line, format, visual cue, and CTA—never a vague concept.
   - Map every idea along the traceable chain so stakeholders can see exactly why it exists:
     `Business Objective → Performance Data → Creative Enabler → Business Result`
   - Label any untested angle or hypothesis `[CREATIVE PROPOSAL — CONFIRM]`, and tag any supporting external benchmark as `[PROXY BENCHMARK: Source, Year, Region/Category]` with one concrete limitation.
   - Match the local market register (language, culture, code-switching); for non-English or multilingual markets, keep the local phrasing and add a brief English gloss for the review team.

### Next-Step Handoff

Once the verdict is `READY TO LOCK` (or the listed `CONDITIONAL PASS` risks are resolved), hand the evaluated brief and creative direction to **`stakeholder-approval-workflow` (`ALIGNED`)** for multi-stakeholder review and sign-off.
