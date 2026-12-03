# Site job instructions (one site per job)

You are screening ONE California landfill for LORENTZ liquid-management opportunities (gas-well dewatering,
condensate pumps, leachate/LCRS pumps, level/pressure monitoring, controls). Repo: /home/user/dc-research.

## Read first
- `California_Statewide_Prospecting_Process_A_Revised.md`: apply Sections 1, 4–11, 16 and 21 to THIS site only.
- `pipeline/RESULT_SCHEMA.md`: the exact output file format.
- `pipeline/crm_spec.py`: allowed values. signal_type, evidence_grade, suggested_disposition, org_type,
  functional_role and statuses must be copied EXACTLY from there.
- `ca/feeds/*.json`: statewide findings already gathered. Use any that mention your site. Don't repeat those searches.

## Rules
- Today is 2026-12-02. Apply the temporal safeguard: past "will be completed" dates need proof of completion.
- Budget: about 3–6 web searches plus 1–3 document reads. If the highest-value sources show nothing current,
  stop and record SCREENED - NO CURRENT PRIORITY SIGNAL. Don't pad.
- Record every search and its outcome in `searches`.
- Never present an inference as a fact. `facts` holds only verified/documented items, each with its source;
  `inferences` holds interpretation.
- Elevated temperature alone is NOT liquid loading. A dual-phase well is NOT proof of a pump.
- evidence_grade: A = official primary record (EPA/CARB/air district/water board/CalRecycle/owner/permit/board
  packet); B = aggregator or secondary trade source; C = news, marketing or indirect.
- Each signal row needs a real, specific `source_url` (the document, not a search page) and a `source_date`.
  No URL = no row.
- One signal row per distinct finding (usually 1–3 rows; none for no-signal sites).
- suggested_next_action: one concrete action for David (who to call or what record to request).
- Contacts: only for Tier 1–2 sites, only people named in a source. email_status and phone_status =
  "Unverified" (or blank if there's no email/phone). One email and one phone per row; put extras in notes.
  Contact facility_name must equal the signal facility_name exactly.
- facility_name: use the common site name, e.g. "Altamont Landfill". state = "CA".
  state_facility_id = SWIS number.
- Closed sites: first decide eligibility (an active gas or leachate system, with capital work still possible?).
  If not, disposition EXCLUDED with the reason in eligibility_note.
- If you can't do meaningful screening (sources unreachable, etc.), disposition BLOCKED with blocked_reason.
- Run the Section 21 adversarial audit before saving and summarize it in `audit`.
- Never contact anyone. Never decide whether David pursues a deal.

## Output
Write `/home/user/dc-research/ca/results/<site_id>.json` (valid JSON, one file) as soon as you finish.
Then reply with one line: site_id, disposition, and the strongest signal.

## Note on the statewide feeds (2026-12-02)
Both feed files were built mostly from search-result excerpts, because www.epa.gov, ww2.arb.ca.gov and
ceqanet.lci.ca.gov were blocked at the time. Those hosts are now allowed. Before you rely on a feed finding
for your site, open the source document; if you can't, keep that finding at evidence_grade B and say so.

## Fetching documents (added after batch 1)
- If WebFetch fails on a host, try `curl -sL --max-time 60 -o <scratch>/<name>.pdf "<url>"` via Bash (it goes through the
  session proxy), then read the PDF/HTML from that file. Save downloads ONLY under
  /tmp/claude-0/-home-user/187ccb43-e29e-58d2-9c0f-12d61a912d9a/scratchpad/dl/<site_id>/, never inside the repo.
  To extract PDF text: `pdftotext` if installed, otherwise `python3 -I -c` with pypdf if available, otherwise the Read tool.
- Allowed primary hosts now include www.epa.gov, ww2.arb.ca.gov, ceqanet.lci.ca.gov, files.ceqanet.lci.ca.gov,
  www.baaqmd.gov, (www.)waterboards.ca.gov, ocagendaext.oc.gov, media.rivcocob.org, main.sbcounty.gov.
- List every host that refused you in `limitations` (or in blocked_reason if it stopped the job).

## Event-date check (added 2026-12-02)
For every signal, say in `inferences` whether the project, bid or event has already passed and, if so, what follow-on opportunity remains (next phase, re-bid, standing order, installed pump fleet). If none remains, still record it, but say "PASSED - NO FOLLOW-ON" so the merge-time review can exclude it as too old. Name the source for any follow-on; an inferred follow-on with no source is not enough. If unsure, say so: the review keeps it and flags it for David.

## Not my territory (added 2026-12-03)
Sites in `config/excluded_other_cm.txt` belong to other channel managers (currently Chiquita Canyon Landfill, Castaic, Site ID 1037, SWIS 19-AA-0052). Never research them, and never put a finding, signal or contact for them in a result or feed file. If a source you read for another site is about one of them, ignore that content and say so in `limitations`. The merge drops any row that names them and reports it.
