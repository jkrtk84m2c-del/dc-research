"""Stage 0 for AZ, NV, UT, ID, OR, WA: build one draft site list (ledger) per state, in code.

Inputs (data/states/, see SOURCES.md): EPA LMOP database (all states) plus the state agency list where one could be
retrieved (AZ ADEQ GIS, NV NDEP list, UT DEQ lists, OR DEQ list via HIFLD 2019, WA Ecology 2024 disposal file). ID: LMOP only.

Every record gets exactly one status: ELIGIBLE, UNRESOLVED (short gas/leachate-system or eligibility check) or EXCLUDED
(with the reason). Customers stay in scope; which sites are customers is NOT written to the ledgers (David, 2026-12-03):
matches go to states/customer_matches_local.csv, which is git-ignored and never pushed. Other channel managers' sites -> "Excluded – not my territory".
Manual corrections live in config/state_overrides.csv (each with a source); nothing is changed silently.

Usage: python pipeline/stage0_states.py            -> writes states/<ST>/ledger.csv and states/STAGE0_SUMMARY.md
"""
import csv, json, re, html, math, collections, datetime, pathlib, sys
import openpyxl
from territory import not_mine, LABEL

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data/states"
STATES = ["AZ", "NV", "UT", "ID", "OR", "WA"]
COLS = ["site_id", "state", "site_name", "county", "city", "status", "reason", "lead_note",
        "lmop_id", "epa_facility_id", "state_list_id", "state_list_name", "state_class", "lmop_status", "state_list_status",
        "ownership", "owner", "operator", "gccs_in_place", "lfg_wells", "waste_in_place_tons", "wip_year",
        "closure_year", "state_msw_tons", "state_total_tons", "lfg_projects", "lat", "lon", "sources", "match_note", "flags",
        "in_scale_test", "disposition", "tier", "result_file", "checked_date", "note"]
KEEP = ["in_scale_test", "disposition", "tier", "result_file", "checked_date", "note"]

STOP = {"landfill", "landfills", "lf", "sanitary", "regional", "municipal", "msw", "solid", "waste", "class", "i", "ii",
        "v", "the", "of", "and", "facility", "disposal", "site", "city", "county", "co", "recycling", "center",
        "management", "district", "integrated", "inc", "llc", "company", "environmental", "services", "refuse", "mswlf",
        "swlf", "&", "sw", "vi", "rdf", "complex", "area", "compost"}


def toks(name):
    n = re.sub(r"\(.*?\)", " ", (name or "").lower()).replace("-", " ").replace("/", " ")
    return {t for t in re.findall(r"[a-z0-9]+", n) if t not in STOP and len(t) > 1}


def ctoks(name):
    """Tokens for customer matching: keeps words like 'regional'/'county' so 'Wasatch Regional' != 'Duchesne/Wasatch'."""
    return {t for t in re.findall(r"[a-z0-9]+", (name or "").lower().replace("-", " ")) if t not in {"landfill", "lf", "the", "of", "inc"}}


def km(a, b):
    if None in (a[0], a[1], b[0], b[1]): return None
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None


# ---------- sources ----------
def load_lmop():
    ws = openpyxl.load_workbook(DATA / "epa_lmop_composite_2024-09.xlsx", read_only=True)["LMOP Database"]
    rows = ws.iter_rows(values_only=True); h = next(rows)
    lf = {}
    for r in rows:
        d = dict(zip(h, r))
        if d["State"] not in STATES: continue
        x = lf.setdefault(d["Landfill ID"], {**d, "_projects": []})
        if d["Project ID"]:
            x["_projects"].append(f"{d['Current Project Status']} {d['Project Type Category'] or ''}".strip())
    return list(lf.values())


