# Handoff to the CRM Claude Code session: California 25-site research batch

*From: the research session (repo `jkrtk84m2c-del/dc-research`, branch `claude/gallant-mayer-yq3lp4`) · 2026-12-02 · Owner: David Crain*

**Paste everything below the line into the CRM session, and attach or copy the files in this folder.**

---

You are working on David's CRM. The research pipeline has produced a batch of findings for the Signals inbox, and your job is to get them imported cleanly through the CRM's normal import (CRM spec v1.2, Section 6). Follow the steps in order. **Do not import anything until David approves the preview** (procedure step 6: Import → review preview → approve).

## What this batch is

- A **scale test of 25 California landfills**, picked from the CalRecycle inventory, researched one site at a time against public records (EPA, CARB, air districts, Water Boards, county and city boards, CEQA).
- **Not** a full California sweep. The other ~240 eligible sites haven't been researched yet. The 5 pilot sites (El Sobrante, Potrero Hills, Kiefer, Bowerman, Keller Canyon) are not in this batch; they were in the pilot import.
- Results: 2 Tier 1 · 5 Tier 2 · 14 Tier 3 · 4 no current signal (no-signal sites have no signal rows).

## Files in this folder

| File | Rows | Purpose |
|---|---|---|
| `signals.csv` | 41 | **Import file** for the Signals inbox (21 facilities) |
| `contacts.csv` | 34 | **Import file** for contacts (all research-found, all `Unverified`) |
| `site_map.csv` | 25 | Lookup: `facility_name` ↔ SWIS number (`state_facility_id`) ↔ CalRecycle name, tier, customer flag, review date. **Not** for import; use it to match sites |
| `customers.csv` | 16 | David's existing-customer list (10 CA, 6 other states) with match method. Reference only |
| `coverage_report.md` | — | Coverage counted by code: 25/25 done, 0 failed; 7 signals excluded as too old, 9 kept as judgment calls (both listed with reasons) |
| `RUN_SUMMARY.md` | — | Plain-language summary: top sites, re-check results, open items |
| `SHA256SUMS` | — | Checksums. Verify them first: `sha256sum -c SHA256SUMS` |

## Exact formats (already validated against spec v1.2 — 0 rejects)

`signals.csv` columns, in this order:
`facility_name,state,epa_facility_id,state_facility_id,operator,signal_type,event_date,summary,source_url,source_date,evidence_grade,facts,inferences,suggested_disposition,suggested_next_action`

`contacts.csv` columns, in this order:
`name,organization,org_type,title,functional_role,email,email_status,phone,phone_status,facility_name,state,source_url,notes`

`operator` is the parent company as named in the CRM (`WM`, `Republic Services`, `Waste Connections`, `Recology`) or the agency name for public sites. The legal entity (e.g. "Otay Landfill, Inc.") is at the start of `facts` as "Operator legal entity: …". Match accounts on `operator` as given.

Values used (all from the spec): `signal_type` (7 of the 11 values), `evidence_grade` A=31 / B=9 / C=1, `suggested_disposition` Promote=9 / Monitor=32, `email_status`/`phone_status` = `Unverified` or blank, `state` = `CA`.

## Steps

1. **Verify the files.** Run `sha256sum -c SHA256SUMS`. Confirm 41 signal rows and 34 contact rows, and that the headers match the spec exactly. If anything differs, stop and tell David.
2. **Match sites before importing.** For each `facility_name` in `signals.csv`, find the CRM site record. Match on `state_facility_id` (SWIS number) first, then name. Names in this batch are common names ("Miramar Landfill"), which may differ from the CRM's names; `site_map.csv` gives the CalRecycle name for each. List every facility as **matched / new site / ambiguous**. Don't guess on ambiguous ones; ask David.
3. **Flag existing customers.** These 6 batch sites are David's customers: **Sunshine Canyon (Tier 1), Otay (Tier 2), Sycamore, Cold Canyon, Altamont, Simi Valley**. Make sure their signals attach to the existing account and any open deal, so they read as account-expansion leads, not new prospects. Altamont and Simi Valley have no signal rows.
4. **Check for duplicates.** If the CRM already has a signal with the same `facility_name` + `source_url`, report it as a conflict. Don't overwrite. Contacts: same name + facility counts as a duplicate; keep the existing record and report any differing email or phone.
5. **Run the import preview** (new / matched / conflicts) and show David the counts plus anything flagged below. Wait for his approval.
6. **Import on approval.** Every signal row imports as **New**. `suggested_disposition` is a suggestion only; David sorts the inbox himself.
7. **Report back** (format at the end).

