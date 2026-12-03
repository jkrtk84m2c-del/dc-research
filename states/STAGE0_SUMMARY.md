# Draft site lists: AZ, NV, UT, ID, OR, WA (Stage 0) — 2026-12-03

*Computed by `pipeline/stage0_states.py` from `data/states/` (sources in `data/states/SOURCES.md`). DRAFT: for David to confirm.*

| State | Agency list records | LMOP landfills | Ledger sites | Eligible | Unresolved (check) | Excluded | Customers |
|---|---|---|---|---|---|---|---|
| AZ | 62 | 40 | 73 | 37 | 17 | 19 | 0 |
| NV | 28 | 26 | 34 | 14 | 3 | 17 | 1 |
| UT | 507 | 55 | 513 | 28 | 22 | 463 | 1 |
| ID | none available | 31 | 31 | 20 | 8 | 3 | 0 |
| OR | 51 | 24 | 58 | 24 | 7 | 27 | 3 |
| WA | 45 | 54 | 81 | 14 | 33 | 34 | 1 |
| **Total** | | | **790** | **137** | **90** | **563** | **6** |

## Largest sites in scope (by waste in place, EPA LMOP)

| State | Site | Status | Owner / operator | Waste in place (t) | GCCS | Customer |
|---|---|---|---|---|---|---|
| AZ | Butterfield Station Landfill | ELIGIBLE | WM | 44,000,640 (2022) | Yes |  |
| AZ | Northwest Regional Landfill | ELIGIBLE | WM | 25,268,077 (2022) | Yes |  |
| AZ | Los Reales Landfill | ELIGIBLE | City of Tucson, AZ | 24,816,670 (2022) | Yes |  |
| AZ | Skunk Creek Landfill | UNRESOLVED | City of Phoenix, AZ | 16,125,406 (2005) | Yes |  |
| AZ | Southwest Regional Landfill | ELIGIBLE | Republic Services, Inc. | 16,034,878 (2022) | Yes |  |
| NV | Apex Regional LF | ELIGIBLE | Republic Services, Inc. | 80,704,773 (2022) | Yes | Y |
| NV | Lockwood Landfill | ELIGIBLE | Reno Disposal | 47,296,688 (2022) | Yes |  |
| NV | Sunrise Landfill | UNRESOLVED | Republic Services, Inc. | 18,000,000 (1993) | Yes |  |
| NV | Carson City Landfill | ELIGIBLE | City of Carson City, NV | 5,276,832 | No |  |
| NV | Boulder City LF | ELIGIBLE | Boulder City Disposal | 2,319,518 | No |  |
| UT | Salt Lake Valley Solid Waste Management Facility Class I Landfill | ELIGIBLE | Salt Lake County, UT | 18,194,683 (2022) | Yes |  |
| UT | ECDC Environmental | ELIGIBLE | Republic Services, Inc. | 17,544,397 (2022) | Yes |  |
| UT | Trans-Jordan MSW Landfill | ELIGIBLE | Trans-Jordan Cities, UT | 11,960,942 (2022) | Yes |  |
| UT | Wasatch Regional Landfill | ELIGIBLE | Republic Services, Inc. | 9,778,534 (2022) | Yes | Y |
| UT | Bayview Landfill | ELIGIBLE | Northern Utah Environmental Resource Agency (NUERA) | 5,313,812 (2022) | No |  |
| ID | Ada County Landfill | ELIGIBLE | Ada County, ID | 16,705,122 (2022) | Yes |  |
| ID | Pickles Butte SLF | ELIGIBLE | Canyon County, ID | 6,443,737 (2022) | Yes |  |
| ID | Milner Butte Landfill | ELIGIBLE | Southern Idaho Regional Solid Waste District, ID | 5,332,566 (2022) | Yes |  |
| ID | Fighting Creek Farm Landfill | ELIGIBLE | Fighting Creek Farm Landfill | 3,977,677 (2022) | Yes |  |
| ID | Fort Hall Mine Landfill | ELIGIBLE | Bannock County, ID | 3,885,307 (2022) | Yes |  |
| OR | Columbia Ridge Landfill And Recycling Center | ELIGIBLE | WM | 66,976,355 (2022) | Yes | Y |
| OR | Coffin Butte Landfill | ELIGIBLE | Republic Services, Inc. | 19,735,188 (2022) | Yes |  |
| OR | Riverbend Landfill | UNRESOLVED | WM | 16,676,913 (2022) | Yes |  |
| OR | Finley Buttes Regional Landfill | ELIGIBLE | Waste Connections, Inc. | 15,860,331 (2022) | Yes |  |
| OR | St. Johns LF | UNRESOLVED | Metro, OR | 14,000,000 (1991) | Yes |  |
| WA | Roosevelt Regional Landfill MSW | ELIGIBLE | Republic Services, Inc. | 64,964,161 (2022) | Yes |  |
| WA | Cedar Hills Regional Landfill | ELIGIBLE | King County Solid Waste Division, WA | 44,692,721 (2022) | Yes | Y |
| WA | LRI Landfill | ELIGIBLE | Waste Connections, Inc. | 22,732,671 (2022) | Yes |  |
| WA | Hidden Valley LF | UNRESOLVED | Land Recovery, Inc. (LRI) | 17,425,280 | Yes |  |
| WA | Olympic View Sanitary LF, Inc. (OVSL) | UNRESOLVED | WM | 14,612,441 (2003) | Yes |  |