def load_az():
    out = []
    for f, kind in [("az_adeq_municipal_landfills.json", "MSW"), ("az_adeq_nonmunicipal_landfills.json", "NON-MSW")]:
        for a in (x["attributes"] for x in json.load(open(DATA / f))["features"]):
            out.append(dict(state="AZ", id=f"ADEQ {a['IDNO']}", name=a["NAME"].title(), county=(a["COUNTY"] or "").title(),
                            cls=kind, status=a["STATUS"], lat=num(a["LATTITUDE"]),
                            lon=-abs(num(a["LONGITUDE"])) if num(a["LONGITUDE"]) is not None else None,  # stored unsigned
                            src="ADEQ GIS (AZURITE)"))
    return out


def load_nv():
    s = open(DATA / "nv_ndep_solid_waste_facilities.html", encoding="utf-8", errors="ignore").read()
    i, j = s.find("Class I Landfills"), s.find("Transfer Stations", s.find("Class III Landfills"))
    out = []
    for tr in re.findall(r"(?s)<tr.*?</tr>", s[i:j]):
        c = [html.unescape(re.sub(r"<[^>]+>", "", td)).strip() for td in re.findall(r"(?s)<td.*?</td>", tr)]
        if len(c) >= 5 and c[0].isdigit() and re.fullmatch(r"I{1,3}( & III)?", c[2].strip()):
            out.append(dict(state="NV", id=f"NDEP {c[0]}", name=f"{c[1]} Landfill", county=c[4], cls=f"Class {c[2]}",
                            status=c[3], lat=None, lon=None, src="NDEP BSMM facility list (2025)"))
    return out


def load_ut():
    out = []
    r = list(csv.DictReader(open(DATA / "ut_deq_municipal_disposal_and_transfer.csv", encoding="utf-8")))
    k = list(r[0].keys())[0]
    for x in r:
        if "Transfer" in x["Class"]: continue
        out.append(dict(state="UT", id=f"DEQ {x['Permit '].strip()}", name=x[k].strip(), county=x["County"].strip(),
                        cls=x["Class"].strip(), status="Active", lat=None, lon=None, src="Utah DEQ municipal list"))
    for x in csv.DictReader(open(DATA / "ut_deq_closed_facilities.csv", encoding="utf-8")):
        ll = [num(v) for v in x["Approximate Location"].split(",")] if "," in x["Approximate Location"] else [None, None]
        out.append(dict(state="UT", id=f"DEQ closed: {x['Facility Name'].strip()} {x['County'].strip()}", name=x["Facility Name"].strip(),
                        county=x["County"].strip(), cls=x["Class"].strip(), status=x["Status"].strip(),
                        lat=ll[0], lon=ll[1] if len(ll) > 1 else None, src="Utah DEQ closed-facility list"))
    return out


def load_wa():
    """WA Ecology 'Solid waste disposal data by facility' (2024; file updated 2/24/2026), uploaded by David.
    Group rows (facility types) are followed by facility rows. Out-of-state landfills ('(Oregon)') are skipped."""
    ws = openpyxl.load_workbook(DATA / "wa_ecology_disposal_by_facility_2024.xlsx", read_only=True, data_only=True)["2024"]
    rows = [r for r in ws.iter_rows(values_only=True) if any(v is not None for v in r)]
    h = rows[2]; i_msw, i_tot = h.index("Municipal/Commercial Solid Waste"), h.index("Grand Total")
    groups = {"Energy Recovery and Incineration", "Inert Waste Landfill", "Limited Purpose Landfill", "Municipal Solid Waste Landfill (351)"}
    out, grp = [], None
    for r in rows[3:]:
        name = str(r[0]).strip()
        if name in groups: grp = name; continue
        if name == "Grand Total" or re.search(r"\((Oregon|Idaho)\)", name): continue
        out.append(dict(state="WA", id=f"WA Ecology: {name}", name=name, county="", cls=grp, status="received waste in 2024",
                        lat=None, lon=None, src="WA Ecology disposal by facility 2024 (updated 2/24/2026)",
                        msw=r[i_msw] or 0, tot=r[i_tot] or 0))
    return out


