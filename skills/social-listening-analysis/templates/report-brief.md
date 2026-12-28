# Social Listening Report Brief: {{BRAND_OR_TOPIC}}

> **Contract Note:** Populate every section below in order. Omit optional blocks only when explicitly marked conditional, and **never** invent metrics, URLs, market share, or external trends.

---

## 1. Cadence & Metadata

- **Cadence:** `Ad-Hoc` | `Weekly` | `Monthly` | `Quarterly` | `Semester` | `Annual` | `Campaign DAR` | `Campaign AAR`
- **Reporting Window:** `{{START_DATE}}` to `{{END_DATE}}` (UTC/WIB: `{{TIMEZONE_OR_WIB}}`)
- **Primary Market & Language Baseline:** `{{MARKET_E.G_INDONESIA_ID}}`
- **Brand Context Source:** `{{BRAND_KB_OR_CONTEXT_INTAKE_REF}}` | **Fast-Path Used:** `Yes` / `No`
- **Sentiment Execution Lane:** `Lane A (Webchat LLM Rubric)` | `Lane B (Python/Transformer + Spot-Check)` | `Tier 1 Vendor (Spot-Checked)`

---

## 2. Executive Summary & Snapshot Strip

- **Bottom Line (1–2 sentences):** `{{ONE_SENTENCE_VERDICT_AND_COMMERCIAL_TAKEAWAY}}`

| Metric | Current Value | Delta vs. Prior / Baseline | Notes / Guardrail |
| :--- | :--- | :--- | :--- |
| **Net Sentiment** | `{{NET_SENTIMENT_PCT}}` | `{{DELTA_VS_BASELINE}}` | Formula: `(Pos - Neg) / (Pos + Neu + Neg) × 100` |
| **Pos / Neu / Neg Split** | `{{POS}}% / {{NEU}}% / {{NEG}}%` | `{{SPLIT_DELTA_OR_NA}}` | Excludes `excluded_noise` bucket |
| **Top Platform** | `{{TOP_PLATFORM}}` | `{{PLATFORM_SHARE_PCT}}` | Highest valid organic volume |
| **Brand vs. Competitor SOV** | `{{BRAND_SOV}}%` vs `{{COMP_SOV_SUMMARY}}` | `{{SOV_DELTA_OR_NA}}` | `N/A` if Tier 3 lacks competitor data |
| **Observable Advocacy Score** *(Optional Proxy)* | `{{ADVOCACY_SCORE_OR_NA}}` | `{{ADVOCACY_DELTA_OR_NA}}` | Suppress (`N/A — sample too small`) if `n < 30`; tag `Low Confidence` if `30 ≤ n < 100` |

- **Advocacy Proxy Breakdown *(when reported)*:** Tier 1 (recommendations/defense/UGC): `{{T1_COUNT}}` | Tier 2 (saves/shares, or `N/A`): `{{T2_VAL}}` | Tier 3 (organic pos): `{{T3_COUNT}}` | Drag (organic neg): `{{NEG_COUNT}}`.

---

## 3. Data Scope, QA & Caveat Statement

- **Intake Tier:** `Tier 1 (API/MCP)` | `Tier 2 (CSV/Sheet)` | `Tier 3 (Manual/Low-Cost Scrape)`
- **Row Funnel:** Raw `{{RAW_ROWS}}` → Deduped `{{DEDUPED_ROWS}}` → Excluded Noise `{{NOISE_COUNT}}` (`{{NOISE_PCT}}%`) → Analyzed Organic Baseline `{{ORGANIC_N}}`
- **Emoji-Only & Spillover:** `emoji_only` rows `{{EMOJI_ONLY_COUNT}}` (pre-guarded before language routing) | Non-baseline languages segregated: `{{OTHER_LANG_COUNTS_OR_NONE}}`
- **Privacy Mode:** `Obfuscated (Default: User_XXX / Salted Hash)` | `Opt-In Raw Handles (User-Owned Liability)`
- **Prep Script Status:** `scripts/prep_listening.py` | `skipped (manual/LLM hygiene)`
- **Token / Sampling / Fast-Path Disclosure:** `{{FULL_CENSUS_OR_STRATIFIED_SAMPLE_RULE_AND_TRUNCATION_NOTE}}`
- **Calibration Audit *(Required for Monthly+)*:** Spot-checked `{{SPOT_CHECK_N}}` rows; agreement `{{AGREEMENT_PCT}}`; top overrides: `{{SARCASM_OR_SLANG_OVERRIDES}}`.
- **Mandatory Caveats & Limitations:**
  - **Scope & Data Limitation:** Public-data snapshot only—**not** exhaustive social monitoring. Excludes private/dark social (WhatsApp, DMs, closed groups), deleted posts, and uncaptured platforms. **Engagement is not a proxy for truth** (viral backlash, giveaways, or bot bursts can skew volume).
  - **Tier & Sampling Bias:** `{{TIER_SPECIFIC_BIAS_E.G_OWNED_CHANNEL_SKEW_OR_STRATIFIED_SAMPLE_RULE}}`
  - **Sentiment Labeling Bias:** Automated and LLM-assisted sentiment labels are directional estimates, not ground truth. Misclassification risk is higher on **sarcasm/irony, Jaksel/SEA code-switching, mixed product-aspect comments, and ambiguous emojis** (`emoji_only` rows). Cross-run comparisons require consistent labeling lanes (`Lane A` vs. `Lane B` vs. `Tier 1 vendor`) and human spot-checks.
  - **Advocacy Caveat *(if shown)*:** Measures visible public signals only; excludes the silent majority, dark social shares, and direct sales attribution.

