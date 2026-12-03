# State landfill inventories (retrieved 2026-12-03)

| File | State | Publisher / source | URL | Notes |
|---|---|---|---|---|
| `epa_lmop_composite_2024-09.xlsx` | all | EPA Landfill Methane Outreach Program (LMOP) database, composite file | https://www.epa.gov/system/files/documents/2024-09/lmopcompositedata.xlsx | Latest file EPA links (Sept 2024 data). MSW landfills only; GHGRP ID = `epa_facility_id`. Not exhaustive (EPA says so). |
| `az_adeq_municipal_landfills.json` | AZ | ADEQ (AZURITE), ArcGIS layer "Municipal Landfills" | https://services.arcgis.com/SzoH1oFM2apCSkx3/ArcGIS/rest/services/Landfills/FeatureServer/0 | 43 MSW landfills (42 active). azdeq.gov web pages block automated access (Cloudflare). |
| `az_adeq_nonmunicipal_landfills.json` | AZ | ADEQ, ArcGIS layer "Non-Municipal Landfills" | https://services.arcgis.com/SzoH1oFM2apCSkx3/ArcGIS/rest/services/Landfills/FeatureServer/1 | 19 non-MSW landfills (excluded as industrial/non-MSW). |
| `nv_ndep_solid_waste_facilities.html` | NV | NDEP Bureau of Sustainable Materials Management, "Solid Waste Facilities" (list as of 2025) | https://ndep.nv.gov/land/waste/solid-waste/facilities | Excludes Clark and Washoe Counties (they permit their own); those come from LMOP. |
| `ut_deq_municipal_disposal_and_transfer.csv` | UT | Utah DEQ DWMRC list "Municipal Waste Disposal and Transfer Stations" (public Google Sheet linked from DEQ) | https://deq.utah.gov/waste-management-and-radiation-control/solid-waste-facility-permits | Classes I, II, V and transfer stations. |
| `ut_deq_closed_facilities.csv` | UT | Utah DEQ DWMRC list "Closed Facilities" (public Google Sheet linked from DEQ) | same page | 466 closed facilities, many pre-1993 town dumps. |
| `or_landfills_hifld_from_deq_2019.json` | OR | HIFLD "Solid Waste Landfill Facilities", Oregon subset; records cite the Oregon DEQ permitted-facilities list (May 2019) | https://services1.arcgis.com/CD5mKowwN6nIaqd8/ArcGIS/rest/services/Landfills_in_Oregon/FeatureServer/0 | Third-party copy of a 2019 DEQ list; DEQ's current list is only in its online permit search. |
| `wa_ecology_disposal_by_facility_2024.xlsx` | WA | WA Ecology "Solid waste disposal data by facility" 2024 (file updated 24 Feb 2026); downloaded and uploaded by David 2026-12-03 | https://ecology.wa.gov/research-data/data-resources/solid-waste-recycling-data | Tons received in 2024 per facility, grouped as MSW (WAC 173-351), limited purpose, inert, incineration. Lists only facilities that received waste in 2024, so closed landfills come from LMOP. Three Oregon landfills receiving WA waste (Columbia Ridge, Finley Buttes, Wasco) are skipped. No county column; name matches to LMOP that need judgment are in `config/state_list_matches.csv`. |

Not available:
- **ID:** Idaho DEQ publishes no landfill list (its page says Idaho has 6 lined and ~17 unlined MSW landfills; siting by DEQ, operations by health districts). LMOP only.
- **WA:** Ecology's facility list (ecology.wa.gov/solid-waste-facilities-list) returns 403 to automated access (Azure gateway); the disposal-by-facility file above was downloaded by David instead.
- The HIFLD national mirror (maps.nccs.nasa.gov) was unreachable (502).
