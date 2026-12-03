# Coverage report — scale_test — 2026-12-03

*Computed by `pipeline/merge_export.py` from the ledger and result files.*

- Sites in scope: **25**
- Done (result saved, valid disposition): **25**
- Failed — BLOCKED: **0** · not run — PENDING: **0**

| Disposition | Sites |
|---|---|
| SCREENED - NO CURRENT PRIORITY SIGNAL | 4 |
| TIER 1 | 2 |
| TIER 2 | 5 |
| TIER 3 | 14 |

Tier 1+2+3 + no-signal = 25 (eligible screened); + excluded/blocked/pending = 25

- signals.csv rows: 41 · excluded as too old: 7 · kept as judgment call: 9 · contacts.csv rows: 34 · rows rejected by validation: 0

## Excluded – not my territory (1 site)

Other channel managers' sites (`config/excluded_other_cm.txt`). Not researched, not in any site list, and never exported to signals.csv or contacts.csv.

| Site ID | SWIS | Site | Status | Reason |
|---|---|---|---|---|
| 1037 | 19-AA-0052 | Chiquita Canyon Sanitary Landfill | Excluded – not my territory | Chiquita Canyon Sanitary Landfill (Castaic; SWIS 19-AA-0052): other channel manager's site |

Rows dropped at merge because they named one of these sites: 0

## Excluded as too old (7 signals)

Event already passed (bid closed or awarded, construction finished) with no follow-on opportunity. Not in signals.csv; decisions in `config/event_date_review_ca.csv`.

| Site ID | Facility | Signal type | Event date | Why excluded | Source |
|---|---|---|---|---|---|
| 742 | Bakersfield Metropolitan (Bena) Sanitary Landfill | Bid / RFP (incl. municipal) | 2026-05-11 | Bid #26022 closed 5/11/2026; trench-only scope, no wells, condensate or pump work; next-lift bid is an undocumented inference. Site keeps its 2027 RNG signal | https://samsearch.co/gov-explore/sled/trenching-services-in-module-4-of-phase-2-lift-6-at-the-bena-sanitary-landfill/26022 |
| 742 | Bakersfield Metropolitan (Bena) Sanitary Landfill | Bid / RFP (incl. municipal) | 2026-02-17 | Flare procurement closed 2/17/2026; equipment-only, installation excluded, no liquids scope; condensate knockout not documented. Site keeps its 2027 RNG signal | https://samsearch.co/gov-explore/sled/flare-for-landfill/209073 |
| 1000 | Scholl Canyon Landfill | Capital project | 2023-08-29 | Biogas engine plant: substantial completion June 2026 per city timeline; research says main equipment window has likely passed; no liquids scope documented | https://www.glendaleca.gov/government/departments/glendale-water-and-power/projects/biogas-timeline |
| 1038 | Puente Hills Landfill | Bid / RFP (incl. municipal) | 2019 | 2019 on-call contract cycle is over; no pump scope; re-check found no 2024-26 cycle, so a follow-on is undocumented | https://projects.constructconnect.com/details/4602732-landfill-gas-wells-and-header-line-repair-at-various-district-landfills-2019&find_loc=california-90601 |
| 2662 | Mid-Valley Sanitary Landfill | Capital project | 2025-12-16 | Flare station bid closed 12/16/2025 ('Award in Process'); flares/blowers only, no liquids scope documented | https://www.highergov.com/sl/contract-opportunity/ca-landfill-gas-flare-station-at-the-mid-va-58962105/ |
| 3393 | Kirby Canyon Recycling & Disposal Facility | Operational failure | 2025-08-06 | Leachate pump trip/troubleshooting Jul-Aug 2025; no repair or replacement project documented. Pump questions are covered by the site's open watered-in-wells signal | https://www.baaqmd.gov/~/media/files/engineering/title-v-permits/a1812/a1812_kirby_canyon_landfill_012826_2025_b-pdf.pdf?rev=81b3eed304724ee084867cfe1385f8c2&sc_lang=en |
| 3733 | Fink Road Landfill | Capital project | 2025-07-01 | Contract awarded 7/2025 (18 wells, <$1M); research rates it likely built; next GCCS phase not documented. Site keeps its Cell 7 signal | https://www.stancounty.com/bos/minutes/2025/min07-01-25.pdf |

## Kept, judgment call (9 signals)

Event or document date has passed, but a source documents a possible follow-on, so the row was kept (when in doubt, keep). These are in signals.csv; their inferences start with "EVENT PASSED - KEPT AS JUDGMENT CALL". Confirm or reject them when sorting the inbox.