---

## 4. Core Findings & Theme Breakdown *(3–5 Themes Max)*

| Theme | Status | SOV (%) | Net Sentiment | Source Driver | Key Tension / Stakeholder Meaning |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `{{THEME_1}}` | `New` / `Chronic` | `{{SOV_1}}` | `{{NS_1}}` | `{{DRIVER_1}}` | `{{TENSION_1}}` |
| `{{THEME_2}}` | `New` / `Chronic` | `{{SOV_2}}` | `{{NS_2}}` | `{{DRIVER_2}}` | `{{TENSION_2}}` |
| `{{THEME_3}}` | `New` / `Chronic` | `{{SOV_3}}` | `{{NS_3}}` | `{{DRIVER_3}}` | `{{TENSION_3}}` |

---

## 5. Sentiment Samples *(2–3 Exact Quotes per Polarity)*

- **Positive**
  - `{{ID_P1}}` (`{{PLATFORM}}`): "{{EXACT_QUOTE_P1}}"
  - `{{ID_P2}}` (`{{PLATFORM}}`): "{{EXACT_QUOTE_P2}}"
- **Neutral**
  - `{{ID_N1}}` (`{{PLATFORM}}`): "{{EXACT_QUOTE_N1}}"
  - `{{ID_N2}}` (`{{PLATFORM}}`): "{{EXACT_QUOTE_N2}}"
- **Negative** *(include sarcasm/irony tags where applicable)*
  - `{{ID_NG1}}` (`{{PLATFORM}}`): "{{EXACT_QUOTE_NG1}}"
  - `{{ID_NG2}}` (`{{PLATFORM}}`): "{{EXACT_QUOTE_NG2}}"

---

## 6. Content Benchmark

- **Top 3 Brand Posts:**
  1. `{{POST_REF_OR_URL_1}}` — `{{METRIC_SUMMARY_1}}` — *Why it worked / failed:* `{{NOTE_1}}`
  2. `{{POST_REF_OR_URL_2}}` — `{{METRIC_SUMMARY_2}}` — *Why it worked / failed:* `{{NOTE_2}}`
  3. `{{POST_REF_OR_URL_3}}` — `{{METRIC_SUMMARY_3}}` — *Why it worked / failed:* `{{NOTE_3}}`
- **Competitor Benchmark (Top 2 Posts × 3 Competitors Default):**
  - `{{COMP_1}}`: `{{POST_A}}` | `{{POST_B}}` — *Takeaway:* `{{COMP_1_TAKEAWAY}}`
  - `{{COMP_2}}`: `{{POST_A}}` | `{{POST_B}}` — *Takeaway:* `{{COMP_2_TAKEAWAY}}`
  - `{{COMP_3}}`: `{{POST_A}}` | `{{POST_B}}` — *Takeaway:* `{{COMP_3_TAKEAWAY}}`
  - *(If unavailable in Tier 3, state `Omitted — competitor exports not provided`.)*

---

## 7. Category Radar & External Pulse *(Optional / Web-Enriched Only)*

- If live search/browsing is unavailable or this is a comment-only export without external clippings, write literally:
  `Skipped — live web context unavailable`
- Otherwise list verified cultural moments, regulatory/PR shifts, or category news with source dates and URLs (never infer from comments alone).

---

## 8. Risk & Escalation Watchlist *(Conditional: Ad-Hoc, DAR, or Spikes)*

- **{{SEVERITY_HIGH_MED_LOW}} — {{RISK_TITLE}}:** Trigger (`{{VOLUME_OR_SENTIMENT_SPIKE}}`), affected SKU/channel (`{{SCOPE}}`), recommended owner (`{{TEAM}}`), immediate containment (`{{ACTION}}`).

---

## 9. Prioritized Actionables (`Start / Stop / Continue`)

| Bucket | Action / Decision | Trigger / Evidence | Owner | Target Shift | Monitor / Re-Run Trigger |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Start** | `{{START_ACTION}}` | `{{THEME_OR_GAP}}` | `{{OWNER}}` | `{{TARGET_SHIFT}}` | `{{RE_RUN_CONDITION}}` |
| **Stop** | `{{STOP_ACTION}}` | `{{WASTE_OR_BACKLASH}}` | `{{OWNER}}` | `{{TARGET_SHIFT}}` | `{{RE_RUN_CONDITION}}` |
| **Continue** | `{{CONTINUE_ACTION}}` | `{{PROVEN_DRIVER}}` | `{{OWNER}}` | `{{TARGET_SHIFT}}` | `{{RE_RUN_CONDITION}}` |
