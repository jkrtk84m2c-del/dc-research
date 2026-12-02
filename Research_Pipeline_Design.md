# Territory Research Pipeline — Design

*Version 0.1 · 2026-11-30 · Companion to `CRM_v1_Spec.md`*

## 1. Why the ChatGPT approach failed

The California prompt (Process A) is a strong **research design**. It failed because it asked **one chat to be the whole system**:

- ~175 eligible sites × several searches each = well over a thousand searches and document reads in one conversation.
- The ledger (every site's status) lived only in the chat, so once the conversation filled up, the work stalled at 5–6 sites and couldn't resume.
- No step saved results to disk as it went.

This isn't fixed by a better prompt. It's an **orchestration** problem: the list, the loop and the saved results must live in code and files; the AI should only ever research **one site at a time** in a fresh, short session.

## 2. Design

```
Inventory file (CSV)  ──►  Eligibility filter (code, no AI)
                                  │
                                  ▼
                     Ledger file (one row per site, status = PENDING)
                                  │
            ┌─────────────────────┼─────────────────────┐
            ▼                     ▼                     ▼
   Site job (1 site)      Site job (1 site)      Site job (1 site)    ← run in parallel batches
   fresh session,         saves JSON result      saves JSON result
   saves JSON result      immediately            immediately
            └─────────────────────┼─────────────────────┘
                                  ▼
                  Merge step (code) → signals.csv, contacts.csv,
                  ledger.csv, coverage report
                                  ▼
                           CRM import (M4)
```

### Stage 0 — Inventory (once per state, no AI)
- Load the state inventory file (e.g., `California Waste Sites 11-20-206.csv`) and equivalent lists for AZ, NV, UT, ID, OR, WA.
- Code applies the eligibility rules from Process A Section 3 (status, archived flags, activity type, the Chiquita Canyon exclusion). Ambiguous sites go to a short AI eligibility check.
- Output: `ledger.csv` with every site and status PENDING / EXCLUDED (with reason).

### Stage 0.5 — Statewide feeds first (added after the pilot)
Before site-by-site research, sweep sources that cover many sites at once and attach findings to sites:
- **EPA Region 9 higher-operating-value (HOV) rulings** on hot gas wells — name wells, liquids problems, EPA-recommended fixes and the operator's engineers. Covers CA, AZ, NV (EPA Region 10 for OR, WA, ID).
- **CARB Landfill Methane Regulation** enforcement and notices (California).
- **County board agendas and public bid sites** for municipal landfills (Goal 1 / Goal 4 path).
- **CEQA notices** (California) for RNG plants, expansions and new cells.

### Stage 1 — Screen every eligible site (one AI job per site)
- Each job gets **one site** plus a short screening prompt built from Process A Sections 1, 4–9 and 11 (signals, sources, search terms, evidence classes, temporal check, scores, stop rules).
- Stop rules keep weak sites to a few searches.
- Each job writes `results/<site_id>.json` **as soon as it finishes**. A crash loses at most the sites in flight; re-running skips anything already done.
- Output per site: disposition (Tier 1/2/3, No signal, Blocked), scores, strongest signal, sources with dates, and evidence classes.

### Stage 2 — Deep research on Tier 1 and Tier 2 only (one job per site)
- Process B: decision-makers (role, relationship status, source), project details, the specific next action and opening question, and the records to request (Sections 16–20).
- Adversarial audit (Section 21) runs **inside each site job**, so every result is challenged before it's saved.

### Stage 3 — Merge and export (code)
- Combine results into the CRM import files exactly as defined in `CRM_v1_Spec.md` Section 6: `signals.csv` and `contacts.csv`, with `suggested_next_action` filled in.
- Produce the coverage report from Process A's completion gate (counts must reconcile) — computed by code, not claimed by the AI.
- Ranked summary (top 5, pursue / investigate / monitor) generated from the merged data.

### Stage 4 — Weekly monitoring (scheduled)
- Re-check only: Tier 1–3 sites, sites with a watch trigger date that has arrived, and statewide feeds (bid sites, air-district and board agendas).
- Sites with no signal are re-screened quarterly, not weekly.
- New findings go out as a new `signals.csv` batch for the Signals inbox.

## 3. Where it runs

**Recommended: build it in Claude Code, in the same project as the CRM.**

| Option | How it works | Pros | Cons |
|---|---|---|---|
| **A. Claude Code orchestrates (start here)** | A script manages the ledger; Claude Code researches sites in parallel batches with sub-tasks, each writing its own result file | No separate account; same tool as the CRM build; easy to watch and adjust | Large runs may hit plan usage limits and need several sessions (safe, because progress is saved) |
| **B. Script calls the Claude API directly** | A Python script sends one request per site with web search turned on | Fully unattended; best for scheduled weekly runs | Needs an API account with separate pay-per-use billing |

Start with A for the first California run; move the weekly monitor to B if A's limits get in the way.

## 4. Build order (fits the CRM timeline)

| When | Step | Done when |
|---|---|---|
| Before Dec 7 | **Pilot:** screen 5 California sites end-to-end — **done 2026-11-30** (see `CA_Pilot_Report.md`) | 5 result files, CRM-format CSVs, quality reviewed by David |
| Dec 7–13 | Stage 0 for California; Stage 1 for all eligible CA sites | Coverage report reconciles 100% |
| Dec 14–18 | Stage 2 on CA Tier 1/2; import into CRM (M4) | CA opportunities and contacts in the Signals inbox |
| Dec 19–31 | Stage 0–2 for AZ, NV, UT, ID, OR, WA | Full territory loaded for January 1 |
| January | Stage 4 weekly monitor scheduled | First weekly batch imported |

## 5. Open questions

1. Inventory files for AZ, NV, UT, ID, OR, WA — do you have state lists like the California one, or should Stage 0 build them from EPA LMOP plus state agency lists?
2. Are there other excluded sites besides Chiquita Canyon (other channel managers' accounts)?
3. Existing customer sites (El Sobrante, Sunshine Canyon, etc.) — screen them too, or handle them through account management only?