def load_or():
    out = []
    for a in (x["attributes"] for x in json.load(open(DATA / "or_landfills_hifld_from_deq_2019.json"))["features"]):
        if a["TYPE"] == "TRANSFER": continue
        out.append(dict(state="OR", id=f"DEQ permit {a['PERMIT_NO']}" if a["PERMIT_NO"] != "NOT AVAILABLE" else f"HIFLD {a['SWID']}",
                        name=a["NAME"].title(), county=a["COUNTY"].title(), cls=a["TYPE"], status=a["STATUS"],
                        lat=num(a["LATITUDE"]), lon=num(a["LONGITUDE"]), src="OR DEQ permitted list 2019 (via HIFLD)"))
    return out


# ---------- rules ----------
SPECIAL = re.compile(r"(?i)energysolutions|clean harbors|hazardous|radioactive|power plant|army depot|mine\b|kennametal")


def state_rule(s):
    """Status for a state-list record (before LMOP merge). Returns (status, reason)."""
    cls, st, nm = s["cls"], s["status"].lower(), s["name"]
    closed = any(w in st for w in ("closed", "not active", "post-closure", "suspended"))
    if SPECIAL.search(nm): return "EXCLUDED", "special/hazardous/industrial operation (name)"
    if s["state"] == "AZ":
        if cls == "NON-MSW": return "EXCLUDED", "ADEQ non-municipal (industrial/non-MSW) landfill"
        return ("UNRESOLVED", "closed/not active MSW landfill: check for GCCS/leachate system") if closed else ("ELIGIBLE", "active MSW landfill (ADEQ)")
    if s["state"] == "NV":
        if "III" in cls and "I &" not in cls: return "EXCLUDED", "Class III: inert industrial waste only (NAC 444.5715)"
        if cls.strip() == "Class II": return "EXCLUDED", "Class II: small MSW site, <20 tons/day (NAC 444.571)" + ("; post-closure" if closed else "")
        return ("UNRESOLVED", "closed Class I: check for GCCS/leachate system") if closed else ("ELIGIBLE", f"active {cls} MSW landfill (NDEP)")
    if s["state"] == "UT":
        msw = re.match(r"Class (I|V)\b", cls) or cls.startswith("Class I and")
        if re.match(r"Class II\b", cls): return "EXCLUDED", "Class II: small MSW landfill (Utah class for small facilities)" + ("; closed" if closed else "")
        if msw: return ("UNRESOLVED", f"closed {cls} MSW landfill: check for GCCS/leachate system") if closed else ("ELIGIBLE", f"active {cls} MSW landfill (Utah DEQ)")
        if cls.startswith("Unregulated"): return "EXCLUDED", "closed before 10/9/1993, unregulated (pre-Subtitle D dump)"
        if cls == "Unknown": return "EXCLUDED", "closed, class unknown, not in EPA LMOP (no record of significant waste mass or GCCS)"
        if re.match(r"Class (III|IV|VI)", cls): return "EXCLUDED", f"{cls}: industrial or construction/demolition waste"
        return "EXCLUDED", f"not an MSW landfill ({cls})"
    if s["state"] == "OR":
        if cls in ("INDUSTRIAL", "C&D"): return "EXCLUDED", f"DEQ type {cls}: not an MSW landfill"
        if cls == "MUNICIPAL": return ("UNRESOLVED", "closed MSW landfill: check for GCCS/leachate system") if closed else ("ELIGIBLE", "active MSW landfill (OR DEQ 2019 list)")
        return "UNRESOLVED", f"type not given ({cls}); check eligibility"
    if s["state"] == "WA":
        if cls.startswith("Municipal"): return "ELIGIBLE", f"active MSW landfill: {s['msw']:,.0f} t MSW received in 2024 (Ecology)"
        if cls.startswith("Limited"): return "EXCLUDED", "limited-purpose landfill (Ecology): industrial/special waste, not MSW"
        if cls.startswith("Inert"): return "EXCLUDED", "inert waste landfill (Ecology)"
        if cls.startswith("Energy"): return "EXCLUDED", "incinerator / waste-to-energy (Ecology)"
    return "UNRESOLVED", "unclassified"


