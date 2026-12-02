"""Mark the 25-site CA scale test in ca/ledger.csv from config/scale_test_ca.csv, and check the picks.
Picks are made by hand because the inventory has no operator field (Point of Contact is mostly a
person's name); this script makes sure every pick is real, unique, eligible/unresolved and not a pilot site.
"""
import csv, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PILOT_IDS = {"2402", "3591", "2507", "2103", "228"}  # El Sobrante, Potrero Hills, Kiefer, Bowerman, Keller Canyon

ledger_path = ROOT / "ca/ledger.csv"
ledger = list(csv.DictReader(open(ledger_path, newline="", encoding="utf-8")))
by_id = {s["site_id"]: s for s in ledger}
picks = list(csv.DictReader(open(ROOT / "config/scale_test_ca.csv", newline="", encoding="utf-8")))
errs = []
ids = [p["site_id"] for p in picks]
if len(ids) != 25: errs.append(f"{len(ids)} picks, expected 25")
if len(set(ids)) != len(ids): errs.append("duplicate site_id in picks")
for p in picks:
    s = by_id.get(p["site_id"])
    if not s: errs.append(f"{p['site_id']} not in ledger"); continue
    if s["status"] not in ("ELIGIBLE", "UNRESOLVED"): errs.append(f"{p['site_id']} is {s['status']}: {s['reason']}")
    if p["site_id"] in PILOT_IDS: errs.append(f"{p['site_id']} is a pilot site")
if errs: sys.exit("Selection check FAILED:\n  " + "\n  ".join(errs))
grp = {p["site_id"]: p["group"] for p in picks}
for s in ledger: s["in_scale_test"] = grp.get(s["site_id"], "")
with open(ledger_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(ledger[0].keys())); w.writeheader(); w.writerows(ledger)
print("Selection check passed: 25 unique sites, all eligible or closed-check, no pilot sites.")
for p in picks:
    s = by_id[p["site_id"]]
    print(f"{p['group']:9} | {s['site_id']:>5} | {s['swis']:10} | {s['site_name'][:38]:38} | {s['site_op_status']:6} | {p['operator_to_verify']}")
