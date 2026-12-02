"""Stage 0: load the CalRecycle SWIS export, validate, apply eligibility rules in code, write ledger.csv.
No AI. Usage: python pipeline/stage0_inventory.py "data/California Waste Sites 11-20-206.csv"
"""
import csv, re, sys, collections, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASELINE = {"rows": 545, "site_ids": 542, "swis": 542, "multi_row_ids": {"717", "1491", "3283"}}
REQUIRED = ["Site ID", "SWIS Number", "Site Name", "Activity", "Site Is Archived", "Site Operational Status",
            "Site Regulatory Status", "Site Type", "Latitude", "Longitude", "Point of Contact",
            "Activity Is Archived", "Activity Operational Status", "Activity Regulatory Status",
            "Activity Category", "Activity Classification"]
LEDGER_COLS = ["site_id", "swis", "site_name", "source_rows", "site_op_status", "site_reg_status",
               "activities", "activity_op_statuses", "status", "reason", "is_customer", "in_scale_test",
               "disposition", "tier", "result_file", "checked_date", "note"]

# Name/activity patterns that mark a non-MSW site (Process A s.3 exclusion list).
NON_MSW = [(r"\bIDS\b|illegal", "illegal disposal site cleanup"), (r"burn ?(dump|site)|burnsite", "burn dump"),
           (r"\binert\b", "inert landfill"), (r"\bC\s*&\s*D\b|construction|demolition", "C&D-only"),
           (r"transfer", "transfer station"), (r"compost", "compost facility"),
           (r"incinerat|waste.to.energy", "incinerator"), (r"\btire|\bash\b|wood ?waste|stump|sludge|\bmine\b|tailings|steel|borrow",
           "special/industrial waste"), (r"cement|kiln|borax|monofill|biosolids|street sweeping|chemical waste|"
           r"\bCWMI\b|posco|reynolds consumer|waste treatment site|unpermitted disposal site|material processing",
           "industrial-only / hazardous / special-waste unit")]
ACTIVE = {"active", "planned"}
CLEAN = {"clean closed", "clean-closed"}


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rdr = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (rdr.fieldnames or [])]
        if missing: sys.exit(f"BLOCKED: inventory missing columns {missing}")
        return [dict(r, _row=i) for i, r in enumerate(rdr, start=2)]  # spreadsheet row numbers


def main(path):
    rows = load(path)
    by_id = collections.defaultdict(list)
    for r in rows: by_id[r["Site ID"].strip()].append(r)
    swis = {r["SWIS Number"].strip() for r in rows}
    multi = {k for k, v in by_id.items() if len(v) > 1}
    counts = {"rows": len(rows), "site_ids": len(by_id), "swis": len(swis), "multi_row_ids": multi}
    print("Baseline check:")
    for k, v in BASELINE.items():
        got = counts[k]; print(f"  {k}: expected {sorted(v) if isinstance(v, set) else v}, got "
                              f"{sorted(got) if isinstance(got, set) else got} {'OK' if got == v else 'DIFFERENT'}")
    # SWIS <-> Site ID conflicts
    swis_ids = collections.defaultdict(set)
    for r in rows: swis_ids[r["SWIS Number"].strip()].add(r["Site ID"].strip())
    for s, ids in swis_ids.items():
        if len(ids) > 1: print(f"  CONFLICT: SWIS {s} maps to Site IDs {sorted(ids)}")
    for col in ["Site Operational Status", "Site Regulatory Status", "Activity Classification", "Activity Category"]:
        print(f"Values of {col}: {dict(collections.Counter(r[col].strip() for r in rows))}")

    other_cm = {}
    for line in (ROOT / "config/excluded_other_cm.txt").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            sid, reason = line.split("\t", 1); other_cm[sid.strip()] = reason.strip()
    customers = [l.split("\t")[0].strip().lower() for l in (ROOT / "config/customers.txt").read_text().splitlines()
                 if l.strip() and not l.startswith("#")]

    ledger = []
    for sid, rs in sorted(by_id.items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0)):
        r0 = rs[0]; name = r0["Site Name"].strip()
        op = r0["Site Operational Status"].strip().lower()
        acts = sorted({r["Activity"].strip() for r in rs})
        aops = sorted({r["Activity Operational Status"].strip() for r in rs})
        text = " ".join([name] + acts)
        # Numeric keys are CA Site IDs (exact match only); other keys are names (substring match).
        is_cust = any(c == sid if c.isdigit() else c in name.lower() for c in customers)
        status, reason = None, ""
        if sid in other_cm:
            status, reason = "EXCLUDED", other_cm[sid]
        elif not any(re.search(r"landfill|disposal", r["Activity Classification"] + r["Activity"], re.I) for r in rs):
            status, reason = "EXCLUDED", "no landfill/disposal activity"
        else:
            for pat, why in NON_MSW:
                if re.search(pat, text, re.I) and not is_cust:
                    status, reason = "EXCLUDED", f"{why} (matched in name/activity)"; break
        small = all(r["Activity"].strip() == "Solid Waste Disposal Site" for r in rs) and \
            r0["Site Regulatory Status"].strip().lower() != "permitted"
        if status is None:
            if op in CLEAN: status, reason = "EXCLUDED", "clean closed (waste removed)"
            elif op == "absorbed" and not (op in ACTIVE or any(a.lower() in ACTIVE for a in aops)):
                status, reason = "EXCLUDED", "absorbed into another site; screened under the parent site record"
            elif op in ACTIVE or any(a.lower() in ACTIVE for a in aops) or is_cust:
                status = "ELIGIBLE"
                reason = "existing customer" if is_cust else ("planned facility" if op == "planned" else "active MSW/disposal site")
            elif small:
                status, reason = "EXCLUDED", (f"small {op} disposal site ({r0['Site Regulatory Status'].strip()}, "
                                              "not a permitted landfill); no indication of a gas collection system")
            else:
                status, reason = "UNRESOLVED", f"{op or 'unknown'} site: needs GCCS/leachate-system check"
        ledger.append({"site_id": sid, "swis": r0["SWIS Number"].strip(), "site_name": name,
                       "source_rows": ";".join(str(r["_row"]) for r in rs),
                       "site_op_status": r0["Site Operational Status"].strip(),
                       "site_reg_status": r0["Site Regulatory Status"].strip(), "activities": " | ".join(acts),
                       "activity_op_statuses": " | ".join(aops), "status": status, "reason": reason,
                       "is_customer": "Y" if is_cust else "", "in_scale_test": "", "disposition": "",
                       "tier": "", "result_file": "", "checked_date": "", "note": ""})

    out = ROOT / "ca/ledger.csv"; out.parent.mkdir(exist_ok=True)
    # Keep research progress from an existing ledger: Stage 0 owns eligibility, not research results.
    KEEP = ["in_scale_test", "disposition", "tier", "result_file", "checked_date", "note"]
    if out.exists():
        prev = {r["site_id"]: r for r in csv.DictReader(open(out, newline="", encoding="utf-8"))}
        for x in ledger:
            for k in KEEP:
                if prev.get(x["site_id"], {}).get(k): x[k] = prev[x["site_id"]][k]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, LEDGER_COLS); w.writeheader(); w.writerows(ledger)
    c = collections.Counter(x["status"] for x in ledger)
    assert sum(c.values()) == len(by_id), "every Site ID must have exactly one status"
    print(f"\nLedger: {len(ledger)} sites -> {dict(c)}; customers flagged: "
          f"{sum(1 for x in ledger if x['is_customer'])}  (pilot: 292 excluded / 125 eligible / 125 closed-check)")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main(sys.argv[1])
