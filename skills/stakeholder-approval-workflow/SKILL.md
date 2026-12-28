---
name: stakeholder-approval-workflow
description: Eliminates chaotic multi-department feedback loops, conflicting comments, silent vetoes, and stale version edits during campaign and creative approvals. Uses ALIGNED (Articulate, Lock, Identify, Guide, Name, Escalate, Document) with an explicit veto hierarchy and version-control discipline.
version: 1.0.0
---

# Stakeholder Approval Workflow (`ALIGNED`)

Reach for this skill whenever a brief, script, key visual, deck, or campaign asset enters multi-stakeholder review—especially when comments contradict each other across departments, Legal/QC holds silent veto power, or teams lose track of which version is actually approved.

**When NOT to use this skill:**

- Do **not** use to evaluate pre-launch campaign strategy, benchmarks, or funnel metrics — use `campaign-funnel-evaluation` (`SEARCH`).
- Do **not** use to summarize post-campaign performance data — use `performance-reporting-memo` (`BRIDGE`).
- Do **not** use for rewriting a single standalone email with no multi-stakeholder review or sign-off tracking.

To keep reviews fast and defensible, this skill uses the **ALIGNED** structure:

- **A — Articulate the ask:** State the exact asset, decision needed, and deadline (with timezone) upfront.
- **L — Lock the version:** Stamp a single canonical version ID and source link so reviewers never mark up stale drafts.
- **I — Identify reviewers & veto power:** Separate **Approvers (veto)**, **Consulted (advisory)**, and **Informed (FYI)**.
- **G — Guide feedback scope:** Tell each stakeholder *what* to review (e.g., Legal checks claims; Creative checks tone)—preventing scope creep.
- **N — Name conflicts explicitly:** Surface contradictory feedback side-by-side instead of silently blending them into a watered-down compromise.
- **E — Escalate cleanly:** Define the single tie-breaker and cut-off path when Round 2+ feedback stalls.
- **D — Document sign-off:** Record every approval, exception, and condition in one permanent audit log.

---

## Mandatory Guardrails (Hard Stops)

1. **Zero Silent Vetoes or Assumed Approvals:** Silence after a deadline is **never** approval. Always flag unanswered required reviewers as `PENDING` or `BLOCKED`.
2. **Version Integrity:** Refuse to merge comments referencing different draft numbers without flagging a **Version Conflict** first.
3. **Preserve Non-Negotiable Veto Hierarchy:** Legal/regulatory compliance and brand-safety/QC redlines cannot be overruled by speed, trend pressure, or creative preference.
4. **No Mushy Compromises:** When two stakeholders contradict each other, present both comments verbatim with their **role/veto status** and force an explicit decision option—never silently average them together.

---

## Step 1: Intake & Context Check

- **Hard-block inputs:** Draft/asset being reviewed and the raw feedback/comments (or requested review roster). Ask concisely if missing.
- **Shared Context Reference:** Reference `../references/context-intake.md` for PII/NDA sanitization, regulatory jurisdiction, timezone, and post-hoc inquiry rules—especially before Legal or Proposal Sender veto checks. *(Inline fallback if unavailable: keep unconfirmed context in one compact **Assumptions & Gaps** note and close with up to 3 clarifying questions.)*
- **Default Roster (FMCG / Enterprise — customizable):**
  - *Marketing / Brand Lead* (objective & tone)
  - *Legal / Regulatory* (claims, compliance, labeling — **Veto**)
  - *Corporate Communications* (reputation & public risk — **Veto**)
  - *Production / QC* (feasibility, specs, brand standards — **Veto**)
  - *Commercial / Business Dev* (offer, pricing, channel fit)

---

## Step 2: Structured Output

Always deliver the review synthesis in four clean parts:

1. **Review Header (`A` + `L`):** Canonical Version ID, exact decision requested, review deadline (with timezone), and round number (`Round 1` / `Round 2` / `Final Freeze`).
2. **Consolidated Stakeholder Feedback & Status (`I` + `G`):** Compact table listing `Reviewer / Dept | Role (Veto / Advisory / FYI) | Status (APPROVED / CHANGES / PENDING / BLOCKED) | Key Feedback`.
3. **Conflict Resolution & Escalation (`N` + `E`):** List contradictory comments side-by-side, state who holds veto authority, and propose **1 clear decision path** for the tie-breaker.
4. **Action Checklist & Sign-Off Log (`D`):** Concrete edits mapped by owner, explicit conditions to unlock final approval, and a clean audit-log block.
   - **Next-Step Handoff:** Once all veto holders are `APPROVED` and the campaign goes live, use **`performance-reporting-memo` (`BRIDGE`)** for post-launch reporting.