| Site ID | Facility | Signal type | Event date | Why kept |
|---|---|---|---|---|
| 1038 | Puente Hills Landfill | Capital project | 2024-01 | Compressor purchase itself is past (Jan 2024), but the report documents an installed pneumatic-pump fleet: a standing retrofit/replacement opportunity |
| 1038 | Puente Hills Landfill | Other regulatory / compliance | 2013-10-09 | Standing closure/post-closure order with ongoing condensate, LCRS and barrier pumping |
| 1727 | Redwood Landfill | Permit action | 2009-08 | Order still in force (Feb 2024); requires ongoing pumping of leachate from gas wells |
| 2367 | Badlands Landfill | Expansion / new cell | 2025-08-26 | Stage 1 complete (8/2025), but permit covers ~17 stages; next stage is the follow-on |
| 2871 | Sycamore Landfill | Expansion / new cell | 2018-12-12 | Eleven future phases permitted; build-out ongoing |
| 3171 | Cold Canyon Landfill | Expansion / new cell | 2015-07 | Future Modules 10-16 permitted; status unknown, not shown complete |
| 3388 | Newby Island Sanitary Landfill | Permit action | 2005-05-01 | Order still operative; requires pumps in existing and future gas wells (ongoing) |
| 3393 | Kirby Canyon Recycling & Disposal Facility | Capital project | 2025-09-23 | 2025 drilling is past, but the permit authorizes up to 50 new and 103 replacement wells: documented follow-on |
| 3733 | Fink Road Landfill | Other regulatory / compliance | 2024-04-22 | NOV (2024); corrective action and pond status unknown, and intake has since doubled; not shown resolved |

Whole ledger: 542 Site IDs → {'EXCLUDED': 280, 'UNRESOLVED': 141, 'ELIGIBLE': 121}

## Per-site results

| Site ID | Site | Group | Disposition | Scores E/T/R | Signals exported | Too old | Grades (exported) | Contacts | Review date |
|---|---|---|---|---|---|---|---|---|---|
| 2085 | Prima Deshecha Landfill | lead | TIER 1 | 3/4/3 | 3 |  | A:3 | 12 | 2026-12-16 |
| 4702 | Sunshine Canyon Landfill | private · customer | TIER 1 | 4/3/4 | 3 |  | A:3 | 6 | 2027-01-15 |
| 216 | West Contra Costa Landfill | closed | TIER 2 | 3/2/4 | 2 |  | A:2 | 4 | 2027-02-15 |
| 2863 | Otay Landfill | private · customer | TIER 2 | 3/2/3 | 2 |  | A:2 | 2 | 2027-03-01 |
| 3388 | Newby Island Sanitary Landfill | private | TIER 2 | 3/2/3 | 3 |  | A:3 | 5 | 2027-02-15 |
| 3393 | Kirby Canyon Recycling & Disposal Facility | private | TIER 2 | 3/2/3 | 2 | 1 | A:2 | 4 | 2027-02-15 |
| 4033 | Yolo County Central Landfill | municipal | TIER 2 | 3/3/2 | 3 |  | A:2 B:1 | 1 | 2027-03-01 |
| 1000 | Scholl Canyon Landfill | municipal | TIER 3 | 2/2/2 | 1 | 1 | A:1 | 0 | 2027-03-01 |
| 1035 | Lancaster Landfill and Recycling Center | private | TIER 3 | 2/2/2 | 1 |  | A:1 | 0 | 2027-04-05 |
| 1038 | Puente Hills Landfill | closed | TIER 3 | 2/2/2 | 3 | 1 | A:1 B:2 | 0 | 2027-03-01 |
| 1727 | Redwood Landfill | private | TIER 3 | 2/1/3 | 2 |  | A:2 | 0 | 2027-06-01 |
| 2367 | Badlands Landfill | municipal | TIER 3 | 3/3/2 | 2 |  | B:2 | 0 | 2027-01-11 |
| 2368 | Lamb Canyon Landfill | municipal | TIER 3 | 3/2/2 | 2 |  | A:2 | 0 | 2027-01-11 |
| 2662 | Mid-Valley Sanitary Landfill | lead | TIER 3 | 2/2/2 | 2 | 1 | A:1 B:1 | 0 | 2027-02-01 |
| 2868 | Miramar Landfill | municipal | TIER 3 | 2/2/2 | 2 |  | A:1 B:1 | 0 | 2027-03-01 |
| 2871 | Sycamore Landfill | private · customer | TIER 3 | 2/2/2 | 2 |  | A:1 B:1 | 0 | 2027-04-01 |
| 3171 | Cold Canyon Landfill | private · customer | TIER 3 | 2/2/2 | 1 |  | A:1 | 0 | 2027-04-05 |
| 3582 | Recology Hay Road Landfill | private | TIER 3 | 2/2/3 | 1 |  | A:1 | 0 | 2027-04-05 |
| 3733 | Fink Road Landfill | municipal | TIER 3 | 2/2/2 | 2 | 1 | A:1 B:1 | 0 | 2027-03-01 |
| 742 | Bakersfield Metropolitan (Bena) Sanitary Landfill | municipal | TIER 3 | 2/2/2 | 1 | 2 | C:1 | 0 | 2027-03-01 |
| 8 | Vasco Road Landfill | private | TIER 3 | 2/1/3 | 1 |  | A:1 | 0 | 2027-03-01 |
| 1130 | Lopez Canyon Landfill | closed | No signal | 0/0/0 | 0 |  |  | 0 | 2027-04-05 |
| 2093 | Olinda Alpha Landfill | municipal | No signal | 0/0/0 | 0 |  |  | 0 | 2027-12-01 |
| 3954 | Simi Valley Landfill & Recycling Center | private · customer | No signal | 0/0/0 | 0 |  |  | 0 | 2027-04-05 |
| 7 | Altamont Landfill | private · customer | No signal | 0/0/0 | 0 |  |  | 0 | 2027-04-05 |

