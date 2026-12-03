# Territory Research — Operating Procedure

*Version 1.0 · 2026-11-30 · Owner: David Crain*
*Companion docs: `Research_Pipeline_Design.md` (how it's built), `CRM_v1_Spec.md` (import formats, Section 6), `California_Statewide_Prospecting_Process_A_Revised.md` (research rules).*

**Instructions to any AI running this procedure (Claude Code or a scheduled task):** follow these steps in order. Use the Process A research rules for each site. Never contact anyone. Never present an inference as a fact. Never decide whether David pursues a deal. Report any site you could not research as BLOCKED, with the reason.

---

## Cycles

| Cycle | When | Scope | Output to David |
|---|---|---|---|
| **First territory sweep** | December 2026 — California first, then AZ, NV, UT, ID, OR, WA | Every eligible site | Tier 1–2 sites to the Signals inbox; Tier 3 imported as Monitor with review dates |
| **Weekly monitor** | Every Monday morning (scheduled) | Statewide feeds; Tier 1–3 sites; sites whose review date has arrived | New findings since last run only |
| **Quarterly re-check** | Jan / Apr / Jul / Oct | Sites with no signal last time | New findings only |

---

## Steps

### 1. Build each state's site list *(once per state; refresh yearly)*
- **AI:** Load the state inventory (California: CalRecycle SWIS export; other states: EPA LMOP database plus the state agency list). Apply eligibility rules in code. Exclude with a reason; keep existing customers in scope; send ambiguous and closed sites to a short gas/leachate-system check. Verify every site has exactly one status.
- **David:** Provide state lists you have. Confirm exclusions (other channel managers' sites, e.g., Chiquita Canyon) and the existing-customer list. *(~30 min per state)*

### 2. Check statewide sources first
- **AI:** Sweep sources that cover many sites and attach findings to sites:
  - EPA hot-well rulings (higher operating value requests): Region 9 (CA, AZ, NV), Region 8 (UT), Region 10 (OR, WA, ID)
  - State air and solid-waste agency actions (e.g., California's Landfill Methane Regulation)
  - County board agendas and public bid sites (municipal path — Goals 1 and 4)
  - Environmental review notices (California CEQA)
- **David:** —

### 3. Research each site *(one short job per site)*
- **AI:** Apply Process A: high-value sources first, stop rules for weak sites, evidence classification, scores (evidence, timing, relevance), tier, and the adversarial audit. Save each site's result immediately; resume without repeating finished sites.
- **David:** —

### 4. Go deep on Tier 1 and Tier 2
- **AI:** Find decision-makers and engineers (role, source, status = Unverified), project details and stage, records worth requesting, a suggested next action and opening question.
- **David:** —

### 5. Merge and quality check *(code)*
- **AI:** Before export, check each signal's event date. If the project, bid or event has already passed (e.g. a bid already awarded, construction already finished) and no source documents a follow-on opportunity, leave it out of `signals.csv` and list it in the coverage report under "Excluded as too old", with the reason. Standing orders, permitted future phases, permits allowing more work, installed pump fleets and unresolved problems count as follow-on; an inferred follow-on with no source does not. When in doubt, keep the signal, mark it as a judgment call (its inferences start "EVENT PASSED - KEPT AS JUDGMENT CALL: <reason>") and list it under "Kept, judgment call". Record every decision in `config/event_date_review_<state>.csv`.
- **AI:** Produce `signals.csv` and `contacts.csv` in the CRM format; match to existing sites and open deals; produce a coverage report (every site's status, blocked sites with reasons, signals excluded as too old, judgment-call keeps) and a one-screen summary (top sites, counts).
- **David:** Skim the summary, including the too-old exclusions and judgment-call keeps. *(~5 min)*

### 6. Import into the CRM
- **David:** Import → review preview (new / matched / conflicts) → approve. *(~2 min)*

### 7. Sort the Signals inbox — **Monday, ~15 minutes**
- **AI:** Pre-suggests Promote / Monitor / Reject and a next action for each finding.
- **David:** Decide each one:
  - **Promote** → becomes a deal with the suggested next action; confirm or edit it and set a due date.
  - **Monitor** → set a review date.
  - **Reject** → pick a reason.

### 8. Act
- **AI:** Drafts outreach, call plans and meeting briefs on request.
- **David:** Calls, emails, visits. Tap to contact from the CRM, log the result when asked, mark contacts Verified once confirmed.

### 9. Feed results back *(monthly)*
- **AI:** Review reject reasons, disqualifications and outcomes; adjust sources, search terms and scoring; note changes in a short log.
- **David:** — (your reject reasons and logged results are the input)

---

## Accountability

| AI is accountable for | David is accountable for |
|---|---|
| Covering every eligible site, every cycle | Deciding which findings become deals |
| Source and date on every claim; fact vs. inference labeled | Confirming Lorentz application fit |
| Reporting gaps (BLOCKED sites) instead of hiding them | Setting next actions and due dates |
| Suggested next action and opening question | All customer, engineer and partner conversations |
| Finding contacts and marking them Unverified | Verifying contacts before relying on them |
| Import files in the exact CRM format | Importing and sorting the inbox weekly |
| Improving from reject reasons and outcomes | Logging results so the system learns |

## Success measures *(review monthly)*

- 100% of each weekly batch sorted by end of Monday.
- Verified Lorentz-relevant opportunities advanced to engagement per month (north-star metric).
- Share of promoted findings that lead to a real conversation (AI precision).
- Blocked sites trending down.
