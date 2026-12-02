# California 25-site scale test: summary

*2026-12-02 · Method: `CLAUDE.md` procedure — Stage 0 in code, statewide feeds first, one job per site, merge and coverage in code.*

## Result
- **Coverage: 25 / 25 sites done, 0 failed, 0 blocked** (computed by `pipeline/merge_export.py`; see `coverage_report.md`).
- **Tiers:** 1 Tier 1 · 7 Tier 2 · 13 Tier 3 · 4 no current signal. The 3 closed sites all passed the gas/leachate-system eligibility check.
- **Import files:** `signals.csv` (46 rows: 7 suggested Promote, 39 Monitor) and `contacts.csv` (18 rows, all research-found and Unverified). 0 rows failed the CRM v1.2 checks.
- **Stage 0 (whole state):** 542 sites → 280 excluded, 121 eligible, 141 closed needing the gas-system check (pilot had 292 / 125 / 125; the pilot's code wasn't saved, so the difference is reported rather than forced).

## Pursue / investigate
| Site | Tier | Why | Suggested next action |
|---|---|---|---|
| Prima Deshecha (OCWR) | 1 | Zone 4 Phase A gas header in design/bid (bids due 10/12/2026); Tetra Tech BAS design contract amended 8/11/2026; leachate collection in Zone 4 | Confirm award; ask OCWR / Tetra Tech BAS whether the header package includes condensate sumps/pumps |
| Sunshine Canyon (Republic, **customer**) | 2 | 204 dewatering pumps installed in gas wells in H1 2025 (City TAC report, grade B); flare capacity doubled 2/2026 | Account expansion: 2026–27 pump plan, share that is Lorentz, who specifies |
| Kirby Canyon (WM) | 2 | Operator's own 2025 report: 3 wells "watered in"; leachate pump trips shut down the flare | Ask how watered-in wells are handled; get the Jan–Jun 2026 semi-annual report |
| Otay (Republic) | 2 | Water Board: 102 dual-purpose wells recover ~90% of leachate | Ask GM how liquid is lifted from the wells (pump type, count, service) |
| West Contra Costa (Republic, closed) | 2 | Water Board 2022: inundated gas wells, leachate mounding, clogged extraction wells | Request the 2022–23 corrective work plan and implementation report |
| Puente Hills (LACSD, closed) | 2 | Pneumatic pump fleet in gas wells (2024 compressor purchase, grade B) | Ask LACSD for pump count, type and replacement timing |
| Lamb Canyon (+ Badlands) (Riverside Co.) | 2 / 3 | On-call contract for new/replacement gas wells and condensate piping; RFP closed 8/6/2026, award not found | Request bid results and specs (any well pumps or sumps?) |
| Yolo Central (Yolo Co.) | 2 | RNG project includes gas-system upgrades and condensate/leachate piping (target 2028); 4 leachate pump stations | Ask who procures the wellfield work (County, Redtail or SCS) |

## What the test taught us (for the statewide run)
1. **Source access is the main limit.** 21 of 46 signal rows are grade B because the job could not open the primary document (county agendas, bid portals, air-district files). I added 17 hosts during the run; the remaining refused hosts are listed in `coverage_report.md`. Decide before the statewide run: pre-approve a list of agency hosts, or allow wider network access.
2. **Air-district semi-annual gas-system reports are the best operating-problem source** (Kirby Canyon's watered-in wells). Add them to the statewide feeds where districts publish them (BAAQMD Title V files did; SCAQMD/SDAPCD/VCAPCD were blocked here).
3. **Site jobs catch feed errors.** The "Glendale RFP 26-18" in the municipal feed was Glendale, **Arizona** — removed from CA and logged in `leads/out_of_state_leads.md`.
4. **The web-fetch tool fails on some allowed hosts; `curl` works.** The job instructions now say so.
5. **Per-site jobs held their stop rules** (4 clean no-signal results), but several used 7–8 searches when hosts failed.
6. **Contacts are thin for municipal sites.** Most named people come from CEQA notices (planners, not engineers).

## Recommended before the full California run
- Re-check Prima Deshecha, Sunshine Canyon, Puente Hills, Lamb Canyon and Newby Island now that their hosts are open (grade B → A, or tier change).
- Complete `config/customers.txt` (the pilot counted 9 customers; only 2 are listed).
- Confirm whether partial dates ("2026-02", "2019") import cleanly into the CRM's `event_date`.