## Data notes

- 6 of 41 signal rows have a partial or blank `event_date` (e.g. '2026-02', '2019', or no date in the source). Dates are kept as the source gives them rather than invented.
- Grade B rows: the document was identified but could not be opened (blocked host or aggregator listing).

## Hosts that refused the site jobs (limits what could be verified)

- `app.govly.com`: Bakersfield Metropolitan (Bena) SLF
- `avaqmd.ca.gov`: Lancaster Landfill and Recycling Center
- `bidbanana.com`: Prima Deshecha Landfill
- `bidbanana.thebidlab.com`: Prima Deshecha Landfill
- `bioenergyinternational.com`: West Miramar Sanitary Landfill
- `ceqanet.lci.ca.gov`: Fink Road Landfill, Otay Landfill, Recology Hay Road, Sycamore Landfill
- `cityclerk.lacity.org`: Lopez Canyon Sanitary Landfill
- `dpw.lacounty.gov`: Puente Hills Landfill, Sunshine Canyon City/County Landfill
- `epa.gov`: Altamont Landfill & Resource Recovery
- `file.lacounty.gov`: Puente Hills Landfill
- `geotracker.waterboards.ca.gov`: Newby Island Sanitary Landfill
- `glendaleaz.gov`: Scholl Canyon Landfill
- `lacsd.org`: Puente Hills Landfill, Scholl Canyon Landfill
- `media.rivcocob.org`: Lamb Canyon Sanitary Landfill
- `ocagendaext.oc.gov`: Prima Deshecha Landfill
- `oclandfills.com`: Olinda Alpha Landfill, Prima Deshecha Landfill
- `planning.lacity.gov`: Sunshine Canyon City/County Landfill
- `planning.lacounty.gov`: Sunshine Canyon City/County Landfill
- `projects.constructconnect.com`: Puente Hills Landfill, Yolo County Central Landfill
- `public.destinyhosted.com`: Yolo County Central Landfill
- `pw.lacounty.gov`: Puente Hills Landfill, Sunshine Canyon City/County Landfill
- `rcwaste.org`: Lamb Canyon Sanitary Landfill
- `rcwaste.rivco.gov`: Lamb Canyon Sanitary Landfill
- `rmadocs.venturacounty.gov`: Simi Valley Landfill & Recycling Center
- `samsearch.co`: Bakersfield Metropolitan (Bena) SLF, Scholl Canyon Landfill
- `sanitation.lacity.gov`: Lopez Canyon Sanitary Landfill
- `sbosg.info`: Newby Island Sanitary Landfill
- `sdapcd.org`: West Miramar Sanitary Landfill
- `stancounty.com`: Fink Road Landfill
- `waga-energy.com`: Bakersfield Metropolitan (Bena) SLF
- `wm.com`: Redwood Landfill, Simi Valley Landfill & Recycling Center
- `ww2.arb.ca.gov`: Altamont Landfill & Resource Recovery
- `www.aqmd.gov`: Lamb Canyon Sanitary Landfill, Puente Hills Landfill
- `www.baaqmd.gov`: Newby Island Sanitary Landfill, Vasco Road Sanitary Landfill
- `www.environmental-expert.com`: Puente Hills Landfill
- `www.epa.gov`: Altamont Landfill & Resource Recovery, Redwood Landfill
- `www.glendaleaz.gov`: Scholl Canyon Landfill
- `www.glendaleca.gov`: Scholl Canyon Landfill
- `www.highergov.com`: Scholl Canyon Landfill
- `www.kerncounty.com`: Bakersfield Metropolitan (Bena) SLF
- `www.lacsd.org`: Puente Hills Landfill
- `www.mitchellwilliamslaw.com`: Altamont Landfill & Resource Recovery
- `www.ourair.org`: Simi Valley Landfill & Recycling Center
- `www.rcwaste.org`: Lamb Canyon Sanitary Landfill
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
