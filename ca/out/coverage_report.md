# Coverage report — scale_test — 2026-12-02

*Computed by `pipeline/merge_export.py` from the ledger and result files.*

- Sites in scope: **25**
- Done (result saved, valid disposition): **25**
- Failed — BLOCKED: **0** · not run — PENDING: **0**

| Disposition | Sites |
|---|---|
| SCREENED - NO CURRENT PRIORITY SIGNAL | 4 |
| TIER 1 | 1 |
| TIER 2 | 7 |
| TIER 3 | 13 |

Tier 1+2+3 + no-signal = 25 (eligible screened); + excluded/blocked/pending = 25

- signals.csv rows: 46 · contacts.csv rows: 18 · rows rejected by validation: 0

Whole ledger: 542 Site IDs → {'EXCLUDED': 280, 'UNRESOLVED': 141, 'ELIGIBLE': 121}

## Per-site results

| Site ID | Site | Group | Disposition | Scores E/T/R | Signals | Grades | Contacts | Review date |
|---|---|---|---|---|---|---|---|---|
| 2085 | Prima Deshecha Landfill | lead | TIER 1 | 3/3/3 | 3 | B:3 | 3 | 2027-01-15 |
| 1038 | Puente Hills Landfill | closed | TIER 2 | 3/2/3 | 3 | A:1 B:2 | 0 | 2027-03-01 |
| 216 | West Contra Costa Landfill | closed | TIER 2 | 3/2/4 | 2 | A:2 | 4 | 2027-02-15 |
| 2368 | Lamb Canyon Landfill | municipal | TIER 2 | 3/3/2 | 2 | B:2 | 1 | 2027-01-11 |
| 2863 | Otay Landfill | private | TIER 2 | 3/2/3 | 2 | A:2 | 2 | 2027-03-01 |
| 3393 | Kirby Canyon Recycling & Disposal Facility | private | TIER 2 | 3/2/3 | 3 | A:3 | 4 | 2027-02-15 |
| 4033 | Yolo County Central Landfill | municipal | TIER 2 | 3/3/2 | 3 | A:2 B:1 | 1 | 2027-03-01 |
| 4702 | Sunshine Canyon Landfill | private | TIER 2 | 3/2/4 | 3 | A:2 B:1 | 3 | 2027-03-01 |
| 1000 | Scholl Canyon Landfill | municipal | TIER 3 | 2/2/2 | 2 | A:1 B:1 | 0 | 2027-03-01 |
| 1035 | Lancaster Landfill and Recycling Center | private | TIER 3 | 2/2/2 | 1 | A:1 | 0 | 2027-04-05 |
| 1727 | Redwood Landfill | private | TIER 3 | 2/1/3 | 2 | A:2 | 0 | 2027-06-01 |
| 2367 | Badlands Landfill | municipal | TIER 3 | 3/3/2 | 2 | B:2 | 0 | 2027-01-11 |
| 2662 | Mid-Valley Sanitary Landfill | lead | TIER 3 | 2/2/2 | 3 | A:1 B:2 | 0 | 2027-02-01 |
| 2868 | Miramar Landfill | municipal | TIER 3 | 2/2/2 | 2 | A:1 B:1 | 0 | 2027-03-01 |
| 2871 | Sycamore Landfill | private | TIER 3 | 2/2/2 | 2 | A:1 B:1 | 0 | 2027-04-01 |
| 3171 | Cold Canyon Landfill | private | TIER 3 | 2/2/2 | 1 | A:1 | 0 | 2027-04-05 |
| 3388 | Newby Island Sanitary Landfill | private | TIER 3 | 2/3/2 | 2 | B:1 C:1 | 0 | 2027-01-15 |
| 3582 | Recology Hay Road Landfill | private | TIER 3 | 2/2/3 | 1 | A:1 | 0 | 2027-04-05 |
| 3733 | Fink Road Landfill | municipal | TIER 3 | 2/2/2 | 3 | A:1 B:2 | 0 | 2027-03-01 |
| 742 | Bakersfield Metropolitan (Bena) Sanitary Landfill | municipal | TIER 3 | 2/2/2 | 3 | B:2 C:1 | 0 | 2027-03-01 |
| 8 | Vasco Road Landfill | private | TIER 3 | 2/1/3 | 1 | A:1 | 0 | 2027-03-01 |
| 1130 | Lopez Canyon Landfill | closed | No signal | 0/0/0 | 0 |  | 0 | 2027-04-05 |
| 2093 | Olinda Alpha Landfill | municipal | No signal | 0/0/0 | 0 |  | 0 | 2027-12-01 |
| 3954 | Simi Valley Landfill & Recycling Center | private | No signal | 0/0/0 | 0 |  | 0 | 2027-04-05 |
| 7 | Altamont Landfill | private | No signal | 0/0/0 | 0 |  | 0 | 2027-04-05 |