def lmop_rule(L):
    if re.search(r"(?i)non[- /]*(msw|municipal)", L["Landfill Name"] or ""):
        return "EXCLUDED", "LMOP record named as a non-municipal site"
    st, gccs = (L["Current Landfill Status"] or "Unknown"), (L["LFG Collection System In Place?"] or "Unknown")
    wip = num(L["Waste in Place (tons)"]) or 0
    if st == "Open": return "ELIGIBLE", "open MSW landfill (EPA LMOP)"
    if st == "Closed":
        if gccs == "Yes" or any(p.startswith("Operational") for p in L["_projects"]):
            return "UNRESOLVED", "closed with gas collection on record (LMOP): check system still operates and capital work remains"
        if wip and wip < 1_000_000:
            return "EXCLUDED", f"very small closed site without GCCS on record (LMOP: {wip:,.0f} t waste in place, GCCS {gccs})"
        return "UNRESOLVED", f"closed, GCCS {gccs.lower()} in LMOP: check for gas/leachate system"
    return "UNRESOLVED", "LMOP status unknown: check eligibility"


# ---------- merge ----------
def match(s, cands):
    """Best LMOP record for a state-list record: same county and shared distinctive name token, or within 2 km."""
    best, note = None, ""
    st = toks(s["name"])
    scored = []
    for L in cands:
        same_cty = (L["County"] or "").lower().replace(" county", "") == s["county"].lower().replace(" county", "")
        lt = toks(L["Landfill Name"]) | toks(L["Landfill Alias"] or "")
        shared = st & lt
        d = km((s["lat"], s["lon"]), (num(L["Latitude"]), num(L["Longitude"])))
        score = (2 if same_cty else 0) + 2 * len(shared) + (3 if d is not None and d < 2 else 0)
        if (same_cty and shared) or (d is not None and d < 2) or (len(shared) >= 2) or (not s["county"] and shared):
            scored.append((score, L, shared, d))
    scored.sort(key=lambda x: -x[0])
    if scored:
        best = scored[0][1]
        note = f"matched to LMOP {best['Landfill ID']} on {', '.join(sorted(scored[0][2])) or 'location'}" + \
               (f" ({scored[0][3]:.1f} km)" if scored[0][3] is not None else "")
        if len(scored) > 1 and scored[1][0] == scored[0][0]:
            note += f"; TIE with LMOP {scored[1][1]['Landfill ID']} - please confirm"
    return best, note