## Decisions for David

1. **Customer matches:** confirm the matches flagged below (matched by name).
2. **Active MSW sites not in EPA LMOP (25 sites, mostly small rural):** currently ELIGIBLE (Process A includes active MSW landfills). Keep them, or exclude active sites with no LMOP record and no state size class? They would mostly stop at the first source check.
3. **Utah closed sites of unknown class** (old town dumps not in LMOP) are excluded by rule. OK?
4. **Other channel managers' sites** in these states, to add to `config/excluded_other_cm.txt`.
5. **ID:** no agency list could be retrieved (Idaho DEQ publishes none), so Idaho rests on EPA LMOP (Sept 2024). Send a list if you have one. **WA** uses Ecology's 2024 disposal-by-facility file; confirm the three name matches marked 'please confirm' (`config/state_list_matches.csv`).
6. **Status conflicts** (state list active vs LMOP closed, or ties in matching) are UNRESOLVED and listed below; the short check resolves them.

## AZ

Exclusion reasons:

- 19 × ADEQ non-municipal (industrial/non-MSW) landfill

Flagged for David:

- **City Of Glendale Municipal Solid Waste Landfill** (ELIGIBLE): Lead: Glendale RFP 26-18 for LFG O&M (2026), ~82 gas wells and ~20 condensate sumps per RFP 21-01 (leads/out_of_state_leads.md)
- **Los Reales Landfill** (ELIGIBLE): Lead: EPA Region 9 HOV letter for well EW71 (7/7/2026) (leads/out_of_state_leads.md)
- **City Of Chandler Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed with gas collection on record (LMOP): check system still operates and capital work remains
- **Ironwood Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed, GCCS no in LMOP: check for gas/leachate system
- **La Paz County Regional Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed, GCCS no in LMOP: check for gas/leachate system
- **Sierra Estrella Sanitary Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed, GCCS no in LMOP: check for gas/leachate system
- **Skunk Creek Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed with gas collection on record (LMOP): check system still operates and capital work remains
- **Tangerine Road Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed, GCCS no in LMOP: check for gas/leachate system

## NV

Exclusion reasons:

- 8 × Class II: small MSW site, <20 tons/day (NAC 444.571) (also in LMOP, no GCCS and <1M t or no size data)
- 6 × special/hazardous/industrial operation (name)
- 2 × Class II: small MSW site, <20 tons/day (NAC 444.571); post-closure (also in LMOP, no GCCS and <1M t or no size data)
- 1 × Class III: inert industrial waste only (NAC 444.5715)

Flagged for David:

- **Apex Regional LF** (ELIGIBLE): customer match: 'Apex Landfill' (please confirm)
- **Humboldt Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. very small closed site without GCCS on record (LMOP: 174,642 t waste in place, GCCS No)
- **Tonopah Landfill** (EXCLUDED): matched to LMOP 21095 on tonopah; TIE with LMOP 21096 - please confirm

## UT

Exclusion reasons:

- 186 × closed, class unknown, not in EPA LMOP (no record of significant waste mass or GCCS)
- 100 × closed before 10/9/1993, unregulated (pre-Subtitle D dump)
- 62 × Class II: small MSW landfill (Utah class for small facilities); closed
- 23 × Class IVb: industrial or construction/demolition waste
- 20 × not an MSW landfill (Compost)
- 11 × Class IIIb: industrial or construction/demolition waste
- 11 × Class II: small MSW landfill (Utah class for small facilities); closed (also in LMOP, no GCCS and <1M t or no size data)
- 9 × special/hazardous/industrial operation (name)
- 6 × Class II: small MSW landfill (Utah class for small facilities) (also in LMOP, no GCCS and <1M t or no size data)
- 5 × not an MSW landfill (Transfer Station)
- 5 × Class II: small MSW landfill (Utah class for small facilities)
- 5 × not an MSW landfill (Recycling Transfer Station)
- 4 × Class VI: industrial or construction/demolition waste
- 4 × not an MSW landfill (Incinerator (small))
- 3 × not an MSW landfill (Landtreatment Disposal)
- 2 × closed, class unknown, not in EPA LMOP (no record of significant waste mass or GCCS) (also in LMOP, no GCCS and <1M t or no size data)
- 2 × not an MSW landfill (Incinerator (large commercial))
- 1 × very small closed site without GCCS on record (LMOP)
- 1 × Class IVa: industrial or construction/demolition waste
- 1 × Class IIIa: industrial or construction/demolition waste
- 1 × not an MSW landfill (Alternative Infectious Waste Treatment)
- 1 × not an MSW landfill (Incinerator (small commercial))

