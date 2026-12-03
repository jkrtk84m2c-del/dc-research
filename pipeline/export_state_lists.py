"""Write states/Draft_Site_Lists_AZ_NV_UT_ID_OR_WA.xlsx: a Summary tab plus one tab per state, from states/<ST>/ledger.csv.
Review copy only; the ledgers are the source of truth. Usage: python pipeline/export_state_lists.py"""
import csv, collections, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
ROOT = pathlib.Path(__file__).resolve().parent.parent
STATES = ["AZ", "NV", "UT", "ID", "OR", "WA"]
SHOW = [("site_id", 16), ("site_name", 38), ("county", 13), ("city", 14), ("status", 12), ("reason", 50),
        ("is_customer", 9), ("lead_note", 30), ("flags", 40), ("operator", 26), ("owner", 26), ("ownership", 10),
        ("waste_in_place_tons", 14), ("wip_year", 8), ("gccs_in_place", 8), ("lfg_wells", 8), ("lfg_projects", 30),
        ("closure_year", 9), ("state_msw_tons", 12), ("state_total_tons", 12), ("lmop_status", 10), ("state_list_status", 12), ("state_class", 14),
        ("epa_facility_id", 12), ("lmop_id", 8), ("state_list_id", 22), ("match_note", 40), ("sources", 36)]
FILL = {"ELIGIBLE": "E2EFDA", "UNRESOLVED": "FFF2CC", "EXCLUDED": "EDEDED"}
wb = Workbook(); ws = wb.active; ws.title = "Summary"
ws.append(["Draft landfill site lists: AZ, NV, UT, ID, OR, WA (Stage 0, DRAFT for review)"]); ws["A1"].font = Font(bold=True, size=13)
ws.append(["Built in code by pipeline/stage0_states.py from EPA LMOP (Sept 2024) + state agency lists; sources in data/states/SOURCES.md."])
ws.append(["ELIGIBLE = research it · UNRESOLVED = short gas/leachate or status check first · EXCLUDED = left out, with the reason."])
ws.append([]); ws.append(["State", "Sites", "Eligible", "Unresolved", "Excluded", "Customers", "Agency list used"])
for c in ws[5]: c.font = Font(bold=True)
src = {"AZ": "ADEQ GIS", "NV": "NDEP list (2025; Clark & Washoe from LMOP)", "UT": "Utah DEQ lists", "ID": "none (LMOP only)",
       "OR": "OR DEQ list 2019 (via HIFLD)", "WA": "Ecology 2024 disposal by facility (uploaded)"}
for ST in STATES:
    rows = list(csv.DictReader(open(ROOT / "states" / ST / "ledger.csv", encoding="utf-8")))
    c = collections.Counter(r["status"] for r in rows)
    ws.append([ST, len(rows), c["ELIGIBLE"], c["UNRESOLVED"], c["EXCLUDED"], sum(r["is_customer"] == "Y" for r in rows), src[ST]])
    t = wb.create_sheet(ST); t.append([k for k, _ in SHOW])
    for i, (k, w) in enumerate(SHOW, 1):
        t.cell(1, i).font = Font(bold=True); t.column_dimensions[t.cell(1, i).column_letter].width = w
    for r in rows:
        vals = [r[k] for k, _ in SHOW]
        for k in ("waste_in_place_tons", "state_msw_tons", "state_total_tons"):
            if r[k]: vals[[c for c, _ in SHOW].index(k)] = int(float(r[k]))
        t.append(vals)
        t.cell(t.max_row, 5).fill = PatternFill("solid", fgColor=FILL[r["status"]])
    t.freeze_panes = "C2"; t.auto_filter.ref = t.dimensions
    t.cell(1, 1).alignment = Alignment(wrap_text=False)
ws.column_dimensions["A"].width = 10; ws.column_dimensions["G"].width = 48
out = ROOT / "states/Draft_Site_Lists_AZ_NV_UT_ID_OR_WA.xlsx"; wb.save(out); print(out)