def main():
    lmop = load_lmop()
    lists = {"AZ": load_az(), "NV": load_nv(), "UT": load_ut(), "ID": [], "OR": load_or(), "WA": load_wa()}
    over = {}
    if (ROOT / "config/state_overrides.csv").exists():
        for o in csv.DictReader(open(ROOT / "config/state_overrides.csv", encoding="utf-8")):
            over.setdefault(o["site_id"], []).append(o)
    related = {}  # pairs that look alike (same owner, close by): kept as separate rows, linked by a note
    if (ROOT / "config/related_sites.csv").exists():
        for o in csv.DictReader(open(ROOT / "config/related_sites.csv", encoding="utf-8")):
            related.setdefault(o["site_id"], []).append(f"related to {o['related_site_id']}: {o['note']}")
    forced = {}
    if (ROOT / "config/state_list_matches.csv").exists():
        forced = {m["state_list_id"]: (m["lmop_id"], m["note"]) for m in csv.DictReader(open(ROOT / "config/state_list_matches.csv", encoding="utf-8"))}
    forced_l = {v[0] for v in forced.values()}
    cust = [c for c in csv.DictReader(open(ROOT / "config/customers.csv", encoding="utf-8")) if c["state"] in STATES]
    leads = {"AZ": {"glendale": "Lead: Glendale RFP 26-18 for LFG O&M (2026), ~82 gas wells and ~20 condensate sumps per RFP 21-01 (leads/out_of_state_leads.md)",
                    "los reales": "Lead: EPA Region 9 HOV letter for well EW71 (7/7/2026) (leads/out_of_state_leads.md)"}}
    summary, today, cmatch = [], datetime.date.today().isoformat(), []
    (ROOT / "states").mkdir(exist_ok=True)
    for ST in STATES:
        Ls = [L for L in lmop if L["State"] == ST]
        used, rows = {}, []
        for s in lists[ST]:
            status, reason = state_rule(s)
            msw_like = status != "EXCLUDED" or "small" in reason or "unknown" in reason
            if s["id"] in forced:
                L = next(x for x in Ls if str(x["Landfill ID"]) == forced[s["id"]][0])
                note = f"matched to LMOP {L['Landfill ID']} by config/state_list_matches.csv: {forced[s['id']][1]}"
            else:
                L, note = match(s, [x for x in Ls if x["Landfill ID"] not in used and str(x["Landfill ID"]) not in forced_l]) if msw_like else (None, "")
            if L is not None:
                used[L["Landfill ID"]] = s["id"]
                ls, lr = lmop_rule(L)
                big = L["LFG Collection System In Place?"] == "Yes" or (num(L["Waste in Place (tons)"]) or 0) >= 1_000_000
                if status == "EXCLUDED" and big:   # LMOP shows a substantial MSW site: don't exclude on class alone
                    status, reason = "UNRESOLVED", f"state list: {reason}; but EPA LMOP shows GCCS or >=1M t waste - check"
                elif status == "EXCLUDED":
                    reason += " (also in LMOP, no GCCS and <1M t or no size data)"
                elif status == "ELIGIBLE" and L["Current Landfill Status"] == "Closed":
                    status, reason = "UNRESOLVED", f"state list says active, LMOP says closed: check status. {lr}"
            rows.append(build(ST, s, L, status, reason, note))
        for L in Ls:
            if L["Landfill ID"] in used: continue
            status, reason = lmop_rule(L)
            rows.append(build(ST, None, L, status, reason, "LMOP only" + ("" if lists[ST] else f" (no {ST} agency list available)")))
        # flags, overrides, territory (customer matches go to the local-only file, not the ledger)
        for r in rows:
            for c in cust:
                ct = ctoks(c["site_name"])
                if ct and ct <= (ctoks(r["site_name"]) | ctoks(r["state_list_name"])) and r["status"] != "EXCLUDED":
                    cmatch.append(dict(state=ST, site_id=r["site_id"], site_name=r["site_name"], matched_to=c["site_name"],
                                       note="matched by name - please confirm"))
            for k, msg in leads.get(ST, {}).items():
                if k in r["site_name"].lower(): r["lead_note"] = msg
            for o in over.get(r["site_id"], []):
                r["flags"] = (r["flags"] + "; " if r["flags"] else "") + f"override {o['field']}: {r[o['field']]!r} -> {o['value']!r} ({o['source']})"
                r[o["field"]] = o["value"]
            for n in related.get(r["site_id"], []): r["flags"] = (r["flags"] + "; " if r["flags"] else "") + n
            nm = not_mine(r["site_id"], "", r["site_name"], r["state_list_name"])
            if nm: r["status"], r["reason"] = "EXCLUDED", f"{LABEL}: {nm}"
        # keep research columns from an existing ledger
        p = ROOT / "states" / ST / "ledger.csv"
        if p.exists():
            old = {o["site_id"]: o for o in csv.DictReader(open(p, encoding="utf-8"))}
            for r in rows:
                for k in KEEP: r[k] = old.get(r["site_id"], {}).get(k, r[k])
        seen = collections.Counter()
        for r in rows:   # same name twice in a source list (e.g. UT closed list): keep both, suffix the id
            seen[r["site_id"]] += 1
            if seen[r["site_id"]] > 1: r["site_id"] += f"-{seen[r['site_id']]}"
        rows.sort(key=lambda r: ({"ELIGIBLE": 0, "UNRESOLVED": 1, "EXCLUDED": 2}[r["status"]], r["site_name"]))
        # reconciliation: every LMOP landfill and every state-list record appears exactly once
        lm = collections.Counter(str(r["lmop_id"]) for r in rows if r["lmop_id"])
        assert set(lm) == {str(L["Landfill ID"]) for L in Ls} and all(v == 1 for v in lm.values()), f"{ST}: LMOP reconciliation"
        sl = collections.Counter(r["state_list_id"] for r in rows if r["state_list_id"])
        assert sum(sl.values()) == len(lists[ST]), f"{ST}: state-list reconciliation"
        ids = collections.Counter(r["site_id"] for r in rows)
        assert all(v == 1 for v in ids.values()), [k for k, v in ids.items() if v > 1]
        assert all(r["status"] in ("ELIGIBLE", "UNRESOLVED", "EXCLUDED") for r in rows)
        assert all(r["status"] != "EXCLUDED" or r["reason"] for r in rows)
        assert not any("custom" in str(v).lower() for r in rows for v in r.values()), f"{ST}: customer data in ledger"
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)
        summary.append((ST, rows, len(lists[ST]), len(Ls)))
    with open(ROOT / "states/customer_matches_local.csv", "w", newline="", encoding="utf-8") as fh:  # git-ignored
        w = csv.DictWriter(fh, ["state", "site_id", "site_name", "matched_to", "note"]); w.writeheader(); w.writerows(cmatch)
    write_summary(summary, today)


