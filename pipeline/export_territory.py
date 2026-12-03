"""Export every in-scope site in David's territory (CA, AZ, NV, UT, ID, OR, WA) to one workbook + CSV.

In scope = ELIGIBLE or UNRESOLVED in the state ledgers (ca/ledger.csv, states/<ST>/ledger.csv). EXCLUDED sites, including
"Excluded – not my territory", are left out; their counts are on the Summary tab and the full ledgers keep them.
Built in code; nothing is researched or changed here. Usage: python pipeline/export_territory.py
"""
import csv, json, collections, datetime, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from territory import not_mine, LABEL

ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = datetime.date.today().isoformat()
# CalRecycle SWIS numbers start with the county number (01-58, counties in alphabetical order).
CA_COUNTIES = ["Alameda", "Alpine", "Amador", "Butte", "Calaveras", "Colusa", "Contra Costa", "Del Norte", "El Dorado",
               "Fresno", "Glenn", "Humboldt", "Imperial", "Inyo", "Kern", "Kings", "Lake", "Lassen", "Los Angeles", "Madera",
               "Marin", "Mariposa", "Mendocino", "Merced", "Modoc", "Mono", "Monterey", "Napa", "Nevada", "Orange", "Placer",
               "Plumas", "Riverside", "Sacramento", "San Benito", "San Bernardino", "San Diego", "San Francisco", "San Joaquin",
               "San Luis Obispo", "San Mateo", "Santa Barbara", "Santa Clara", "Santa Cruz", "Shasta", "Sierra", "Siskiyou",
               "Solano", "Sonoma", "Stanislaus", "Sutter", "Tehama", "Trinity", "Tulare", "Tuolumne", "Ventura", "Yolo", "Yuba"]
COLS = ["state", "site_id", "site_name", "county", "city", "status", "status_reason", "existing_customer", "research_status",
        "tier", "review_date", "operator", "owner", "ownership", "state_facility_id", "epa_facility_id",
        "waste_in_place_tons", "wip_year", "gccs_in_place", "msw_tons_2024_wa", "lead_or_flag", "latitude", "longitude",
        "sources"]


def ca_rows():
    inv = {}
    for r in csv.DictReader(open(ROOT / "data/California Waste Sites 11-20-206.csv", encoding="utf-8-sig")):
        inv.setdefault(r["Site ID"].strip(), r)
    out, excl = [], collections.Counter()
    for s in csv.DictReader(open(ROOT / "ca/ledger.csv", encoding="utf-8")):
        if s["status"] == "EXCLUDED":
            excl[LABEL if s["reason"].startswith(LABEL) else "other reasons"] += 1; continue
        if not_mine(s["site_id"], s["swis"], s["site_name"]): excl[LABEL] += 1; continue
        res = {}
        if s["result_file"] and (ROOT / s["result_file"]).exists():
            res = json.loads((ROOT / s["result_file"]).read_text())
        cnum = int(s["swis"][:2]) if s["swis"][:2].isdigit() else 0
        i = inv.get(s["site_id"], {})
        out.append(dict(state="CA", site_id=f"CA-{s['site_id']}", site_name=s["site_name"],
                        county=CA_COUNTIES[cnum - 1] if 1 <= cnum <= 58 else "", city="", status=s["status"],
                        status_reason=s["reason"], existing_customer=s["is_customer"],
                        research_status=(s["disposition"] + (f" (checked {s['checked_date']})" if s["checked_date"] else "")) if s["disposition"] else "not yet researched",
                        tier=s["tier"], review_date=res.get("review_date", ""), operator=res.get("operator", ""),
                        owner=res.get("owner", ""), ownership=res.get("public_private", ""), state_facility_id=s["swis"],
                        epa_facility_id=res.get("epa_facility_id", ""), waste_in_place_tons="", wip_year="",
                        gccs_in_place="", msw_tons_2024_wa="", lead_or_flag=s["note"], latitude=i.get("Latitude", ""),
                        longitude=i.get("Longitude", ""), sources="CalRecycle SWIS inventory (11/20/2026 export)"))
    return out, excl


