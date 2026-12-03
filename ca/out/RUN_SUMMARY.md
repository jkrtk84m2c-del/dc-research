# California 25-site scale test: summary

*2026-12-02 · Method: `CLAUDE.md` procedure — Stage 0 in code, statewide feeds first, one job per site, merge and coverage in code.
Updated the same day after re-checking 5 sites against primary sources.*

## Result
- **Coverage: 25 / 25 sites done, 0 failed, 0 blocked** (computed by `pipeline/merge_export.py`; see `coverage_report.md`).
- **Tiers:** 2 Tier 1 · 5 Tier 2 · 14 Tier 3 · 4 no current signal.
- **Import files:** `signals.csv` (41 rows) and `contacts.csv` (34 rows, all research-found and Unverified). 0 rows fail the CRM v1.2 checks.
- **Excluded as too old: 7 signals** (event already passed, no follow-on opportunity): Bena trenching bid and flare purchase, Scholl Canyon biogas plant, Puente Hills 2019 on-call contract, Mid-Valley flare station bid, Kirby Canyon 2025 leachate-pump trip, Fink Road 2025 GCCS expansion. Listed with reasons in `coverage_report.md`; every past-dated row's keep/exclude decision is in `config/event_date_review_ca.csv`. No site lost all its signals, so no tier changed.
- **Kept, judgment call: 9 signals** whose date has passed but a source documents a follow-on (standing Water Board orders, permitted future phases, Kirby Canyon's well permit, Puente Hills' pneumatic pumps, Fink Road's unresolved violation notice). They are in `signals.csv` with inferences starting "EVENT PASSED - KEPT AS JUDGMENT CALL" and listed in `coverage_report.md`. Confirm or reject them when sorting.
- **Excluded – not my territory:** Chiquita Canyon Landfill (Castaic), another channel manager's site. Not researched; no signals or contacts; listed in `coverage_report.md`.
- **Stage 0 (whole state):** 542 sites → 280 excluded, 121 eligible, 141 closed needing the gas-system check.

## Re-checks after opening blocked sources (v1 copies in `ca/results/history/`)
| Site | Before → after | Grades | What changed |
|---|---|---|---|
| Sunshine Canyon (customer) | Tier 2 → **Tier 1** | → all A | SCAQMD Hearing Board record (Apr 2026): 286 pneumatic pumps dewatering gas wells, 25 Lorentz electric pumps on order, >300 pumps needed for the "Legacy Damage" area; proposed order condition benchmarks pumps against Lorentz |
| Prima Deshecha | Tier 1 → **Tier 1** | B → all A | Zone 4 Phase A gas header award to Sukut ($6.79M) on the 12/1/2026 Board agenda; scope includes condensate sumps, condensate and compressed-air piping; OCWR project manager identified |
| Newby Island | Tier 3 → **Tier 2** | → all A | Water Board permit requires leachate pumps in gas wells (more each year until leachate drops); BAAQMD order requires full gas-system automation |
| Lamb Canyon | Tier 2 → **Tier 3** | B → A | Gas-well contract specs contain no pumps or sumps; only bid rejected 10/6/2026, re-bid 11/3/2026 |
| Puente Hills | Tier 2 → **Tier 3** | still B | LACSD's website blocks automated access, so the 2024 pump report couldn't be read; gas-well dewatering is unconfirmed |

## Customer sites in the test
6 of the 25 are existing customers: Sunshine Canyon (Tier 1), Otay (Tier 2), Sycamore, Cold Canyon (Tier 3), Altamont and Simi Valley (no signal). For these, signals are account-expansion leads, not new prospects.

## Pursue / investigate
| Site | Tier | Why | Suggested next action |
|---|---|---|---|
| Sunshine Canyon (Republic, **customer**) | 1 | Order-driven dewatering program; 25 Lorentz pumps on order; >300 pumps needed | Ask GM Michael Stewart how the Lorentz pumps perform against the order metrics and whether more are planned; check the CRM first |
| Prima Deshecha (OCWR) | 1 | Header contract awarded/at award with condensate scope; construction not started | Confirm the 12/1 vote; ask OCWR PM Richard Trujillo / Tetra Tech BAS who furnishes condensate pumps and when submittals are due |
| Newby Island (Republic) | 2 | Permit requires pumps in gas wells; automation order | Ask the Water Board for the latest leachate report; ask the site how in-well pumps are specified |
| Kirby Canyon (WM) | 2 | Operator report: 3 watered-in wells (one still open Jan 2026) | Ask how watered-in wells are handled; Jan–Jun 2026 semi-annual report |
| Otay (Republic, **customer**) | 2 | 102 dual-purpose wells recover ~90% of leachate | Account expansion: ask the GM how liquid is lifted from the 102 wells and what is Lorentz today |
| West Contra Costa (Republic, closed) | 2 | Inundated gas wells, leachate mounding (2022 order) | Request the 2022–23 corrective work plan and implementation report |
| Yolo Central (Yolo Co.) | 2 | RNG project includes gas-system upgrades and condensate/leachate piping | Ask who procures the wellfield work |

## What the test taught us (for the statewide run)
1. **Source access was the main limit, and is now largely fixed.** 49 agency, aggregator and operator hosts are pre-approved (`config/source_hosts.csv`). After re-checking, 4 of 5 sites moved to all-grade-A evidence and 3 changed tier.
2. **Some sites block automated access themselves** (LACSD, GeoTracker via Cloudflare, rcwaste.org). These need a manual records request; the pipeline reports them rather than working around them.
3. **Hearing Board and air-district case records are the richest source** (Sunshine Canyon, Newby Island, Kirby Canyon). Add them to the statewide feeds.
4. **Site jobs catch feed errors** (the Glendale, Arizona RFP) and merge QA catches bad values (one invalid signal_type, fixed).
5. **Usage limits:** the re-checks hit the plan's 5-hour limit once and resumed without losing work. A statewide run of about 260 sites will need several sessions or the API option in the design doc.

## Still open
- Badlands: the shared contract row is out of date (bid rejected and re-bid), and its air permit shows leachate and condensate tanks. Worth a re-check.
- Customer list received (16 sites: 10 CA, 6 other states). Eight CA sites were matched by name; please confirm them in `config/customers.csv`.
- Partial `event_date` values (e.g. "2026-02"): confirm the CRM accepts them.
