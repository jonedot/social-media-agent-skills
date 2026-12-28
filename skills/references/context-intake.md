# Shared Context Intake, Inquiry & Redaction Reference

Use this reference alongside `SEARCH` (`campaign-funnel-evaluation`), `ALIGNED` (`stakeholder-approval-workflow`), and `BRIDGE` (`performance-reporting-memo`) to keep outputs grounded in the real market, brand, and operational constraints—without turning intake into a blocking interrogation.

## 1. Before You Paste (Sanitization & Privacy)

Strip or mask sensitive details before sharing documents, exports, or comments with an agent:

- Client/brand codenames, unannounced pricing, NDA-covered terms, and internal URLs.
- Personal data (PII): reviewer emails, phone numbers, addresses, and user handles in pasted comments/DMs.
- If using local spreadsheets or databases, aggregate/mask sensitive columns before uploading rather than pasting raw unredacted tables.

## 2. Market & Operational Context *(Regional Default: Indonesia / SEA)*

- **Source of Truth First:** User-supplied documents, brand guides, and verified local data always override defaults.
- **Region / Country / Area:** When not explicitly stated, default context to **Indonesia / Southeast Asia** (cultural seasonality, platform habits, local regulatory norms) and tag the region as `ASSUMED`. *(Fork/team note: change this default in your fork to match your primary market.)*
- **Language & Code-Switching:** Respect local register and multilingual/code-switching audiences (e.g., Indonesian + English). Preserve verbatim quotes in their original language with a brief English gloss when stakeholders need it.
- **Currency, Budget Tier & Timezone:** Organic-only vs. paid test vs. full launch (with currency, e.g., IDR/USD) and timezone (e.g., WIB/UTC+7) for review deadlines and cut-offs.

## 3. Brand & Audience Context *(High impact for `SEARCH`; supporting context for `BRIDGE`)*

- **Target Audience Profile:** Life stage, behavior, and purchase trigger.
- **Communication Theme:** Active brand/campaign message pillar.
- **Known Signal / Tension / Pain Point:** Real audience friction, objection, or behavioral signal.
- **USP / Proof Point:** What makes the product or offer credibly different.

## 4. Agent Behavior Rules (Post-Hoc Inquiry & Creative Guardrail)

1. **Precedence & non-blocking default:** Skill-level hard-block inputs (such as **Campaign Objective** in `SEARCH` or **Performance Data** in `BRIDGE`) always override this file's non-blocking rule. For optional fields above, never stall—deliver the full output immediately using whatever the user supplied.
2. **Quiet gap tagging:** Avoid sprinkling `[MISSING]` or `[ASSUMED]` badges inside every paragraph. Consolidate unconfirmed inputs into a single compact **Assumptions & Gaps** line or table note (`MISSING`, `ASSUMED`, or `UNVERIFIED`).
3. **Confirm before getting creative:** When proposing creative angles, hooks, or extrapolations beyond the supplied **source of truth**, clearly mark them as `[CREATIVE PROPOSAL — CONFIRM]` and check with the user before locking them in.
4. **Max 3 targeted follow-ups:** Close the response with up to **3 concise clarifying questions**, prioritized strictly by which missing field would most change the verdict, veto call, or next action.