## Data notes

- 8 of 46 signal rows have a partial or blank `event_date` (e.g. '2026-02', '2019', or no date in the source). Dates are kept as the source gives them rather than invented.
- Grade B rows: the document was identified but could not be opened (blocked host or aggregator listing).

## Hosts that refused the site jobs (limits what could be verified)

- `app.govly.com`: Bakersfield Metropolitan (Bena) SLF
- `aqmd.gov`: Puente Hills Landfill
- `avaqmd.ca.gov`: Lancaster Landfill and Recycling Center
- `bioenergyinternational.com`: West Miramar Sanitary Landfill
- `ceqanet.lci.ca.gov`: Fink Road Landfill, Otay Landfill, Recology Hay Road, Sycamore Landfill
- `cityclerk.lacity.org`: Lopez Canyon Sanitary Landfill
- `dpw.lacounty.gov`: Puente Hills Landfill, Sunshine Canyon City/County Landfill
- `epa.gov`: Altamont Landfill & Resource Recovery
- `glendaleaz.gov`: Scholl Canyon Landfill
- `lacsd.org`: Puente Hills Landfill, Scholl Canyon Landfill
- `oclandfills.com`: Olinda Alpha Landfill
- `planning.lacity.gov`: Sunshine Canyon City/County Landfill
- `projects.constructconnect.com`: Puente Hills Landfill, Yolo County Central Landfill
- `public.destinyhosted.com`: Yolo County Central Landfill
- `pw.lacounty.gov`: Sunshine Canyon City/County Landfill
- `rmadocs.venturacounty.gov`: Simi Valley Landfill & Recycling Center
- `samsearch.co`: Bakersfield Metropolitan (Bena) SLF, Scholl Canyon Landfill
- `sanitation.lacity.gov`: Lopez Canyon Sanitary Landfill
- `sdapcd.org`: West Miramar Sanitary Landfill
- `stancounty.com`: Fink Road Landfill
- `waga-energy.com`: Bakersfield Metropolitan (Bena) SLF
- `wm.com`: Redwood Landfill, Simi Valley Landfill & Recycling Center
- `ww2.arb.ca.gov`: Altamont Landfill & Resource Recovery
- `www.aqmd.gov`: Sunshine Canyon City/County Landfill
- `www.baaqmd.gov`: Vasco Road Sanitary Landfill
- `www.epa.gov`: Altamont Landfill & Resource Recovery, Redwood Landfill
- `www.glendaleaz.gov`: Scholl Canyon Landfill
- `www.glendaleca.gov`: Scholl Canyon Landfill
- `www.highergov.com`: Scholl Canyon Landfill
- `www.kerncounty.com`: Bakersfield Metropolitan (Bena) SLF
- `www.lacsd.org`: Puente Hills Landfill
- `www.mitchellwilliamslaw.com`: Altamont Landfill & Resource Recovery
- `www.ourair.org`: Simi Valley Landfill & Recycling Center
- `www.sandiego.gov`: West Miramar Sanitary Landfill
- `www.sdapcd.org`: Otay Landfill, Sycamore Landfill
- `www.slocleanair.org`: Cold Canyon Landfill, Inc.
- `www.stancounty.com`: Fink Road Landfill
- `www.turlockjournal.com`: Fink Road Landfill
- `www.vcapcd.org`: Simi Valley Landfill & Recycling Center
- `www.wastedive.com`: Olinda Alpha Landfill
- `www.wastetodaymagazine.com`: Bakersfield Metropolitan (Bena) SLF
- `www.westsideconnect.com`: Fink Road Landfill
- `www.wm.com`: Lancaster Landfill and Recycling Center, Redwood Landfill
- `www.yolocounty.gov`: Yolo County Central Landfill
- `www2.calrecycle.ca.gov`: Fink Road Landfill, Simi Valley Landfill & Recycling Center, Vasco Road Sanitary Landfill

*Host list caveat:* some hosts above (www.epa.gov, ceqanet.lci.ca.gov, www.baaqmd.gov, waterboards.ca.gov) failed only in the
web-fetch tool and worked through `curl`; the job still read the document. The list is every host a job named in its limitations.