def build(ST, s, L, status, reason, note):
    r = {c: "" for c in COLS}
    r.update(state=ST, status=status, reason=reason, match_note=note)
    if s:
        r.update(state_msw_tons=f"{s['msw']:.0f}" if s.get("msw") else "", state_total_tons=f"{s['tot']:.0f}" if s.get("tot") else "")
        r.update(site_name=s["name"], county=s["county"], state_list_id=s["id"], state_list_name=s["name"], state_class=s["cls"],
                 state_list_status=s["status"], lat=s["lat"] or "", lon=s["lon"] or "", sources=s["src"])
    if L is not None:
        wip = num(L["Waste in Place (tons)"])
        r.update(lmop_id=L["Landfill ID"], epa_facility_id=L["GHGRP ID"] or "", lmop_status=L["Current Landfill Status"] or "",
                 ownership=L["Ownership Type"] or "", owner=L["Landfill Owner Organization(s)"] or "",
                 operator=L["Landfill Operator Organization"] or "", gccs_in_place=L["LFG Collection System In Place?"] or "",
                 lfg_wells=L["Number of Wells"] or "", waste_in_place_tons=f"{wip:.0f}" if wip else "",
                 wip_year=L["Waste in Place Year"] or "", closure_year=L["Landfill Closure Year"] or "",
                 lfg_projects="; ".join(L["_projects"]), city=L["City"] or "")
        r["sources"] = "; ".join(x for x in (r["sources"], "EPA LMOP 2024-09") if x)
        if s and not s["county"]: r["county"] = L["County"] or ""
        if s and not r["lat"]: r.update(lat=L["Latitude"] or "", lon=L["Longitude"] or "")  # state list has no point: use LMOP
        if not s:
            r.update(site_name=L["Landfill Name"], county=L["County"] or "", lat=L["Latitude"] or "", lon=L["Longitude"] or "")
    r["site_id"] = f"{ST}-LMOP-{L['Landfill ID']}" if L is not None else f"{ST}-{re.sub(r'[^A-Za-z0-9]+', '-', s['id']).strip('-')}"
    return r


