"""Match California ledger sites to EPA LMOP records to add the EPA facility ID (GHGRP ID) and LMOP facts.

Rule (code, no AI): same LMOP record may match only one CA site; a match needs a shared distinctive name token AND
the LMOP point within 5 km of the CalRecycle point, or (no shared token) within 0.5 km with LMOP state CA.
Location-only matches, matches on generic words only (e.g. 'central') and names with differing directions
(e.g. West vs North Miramar) are labelled "please confirm". Excluded and not-my-territory sites are skipped.
Writes ca/epa_facility_ids.csv. Usage: python pipeline/ca_epa_ids.py
"""
import csv, pathlib
import openpyxl
from stage0_states import toks, km, num
from territory import not_mine

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIRS = {"north", "south", "east", "west"}
GENERIC = DIRS | {"central", "canyon", "valley", "hills", "hill", "road", "new", "big", "mid", "camp", "creek", "mountain",
                  "avenue", "street", "drive", "beach", "springs", "iii", "no", "base"}


def main():
    ws = openpyxl.load_workbook(ROOT / "data/states/epa_lmop_composite_2024-09.xlsx", read_only=True)["LMOP Database"]
    it = ws.iter_rows(values_only=True); h = next(it)
    lm = {}
    for r in it:
        d = dict(zip(h, r))
        if d["State"] == "CA": lm.setdefault(d["Landfill ID"], d)
    inv = {}
    for r in csv.DictReader(open(ROOT / "data/California Waste Sites 11-20-206.csv", encoding="utf-8-sig")):
        inv.setdefault(r["Site ID"].strip(), r)
    cands = []
    for s in csv.DictReader(open(ROOT / "ca/ledger.csv", encoding="utf-8")):
        if s["status"] == "EXCLUDED" or not_mine(s["site_id"], s["swis"], s["site_name"]): continue
        i = inv.get(s["site_id"], {}); p = (num(i.get("Latitude")), num(i.get("Longitude")))
        st = toks(s["site_name"])
        for L in lm.values():
            d = km(p, (num(L["Latitude"]), num(L["Longitude"])))
            if d is None: continue
            shared = st & (toks(L["Landfill Name"]) | toks(L["Landfill Alias"] or ""))
            if shared and d < 5:
                lt = toks(L["Landfill Name"]) | toks(L["Landfill Alias"] or "")
                weak = shared <= GENERIC or bool((DIRS & st) ^ (DIRS & lt))
                cands.append((0, d, s, L, "name + location" + (" (generic or differing name words) - please confirm" if weak else ""), shared))
            elif not shared and d < 0.5: cands.append((1, d, s, L, "location only (<0.5 km) - please confirm", shared))
    cands.sort(key=lambda c: (c[0], c[1]))
    used_s, used_l, out = set(), set(), []
    for rank, d, s, L, how, shared in cands:
        if s["site_id"] in used_s or L["Landfill ID"] in used_l: continue
        used_s.add(s["site_id"]); used_l.add(L["Landfill ID"])
        wip = num(L["Waste in Place (tons)"])
        out.append(dict(site_id=s["site_id"], swis=s["swis"], site_name=s["site_name"], lmop_id=L["Landfill ID"],
                        lmop_name=L["Landfill Name"], epa_facility_id=L["GHGRP ID"] or "", method=how,
                        shared_name_tokens=" ".join(sorted(shared)), distance_km=f"{d:.2f}",
                        lmop_status=L["Current Landfill Status"] or "", operator=L["Landfill Operator Organization"] or "",
                        owner=L["Landfill Owner Organization(s)"] or "", ownership=L["Ownership Type"] or "",
                        waste_in_place_tons=f"{wip:.0f}" if wip else "", wip_year=L["Waste in Place Year"] or "",
                        gccs_in_place=L["LFG Collection System In Place?"] or ""))
    out.sort(key=lambda r: int(r["site_id"]))
    cols = list(out[0].keys())
    with open(ROOT / "ca/epa_facility_ids.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(out)
    print(f"{len(out)} CA sites matched to LMOP ({sum(1 for r in out if r['epa_facility_id'])} with an EPA facility ID); "
          f"{sum('please confirm' in r['method'] for r in out)} marked please confirm")


if __name__ == "__main__":
    main()
