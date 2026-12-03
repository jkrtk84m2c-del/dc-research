# Pipeline (California first)

| Step | Command | AI? |
|---|---|---|
| Stage 0: ledger | `python pipeline/stage0_inventory.py "data/California Waste Sites 11-20-206.csv"` | No |
| Pick 25-site scale test | hand-picked in `config/scale_test_ca.csv`; `python pipeline/select_scale_test.py` checks and marks them | No (check) |
| Stage 0.5: statewide feeds | EPA R9 HOV rulings, CARB LMR, CEQA, county bids → `ca/feeds/*.json` | Yes |
| Stages 1–2: one job per site | writes `ca/results/<site_id>.json` (see `RESULT_SCHEMA.md`) | Yes, one site per job |
| Stage 3: merge + coverage | `python pipeline/merge_export.py --scope scale_test` → `ca/out/` | No |
| Stage 0, other states (draft) | `python pipeline/stage0_states.py` → `states/<ST>/ledger.csv` + `states/STAGE0_SUMMARY.md`; `python pipeline/export_state_lists.py` → review workbook | No |

CRM values are fixed in `crm_spec.py` (spec v1.2). Rows that fail validation go to `ca/out/rejects.csv`; nothing is silently corrected.

## Decisions (2026-12-02, David)
- Evidence grade: A = official primary record; B = aggregator/secondary trade source; C = news, marketing or indirect.
- Scale-test mix: ~12 active private, ~8 active municipal, ~3 closed-with-GCCS, + Mid-Valley and Prima Deshecha; pilot sites left out.
- Existing customer sites are screened too (`config/customers.txt`).
- Research-found contacts are always `Unverified`.
- Stage 0 rules (2026-12-02) give 280 excluded / 121 eligible / 141 closed-check vs the pilot's 292 / 125 / 125. The pilot's Stage 0 code was not saved, so the difference is reported, not forced. Main differences: absorbed sites are excluded (screened under the parent site), industrial-only units are excluded by name, and closed permitted landfills go to closed-check.
- The 25 picks are made by hand (the inventory has no operator field); the operator listed for each is a guess to verify.
- **Too-old signals (2026-12-02, David):** before export, every signal whose `event_date` is blank or already past gets a keep/exclude decision in `config/event_date_review_ca.csv`. Exclude when the project, bid or event has passed (bid awarded, construction finished) and there is no follow-on opportunity. `merge_export.py` leaves excluded rows out of `signals.csv`, lists them in the coverage report under "Excluded as too old", and rejects any past-dated row with no decision. Standing orders, permitted future phases, permits allowing more work, documented installed pump fleets and unresolved problems count as follow-on and are kept; an undocumented, inferred follow-on does not. **When in doubt, keep:** borderline keeps are marked `keep-flag`, exported with inferences starting "EVENT PASSED - KEPT AS JUDGMENT CALL: <reason>", and listed in the coverage report under "Kept, judgment call" for David to confirm. Step 9 (monthly): if David keeps rejecting a kind of flagged row, change the rule to exclude that kind and log the change.
- **Not my territory (2026-12-03, David):** Chiquita Canyon Landfill (Castaic; Site ID 1037, SWIS 19-AA-0052) is another channel manager's site and is excluded from all research. `config/excluded_other_cm.txt` matches it by Site ID, SWIS and name; Stage 0 marks it EXCLUDED with reason "Excluded – not my territory", the merge drops any signal or contact that names it, and the coverage report lists it under "Excluded – not my territory" in every run, whatever the scope. Statewide feed findings for it are removed.
- **Other states, Stage 0 draft (2026-12-03):** AZ, NV, UT, ID, OR, WA lists are built from EPA LMOP (Sept 2024) plus the state agency list where one could be retrieved (`data/states/SOURCES.md`). Rules mirror Process A Section 3: active MSW → ELIGIBLE; closed or conflicting → UNRESOLVED (short check); industrial, C&D, transfer, compost, incinerator, small-class MSW (NV/UT Class II) and very small closed sites without GCCS → EXCLUDED with the reason. A state class exclusion is overridden when LMOP shows GCCS or ≥1M t waste. Manual corrections go in `config/state_overrides.csv` with a source. Every LMOP and state-list record is reconciled to exactly one ledger row. Pending David's review (decisions in `states/STAGE0_SUMMARY.md`).
- **WA source (2026-12-03):** Ecology's site blocks automated access, so David downloaded Ecology's 2024 disposal-by-facility file (`data/states/wa_ecology_disposal_by_facility_2024.xlsx`). Facilities that received MSW in 2024 are ELIGIBLE; limited-purpose, inert and incineration facilities are EXCLUDED. Judgment name matches to LMOP are listed in `config/state_list_matches.csv`.
- **Decisions (2026-12-03, David):** the WA name matches in `config/state_list_matches.csv` are confirmed. The 25 active MSW sites not in EPA LMOP stay ELIGIBLE. Territory export: `python pipeline/export_territory.py` (all in-scope sites, CA + 6 states, excluding "not my territory").