Flagged for David:

- **Wasatch Regional Landfill** (ELIGIBLE): customer match: 'Wasatch Regional Landfill' (please confirm)
- **Logan City Class I Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed, GCCS no in LMOP: check for gas/leachate system
- **Payson City Landfill Class V and VI** (UNRESOLVED): state list says active, LMOP says closed: check status. very small closed site without GCCS on record (LMOP: 616,029 t waste in place, GCCS No)
- **San Juan County Class I Landfill** (UNRESOLVED): matched to LMOP 1550 on juan, san; TIE with LMOP 1551 - please confirm; state list says active, LMOP says closed: check status. very small closed site without GCCS on record (LMOP: 1,600 t waste in place, GCCS No)
- **Tooele Co.** (UNRESOLVED): matched to LMOP 1561 on tooele (9935.8 km); TIE with LMOP 1562 - please confirm
- **San Juan Co. - Bluff** (EXCLUDED): matched to LMOP 1551 on juan, san; TIE with LMOP 1552 - please confirm

## ID

Exclusion reasons:

- 2 × LMOP record named as a non-municipal site
- 1 × very small closed site without GCCS on record (LMOP)

## OR

Exclusion reasons:

- 17 × DEQ type INDUSTRIAL: not an MSW landfill
- 9 × DEQ type C&D: not an MSW landfill
- 1 × very small closed site without GCCS on record (LMOP)

Flagged for David:

- **Columbia Ridge Landfill And Recycling Center** (ELIGIBLE): customer match: 'Columbia Ridge Landfill' (please confirm)
- **Dry Creek Landfill** (ELIGIBLE): customer match: 'Dry Creek Landfill' (please confirm)
- **Wasco County Landfill** (ELIGIBLE): customer match: 'Wasco County Landfill' (please confirm)
- **Riverbend Landfill** (UNRESOLVED): override status: 'ELIGIBLE' -> 'UNRESOLVED' (Riverbend: LMOP (2024-09) and the 2019 DEQ list say open, but DEQ Solid Waste Permit 345 is titled a closure permit for a closed MSW landfill (title seen in search results 2026-12-03; permit not opened). Check status.); override reason: 'active MSW landfill (OR DEQ 2019 list)' -> 'conflicting status: LMOP/2019 list open vs DEQ closure permit 345 (title only) - check whether closed and GCCS operating' (see status override)

## WA

Exclusion reasons:

- 16 × inert waste landfill (Ecology)
- 10 × limited-purpose landfill (Ecology): industrial/special waste, not MSW
- 4 × very small closed site without GCCS on record (LMOP)
- 3 × limited-purpose landfill (Ecology): industrial/special waste, not MSW (also in LMOP, no GCCS and <1M t or no size data)
- 1 × incinerator / waste-to-energy (Ecology)

Flagged for David:

- **Adams County Regional Landfill and Recycling Center** (ELIGIBLE): matched to LMOP 1605 by config/state_list_matches.csv: LMOP 'Bruce LF' (Adams County Public Works, Adams County) - please confirm
- **Cedar Hills Regional Landfill** (ELIGIBLE): customer match: 'Cedar Hills Landfill' (please confirm)
- **Northside Landfill** (UNRESOLVED): state list says active, LMOP says closed: check status. closed with gas collection on record (LMOP): check system still operates and capital work remains
- **Whitman County Transfer Site and Landfill** (EXCLUDED): matched to LMOP 1655 by config/state_list_matches.csv: LMOP 'Whitman County LF' (Whitman County) - please confirm
- **Yakima Training Center Limited Purpose Landfill** (EXCLUDED): matched to LMOP 1631 by config/state_list_matches.csv: LMOP 'Yakima Firing Center' (US Army; the Yakima Training Center was formerly the Yakima Firing Center) - please confirm
