# Social Listening Report Brief: RTD Beverage Launch (Sample Fixture)

> **Example Output:** Generated from the 40-row fixture [`examples/sample-comments-id.csv`](sample-comments-id.csv) using `scripts/prep_listening.py --drop-noise` and `templates/report-brief.md`.

---

## 1. Cadence & Metadata

- **Cadence:** `Ad-Hoc`
- **Reporting Window:** `2026-12-18` to `2026-12-21` (UTC)
- **Primary Market & Language Baseline:** `Indonesia (id)` *(with `en`, `ms`, and `emoji_only` spillover segregated)*
- **Brand Context Source:** `Dataset-inferred (fast-path fixture)` | **Fast-Path Used:** `Yes`
- **Sentiment Execution Lane:** `Lane A (Webchat LLM Rubric)` *(cross-checked against fixture `existing_sentiment`)*

---

## 2. Executive Summary & Snapshot Strip

- **Bottom Line (1–2 sentences):** Product taste, "no added sugar" clarity, and campaign tone drive `+21.9%` Net Sentiment across 32 organic rows, but recurring **minimarket stockouts**, **CS slow response**, and **bottle cap leakage** create immediate conversion friction.

| Metric | Current Value | Delta vs. Prior / Baseline | Notes / Guardrail |
| :--- | :--- | :--- | :--- |
| **Net Sentiment** | `+21.9%` (`+21.88%`) | `N/A (Ad-Hoc baseline)` | Formula: `(15 - 8) / (15 + 9 + 8) × 100` |
| **Pos / Neu / Neg Split** | `46.9% / 28.1% / 25.0%` (`15 / 9 / 8`) | `N/A` | Excludes 6 `excluded_noise` rows (`15.79%`) |
| **Top Platform** | `Instagram` (`9` organic rows) | `28.1%` share | Followed by TikTok (`8`), Threads (`8`), X (`7`) |
| **Brand vs. Competitor SOV** | `N/A` | `N/A` | Omitted — fixture contains brand posts only |
| **Observable Advocacy Score** *(Optional Proxy)* | `Low Confidence` (`n = 32`) | `N/A` | `30 ≤ n < 100` — interpret directionally only |

- **Advocacy Proxy Breakdown *(Low Confidence — n = 32)*:** Tier 1 (recommendations/comparisons/repurchase): `4` | Tier 2 (post-level saves/shares present): `196 saves / 75 shares` across 32 rows | Tier 3 (remaining organic pos): `11` | Drag (organic neg): `8`.

---

## 3. Data Scope, QA & Caveat Statement

- **Intake Tier:** `Tier 2 (CSV/Sheet)`
- **Row Funnel:** Raw `40` → Deduped `38` (`2` duplicates removed on `(author_hash, text_clean, post_id)`) → Excluded Noise `6` (`15.79%`: `2` giveaway, `2` tag-a-friend chains, `2` promo/reseller spam) → Analyzed Organic Baseline `32`
- **Emoji-Only & Spillover:** `emoji_only` rows `5` (pre-guarded before language routing) | Non-baseline languages segregated: `en` (`1` detected by stub; `2` English + `1` Malay in manual audit)
- **Privacy Mode:** `Obfuscated (Default: Salted Hash usr_xxxxxxxxxxxx)`
- **Prep Script Status:** `scripts/prep_listening.py` (`--drop-noise`)
- **Token / Sampling / Fast-Path Disclosure:** Full census of the 40-row fixture (`32` organic rows after dedupe + noise drop); fast-path context inferred from dataset.
- **Calibration Audit:** Sarcasm overrides verified on `IG_2026_12_01` (`"Mantap banget nunggu 2 jam..."` and `"Keren sih, rusak hari pertama..."` correctly flagged `negative`).
- **Mandatory Caveats & Limitations:**
  - **Scope & Data Limitation:** Public-data snapshot only—**not** exhaustive social monitoring. Excludes private/dark social (WhatsApp, DMs, closed groups), deleted posts, and uncaptured platforms. **Engagement is not a proxy for truth** (viral backlash, giveaways, or bot bursts can skew volume).
  - **Tier & Sampling Bias:** Tier 2 synthetic/fixture export skewed toward owned-channel comments (`17` `owned_comment`, `11` `earned_mention`, `4` `reply`); competitor SOV is unavailable.
  - **Sentiment Labeling Bias:** Automated and LLM-assisted sentiment labels are directional estimates, not ground truth. Misclassification risk is higher on **sarcasm/irony, Jaksel/SEA code-switching, mixed product-aspect comments, and ambiguous emojis** (`emoji_only` rows). Cross-run comparisons require consistent labeling lanes (`Lane A` vs. `Lane B` vs. `Tier 1 vendor`) and human spot-checks.
  - **Advocacy Caveat:** Measures visible public signals only (`n = 32`, Low Confidence); excludes the silent majority, dark social shares, and direct sales attribution.

