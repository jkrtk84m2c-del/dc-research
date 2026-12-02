# Pipeline (California first)

| Step | Command | AI? |
|---|---|---|
| Stage 0: ledger | `python pipeline/stage0_inventory.py "data/California Waste Sites 11-20-206.csv"` | No |
| Pick 25-site scale test | `python pipeline/select_scale_test.py "data/California Waste Sites 11-20-206.csv"` | No |
| Stage 0.5: statewide feeds | EPA R9 HOV rulings, CARB LMR, CEQA, county bids → `ca/feeds/*.json` | Yes |
| Stages 1–2: one job per site | writes `ca/results/<site_id>.json` (see `RESULT_SCHEMA.md`) | Yes, one site per job |
| Stage 3: merge + coverage | `python pipeline/merge_export.py --scope scale_test` → `ca/out/` | No |

CRM values are fixed in `crm_spec.py` (spec v1.2). Rows that fail validation go to `ca/out/rejects.csv`; nothing is silently corrected.

## Decisions (2026-12-02, David)
- Evidence grade: A = official primary record; B = aggregator/secondary trade source; C = news, marketing or indirect.
- Scale-test mix: ~12 active private, ~8 active municipal, ~3 closed-with-GCCS, + Mid-Valley and Prima Deshecha; pilot sites left out.
- Existing customer sites are screened too (`config/customers.txt`).
- Research-found contacts are always `Unverified`.
