"""Pick the 25-site scale-test sample from ca/ledger.csv (deterministic, code only) and mark in_scale_test=Y.
Mix (agreed 2026-12-02): ~12 active private, ~8 active municipal, ~3 closed-with-GCCS candidates,
+ Mid-Valley and Prima Deshecha (pilot leads). Pilot sites excluded. Customers allowed.
Operator is not a CSV field; private vs municipal is a first guess from Point of Contact / name and is
verified in each site job.
"""
import csv, re, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
PILOT = ["el sobrante", "potrero hills", "kiefer", "bowerman", "keller canyon"]
FORCED = ["mid-valley", "prima deshecha"]
PRIVATE = r"waste management|\bwm\b|republic|waste connections|recology|athens|allied|usa waste|norcal|burrtec|hilmar"
PUBLIC = r"county|city of|\bcity\b|district|authority|department|public works|sanitation|\bjpa\b|agency"
TARGET = {"private": 12, "municipal": 8, "closed": 3}


def poc_lookup(inventory):
    poc = collections.defaultdict(set)
    with open(inventory, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f): poc[r["Site ID"].strip()].add(r["Point of Contact"].strip())
    return {k: " ".join(v) for k, v in poc.items()}


def spread(sites, n):
    """Round-robin across counties (SWIS prefix) so the sample isn't clustered; Permitted sites first."""
    by_cty = collections.defaultdict(list)
    for s in sorted(sites, key=lambda s: (s["site_reg_status"].lower() != "permitted", s["site_name"])):
        by_cty[s["swis"][:2]].append(s)
    out, queues = [], [by_cty[k] for k in sorted(by_cty)]
    while len(out) < n and any(queues):
        for q in queues:
            if q and len(out) < n: out.append(q.pop(0))
    return out


def main(inventory):
    path = ROOT / "ca/ledger.csv"
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    poc = poc_lookup(inventory)
    def is_pilot(s): return any(p in s["site_name"].lower() for p in PILOT)
    pool = [s for s in rows if s["status"] in ("ELIGIBLE", "UNRESOLVED") and not is_pilot(s)]
    forced = [s for s in pool if any(f in s["site_name"].lower() for f in FORCED)]
    rest = [s for s in pool if s not in forced]
    pick = {"lead": forced}
    for s in rest:
        s["_who"] = poc.get(s["site_id"], "") + " " + s["site_name"]
    active = [s for s in rest if s["status"] == "ELIGIBLE"]
    pick["private"] = spread([s for s in active if re.search(PRIVATE, s["_who"], re.I)], TARGET["private"])
    pick["municipal"] = spread([s for s in active if s not in pick["private"] and re.search(PUBLIC, s["_who"], re.I)],
                               TARGET["municipal"])
    pick["closed"] = spread([s for s in rest if s["status"] == "UNRESOLVED"
                             and s["site_reg_status"].lower() == "permitted"], TARGET["closed"])
    chosen = {s["site_id"]: grp for grp, ss in pick.items() for s in ss}
    short = 25 - len(chosen)
    if short > 0:  # top up from remaining active sites
        for s in spread([s for s in active if s["site_id"] not in chosen], short): chosen[s["site_id"]] = "top-up"
    for s in rows:
        s.pop("_who", None)
        s["in_scale_test"] = chosen.get(s["site_id"], "")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(f"{len(chosen)} sites selected:")
    for s in rows:
        if s["in_scale_test"]:
            print(f"  {s['in_scale_test']:9} {s['site_id']:>6} {s['swis']:11} {s['site_name'][:45]:45} "
                  f"{s['site_op_status']:10} {'customer' if s['is_customer'] else ''}")


if __name__ == "__main__":
    import sys; main(sys.argv[1])