def write_summary(summary, today):
    L = [f"# Draft site lists: AZ, NV, UT, ID, OR, WA (Stage 0) — {today}", "",
         "*Computed by `pipeline/stage0_states.py` from `data/states/` (sources in `data/states/SOURCES.md`). DRAFT: for David to confirm.*", "",
         "| State | Agency list records | LMOP landfills | Ledger sites | Eligible | Unresolved (check) | Excluded |",
         "|---|---|---|---|---|---|---|"]
    tot = collections.Counter()
    for ST, rows, nl, nm in summary:
        c = collections.Counter(r["status"] for r in rows)
        L.append(f"| {ST} | {nl or 'none available'} | {nm} | {len(rows)} | {c['ELIGIBLE']} | {c['UNRESOLVED']} | {c['EXCLUDED']} |")
        tot.update(c); tot["n"] += len(rows)
    L.append(f"| **Total** | | | **{tot['n']}** | **{tot['ELIGIBLE']}** | **{tot['UNRESOLVED']}** | **{tot['EXCLUDED']}** |")
    small = sum(1 for _, rows, _, _ in summary for r in rows if r["status"] == "ELIGIBLE" and not r["lmop_id"])
    L += ["", "## Largest sites in scope (by waste in place, EPA LMOP)", "",
          "| State | Site | Status | Owner / operator | Waste in place (t) | GCCS |", "|---|---|---|---|---|---|"]
    for ST, rows, nl, nm in summary:
        top = sorted((r for r in rows if r["status"] != "EXCLUDED" and r["waste_in_place_tons"]),
                     key=lambda r: -float(r["waste_in_place_tons"]))[:5]
        L += [f"| {ST} | {r['site_name']} | {r['status']} | {r['operator'] or r['owner'] or r['ownership']} | "
              f"{float(r['waste_in_place_tons']):,.0f}{f' ({r[chr(119)+'ip_year']})' if r['wip_year'] else ''} | {r['gccs_in_place']} |" for r in top]
    L += ["", "## Decisions for David", "",
          "1. **Customer matches:** kept out of this repository; confirm them in `states/customer_matches_local.csv` (local only).",
          f"2. ~~Active MSW sites not in EPA LMOP ({small} sites)~~ DECIDED 2026-12-03: keep ELIGIBLE.",
          "3. **Utah closed sites of unknown class** (old town dumps not in LMOP) are excluded by rule. OK?",
          "4. **Other channel managers' sites** in these states, to add to `config/excluded_other_cm.txt`.",
          "5. **ID:** no agency list could be retrieved (Idaho DEQ publishes none), so Idaho rests on EPA LMOP (Sept 2024). Send a list if you have one. "
          "**WA** uses Ecology's 2024 disposal-by-facility file; its name matches (`config/state_list_matches.csv`) were confirmed 2026-12-03.",
          "6. **Status conflicts** (state list active vs LMOP closed, or ties in matching) are UNRESOLVED and listed below; the short check resolves them."]
    for ST, rows, nl, nm in summary:
        L += ["", f"## {ST}", "", "Exclusion reasons:", ""]
        for k, v in collections.Counter(re.sub(r"\(LMOP: .*?\)", "(LMOP)", r["reason"]) for r in rows if r["status"] == "EXCLUDED").most_common():
            L.append(f"- {v} × {k}")
        flag = [r for r in rows if r["lead_note"] or "TIE" in r["match_note"] or "please confirm" in r["match_note"] or "check status" in r["reason"] or "override" in r["flags"]]
        if flag:
            L += ["", "Flagged for David:", ""] + [f"- **{r['site_name']}** ({r['status']}): " + "; ".join(x for x in (r["flags"], r["lead_note"], r["match_note"] if ("TIE" in r["match_note"] or "please confirm" in r["match_note"]) else "", r["reason"] if "check status" in r["reason"] else "") if x) for r in flag]
    (ROOT / "states/STAGE0_SUMMARY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:14]))


if __name__ == "__main__":
    main()