## Known data points to check in the preview

- **Too-old signals were removed before export.** 7 signals whose project, bid or event had already passed with no follow-on opportunity are not in `signals.csv`; `coverage_report.md` lists them under "Excluded as too old". Don't re-add them. If the CRM already holds one of them from an earlier package, report it to David rather than deleting it.
- **Judgment-call rows.** 9 rows have `inferences` starting "EVENT PASSED - KEPT AS JUDGMENT CALL: …" (listed in `coverage_report.md` under "Kept, judgment call"). Import them like any other row, as New; David decides on them when sorting.

- **Partial dates.** 6 rows have a partial or blank `event_date` (e.g. `2026-02`, `2019`, or blank where the source gives no date), and 9 have a partial `source_date`. They're kept as the sources give them rather than invented. **Check the CRM accepts them.** If it needs full dates, ask David whether to use the first of the month/year or leave them blank. Don't fill them silently.
- **Long text.** `facts` can run to ~3,900 characters and `summary` to ~710. Check field limits, and report rather than truncate.
- **`epa_facility_id` is blank on every row.** These weren't researched. The SWIS number is in `state_facility_id`.
- **Contacts are research-found.** All are `Unverified` (the CRM maps this to "Unverified (AI-found)"). **Never** mark one Verified; only David does that after confirming. 22 have an email and 21 a phone. Extra numbers are in `notes`. Some contacts are regulators (`org_type` = Regulator), listed for records requests, not sales.
- **One flagged phone.** The Otay GM's phone has an Arizona (623) area code; this is noted in the row's `notes`.
- **`source_url`** is on every signal row (required). For contacts, the CRM saves it into notes.

## Things to tell David when the preview is ready (from the research)

- **Sunshine Canyon (customer, Tier 1):** air district Hearing Board records (Apr 2026) show 286 pneumatic pumps dewatering gas wells, **25 Lorentz electric pumps on order**, and >300 pumps needed. A proposed order condition benchmarks pumps against Lorentz. Check the CRM for the existing Lorentz order before acting.
- **Prima Deshecha (Tier 1):** Zone 4 Phase A gas header award (Sukut, $6.79M) was on the OC Board's 12/1/2026 agenda, with condensate sumps and compressed-air piping in scope. **Its review date is 2026-12-16** (to confirm the vote), the earliest in the batch.
- **Puente Hills** dropped to Tier 3 only because the LACSD website blocks automated access. David can request the Jan 2024 pump report directly.

## Rules

- Never contact anyone. Never decide whether David pursues a deal. Never mark contacts Verified.
- Don't edit the research content (summaries, facts, inferences, grades). If something looks wrong, report it with the row, and David or the research session will fix it at the source.
- Don't change the files in this folder; they're checksummed. Make any transformation in a copy and describe it.

## Report back in this format

```
CRM import — CA 25-site batch — <date>
Files verified: yes/no (checksum result)
Sites: <n> matched · <n> new · <n> ambiguous (list)
Customers linked to accounts: <list>
Signals: <n> new · <n> conflicts (list) · <n> rejected (reason)
Contacts: <n> new · <n> duplicates (list) · <n> rejected (reason)
Date handling: <what the CRM did with partial dates>
Field-length issues: <none / list>
Imported: yes/no (David approved at <time>)
Anything for the research session to fix: <list>
```

Send that report to David; he'll pass fixes back to the research session.