---

## 4. Core Findings & Theme Breakdown *(4 Themes)*

| Theme | Status | SOV (%) | Net Sentiment | Source Driver | Key Tension / Stakeholder Meaning |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Taste, Refreshment & Label Clarity** | `Chronic` | `37.5%` (`12/32`) | `+83.3%` | `earned_mention` / `owned_comment` | Strong product-market fit ("worth it", "no added sugar", repurchase intent); new variant noted as slightly too sweet by 1 user. |
| **Stockouts & Retail Availability** | `New` | `15.6%` (`5/32`) | `-60.0%` | `owned_comment` / `reply` | Paid/organic demand is wasted when minimarkets are out of stock ("stoknya zonk terus", "nunggu 2 jam"). |
| **Pricing & Promo Mechanics** | `New` | `12.5%` (`4/32`) | `-50.0%` | `owned_comment` / `earned_mention` | Users push back on forced bundling and inconsistent Alfamart shelf pricing. |
| **Packaging & CS Responsiveness** | `New` | `9.4%` (`3/32`) | `-100.0%` | `owned_comment` / `reply` | Cap leakage in bags and slow CS replies turn product trials into public complaints. |

---

## 5. Sentiment Samples *(Exact Quotes, Obfuscated IDs)*

- **Positive**
  - `usr_73e128ac2940` (`instagram`): "Jujur worth it parah sih, rasanya nggak bikin eneg"
  - `usr_738ea64fb602` (`x`): "Kalau dibanding kompetitor sebelah, ini jauh lebih balance di aftertaste"
- **Neutral**
  - `usr_14fea5f48746` (`instagram`): "Beli di mana ya kalau di Jakarta Timur?"
  - `usr_ea0ad2aac89e` (`threads`): "Varian original aman, tapi yang rasa baru agak kemanisan buat gue"
- **Negative** *(sarcasm/irony tagged)*
  - `usr_a8abdffad08d` (`instagram`, *sarcasm*): "Mantap banget nunggu 2 jam cuma buat dapet stok habis"
  - `usr_abb5a6471468` (`instagram`, *sarcasm*): "Keren sih, rusak hari pertama pas baru dibuka"
  - `usr_f130725dfd54` (`x`): "CS-nya slow respon banget, komplain dari kemarin belum ada balasan"

---

## 6. Content Benchmark

- **Top 3 Brand Posts:**
  1. `TT_2026_12_04` — `8` organic rows, `1,850` views — *Why it worked / failed:* High repurchase & breakfast-occasion resonance, offset by bundling & leakage friction.
  2. `X_2026_12_09` — `7` organic rows, `930` views — *Why it worked / failed:* Strong aftertaste & label-clarity praise; hurt by CS delay complaint.
  3. `IG_2026_12_01` — `9` organic rows, `420` views — *Why it worked / failed:* High taste praise, but stockout sarcasm and tag-a-friend noise diluted comment quality.
- **Competitor Benchmark:**
  - `Omitted — competitor exports not provided in fixture.`

---

## 7. Category Radar & External Pulse

`Skipped — live web context unavailable`

---

## 8. Risk & Escalation Watchlist

- **HIGH — Recurring Stockouts & Damaged Caps:** Trigger (`3` stockout mentions + `2` defect/leakage reports across `IG_2026_12_01`, `TT_2026_12_04`, `TH_2026_12_12`), affected channel (`Modern Trade / Minimarket & E-commerce`), recommended owner (`Supply Chain & QC`), immediate containment (`Audit batch cap seal and pause stock-push ads in out-of-stock regions`).
- **MEDIUM — CS SLA Backlog on X:** Trigger (`usr_f130725dfd54` complaint unanswered >24h), affected channel (`X`), recommended owner (`Customer Care`), immediate containment (`Triage open X mentions within 4-hour SLA`).

---

## 9. Prioritized Actionables (`Start / Stop / Continue`)

| Bucket | Action / Decision | Trigger / Evidence | Owner | Target Shift | Monitor / Re-Run Trigger |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Start** | Pin store-locator / restock status replies on IG & Threads | `5` availability/stockout questions & complaints | `Social & Trade Marketing` | Convert purchase-intent comments into fulfilled retail trips | Re-check stockout SOV `< 5%` in next Weekly run |
| **Stop** | Forcing weird bundle promos over single-unit SKUs | `"Auto skip kalau masih promo bundling aneh begini"` (`TT_2026_12_04`) | `Brand / Promo Ops` | Remove price/bundle friction on TikTok | Track promo-sentiment split after switching to single-SKU offers |
| **Continue** | Highlighting balanced aftertaste & `'no added sugar'` label clarity | `12` positive taste/label mentions across IG, TikTok, X, Threads | `Creative & Content` | Sustain `+21.9%` Net Sentiment baseline | Re-run after next campaign wave (`n ≥ 100` for Standard Confidence) |