def state_rows(ST):
    out, excl = [], collections.Counter()
    for s in csv.DictReader(open(ROOT / "states" / ST / "ledger.csv", encoding="utf-8")):
        if s["status"] == "EXCLUDED":
            excl[LABEL if s["reason"].startswith(LABEL) else "other reasons"] += 1; continue
        wip = s["waste_in_place_tons"]
        out.append(dict(state=ST, site_id=s["site_id"], site_name=s["site_name"], county=s["county"], city=s["city"],
                        status=s["status"], status_reason=s["reason"], existing_customer=s["is_customer"],
                        research_status=s["disposition"] or "not yet researched", tier=s["tier"], review_date="",
                        operator=s["operator"], owner=s["owner"], ownership=s["ownership"],
                        state_facility_id=s["state_list_id"], epa_facility_id=s["epa_facility_id"],
                        waste_in_place_tons=int(float(wip)) if wip else "", wip_year=s["wip_year"],
                        gccs_in_place=s["gccs_in_place"],
                        msw_tons_2024_wa=int(float(s["state_msw_tons"])) if s["state_msw_tons"] else "",
                        lead_or_flag="; ".join(x for x in (s["lead_note"], s["flags"]) if x),
                        latitude=s["lat"], longitude=s["lon"], sources=s["sources"]))
    return out, excl


def main():
    parts = [("CA", *ca_rows())] + [(ST, *state_rows(ST)) for ST in ["AZ", "NV", "UT", "ID", "OR", "WA"]]
    rows = [r for _, rs, _ in parts for r in rs]
    ids = collections.Counter(r["site_id"] for r in rows)
    assert all(v == 1 for v in ids.values()), "duplicate site ids"
    assert not any(not_mine("", "", r["site_name"]) for r in rows), "a not-my-territory site slipped in"
    outdir = ROOT / "out/territory"; outdir.mkdir(parents=True, exist_ok=True)
    with open(outdir / f"territory_sites_{TODAY}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)

    wb = Workbook(); ws = wb.active; ws.title = "Summary"
    ws.append([f"Sites in David's territory — {TODAY}"]); ws["A1"].font = Font(bold=True, size=13)
    ws.append(["In scope = ELIGIBLE (research it) or UNRESOLVED (short gas/leachate or status check first). Excluded sites are counted here, listed in the ledgers."])
    ws.append(["Draft lists for AZ, NV, UT, ID, OR, WA (Stage 0, 2026-12-03); CA from the CalRecycle inventory, 25 sites researched in the scale test."])
    ws.append([])
    hdr = ["State", "In scope", "Eligible", "Unresolved", "Customers", "Researched", f"Excluded – {LABEL.split('– ')[-1]}", "Excluded – other reasons"]
    ws.append(hdr); [setattr(c, "font", Font(bold=True)) for c in ws[5]]
    tot = collections.Counter()
    for ST, rs, ex in parts:
        c = collections.Counter(r["status"] for r in rs)
        row = [ST, len(rs), c["ELIGIBLE"], c["UNRESOLVED"], sum(r["existing_customer"] == "Y" for r in rs),
               sum(r["research_status"] != "not yet researched" for r in rs), ex[LABEL], ex["other reasons"]]
        ws.append(row); tot.update(dict(zip(hdr[1:], row[1:])))
    ws.append(["Total"] + [tot[h] for h in hdr[1:]]); [setattr(c, "font", Font(bold=True)) for c in ws[ws.max_row]]
    for col, wdt in zip("ABCDEFGH", (10, 10, 10, 11, 10, 11, 26, 22)): ws.column_dimensions[col].width = wdt

    t = wb.create_sheet("Territory sites"); t.append(COLS)
    widths = dict(state=6, site_id=16, site_name=40, county=14, city=14, status=12, status_reason=48, existing_customer=9,
                  research_status=22, tier=6, review_date=11, operator=26, owner=26, ownership=10, state_facility_id=20,
                  epa_facility_id=12, waste_in_place_tons=14, wip_year=8, gccs_in_place=8, msw_tons_2024_wa=12,
                  lead_or_flag=40, latitude=10, longitude=11, sources=34)
    for i, k in enumerate(COLS, 1):
        t.cell(1, i).font = Font(bold=True); t.column_dimensions[t.cell(1, i).column_letter].width = widths[k]
    fill = {"ELIGIBLE": "E2EFDA", "UNRESOLVED": "FFF2CC"}
    for r in rows:
        t.append([r[k] for k in COLS]); t.cell(t.max_row, 6).fill = PatternFill("solid", fgColor=fill[r["status"]])
    t.freeze_panes = "D2"; t.auto_filter.ref = t.dimensions
    out = outdir / f"Territory_Sites_{TODAY}.xlsx"; wb.save(out)
    print(out, len(rows)); [print(" ", r) for r in ws.iter_rows(min_row=5, values_only=True)]


if __name__ == "__main__":
    main()
