# Per-site result file: `ca/results/<site_id>.json`

Each site job writes this file **as soon as it finishes**. The merge step reads only these files.

```json
{
  "site_id": "1234", "swis": "36-AA-0055", "facility_name": "Name as it should appear in the CRM",
  "state": "CA", "epa_facility_id": "", "operator": "", "owner": "", "public_private": "",
  "disposition": "TIER 1 | TIER 2 | TIER 3 | SCREENED - NO CURRENT PRIORITY SIGNAL | EXCLUDED | BLOCKED",
  "eligibility_note": "only for closed/unresolved sites: GCCS/leachate system found or not, with source",
  "blocked_reason": "",
  "scores": {"evidence_strength": 0, "commercial_timing": 0, "technical_relevance": 0},
  "strongest_signal": "", "watch_trigger": "", "review_date": "",
  "searches": [{"query": "", "result": "useful | nothing | blocked"}],
  "documents_read": [{"url": "", "title": "", "date": ""}],
  "signals": [ /* rows in signals.csv format, minus state_facility_id (filled from swis) */ ],
  "contacts": [ /* rows in contacts.csv format; email_status/phone_status = "Unverified" */ ],
  "audit": "Process A s.21 adversarial audit: what was challenged and changed",
  "checked_date": "2026-12-02"
}
```

`facts` holds only VERIFIED CURRENT/HISTORICAL FACT or DOCUMENTED SIGNAL items; `inferences` holds INFERENCE/HYPOTHESIS items. Never move an inference into `facts`.
