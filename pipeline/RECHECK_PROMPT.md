# Re-check job instructions (one site per job)

Use this when a site's sources were blocked during its first screening and are now reachable.
Follow everything in `pipeline/SITE_JOB_PROMPT.md`, plus these rules:

1. Read the site's current `ca/results/<site_id>.json` (the v1 copy is in `ca/results/history/`).
2. For every grade B or C signal, and every blocked source in `limitations`, open the primary document now
   (curl fallback per the "Fetching documents" section). Allowed hosts are listed in `config/source_hosts.csv`.
3. For each finding, record one of: confirmed (upgrade to grade A, with the primary URL as `source_url`), corrected
   (state what changed), or still unverified (keep it at B and say why).
4. Re-score and re-tier the site, and run the Section 21 audit again. The tier can go up or down; don't keep a tier
   the evidence no longer supports.
5. Add any engineering or operations contacts named in the newly opened documents (Tier 1–2 only; Unverified).
6. Overwrite `ca/results/<site_id>.json` in the same schema. Add a `recheck` object:
   {"date": "2026-12-02", "previous_disposition": "...", "changes": ["..."], "still_unverified": ["..."]}.
7. Reply with one line (site_id, old tier → new tier, what changed), then a short list of the changes.
