"""Per-site summary table + date-format and source-access notes, generated from ca/results/*.json (code, no AI).
Appends to ca/out/coverage_report.md. Usage: python pipeline/site_summary.py"""
import csv, json, pathlib, re, collections
ROOT = pathlib.Path(__file__).resolve().parent.parent
ledger = [s for s in csv.DictReader(open(ROOT / "ca/ledger.csv")) if s["in_scale_test"]]
order = {"TIER 1": 0, "TIER 2": 1, "TIER 3": 2, "SCREENED - NO CURRENT PRIORITY SIGNAL": 3, "EXCLUDED": 4, "BLOCKED": 5}
rows, host_sites = [], collections.defaultdict(set)
exported = collections.defaultdict(list)
for r in csv.DictReader(open(ROOT / "ca/out/signals.csv")): exported[r["facility_name"]].append(r)
review = list(csv.DictReader(open(ROOT / "config/event_date_review_ca.csv"))) if (ROOT / "config/event_date_review_ca.csv").exists() else []
too_old = collections.Counter(r["site_id"] for r in review if r["decision"] == "exclude")
HOST = re.compile(r"\b((?:[a-z0-9-]+\.)+(?:gov|org|com|co|info|net))\b", re.I)
for s in ledger:
    d = json.loads((ROOT / "ca/results" / f"{s['site_id']}.json").read_text())
    sc = d.get("scores") or {}
    exp = exported[d.get("facility_name", s["site_name"])]
    grades = collections.Counter(x.get("evidence_grade", "") for x in exp)
    lim = " ".join(map(str, d.get("limitations", []) if isinstance(d.get("limitations"), list) else [d.get("limitations", "")]))
    for h in HOST.findall(lim):
        if any(w in lim.lower() for w in ("refus", "block", "403", "resolve", "unreach")): host_sites[h.lower()].add(s["site_name"])
    rows.append((order.get(d["disposition"], 9), s["site_id"], d.get("facility_name", s["site_name"]), s["in_scale_test"] + (" · customer" if s["is_customer"] else ""),
                 d["disposition"].replace("SCREENED - NO CURRENT PRIORITY SIGNAL", "No signal"),
                 f"{sc.get('evidence_strength','')}/{sc.get('commercial_timing','')}/{sc.get('technical_relevance','')}",
                 len(exp), too_old[s["site_id"]], " ".join(f"{g}:{n}" for g, n in sorted(grades.items())),
                 len(d.get("contacts", [])), d.get("review_date", "")))
rows.sort()
out = ["", "## Per-site results", "",
       "| Site ID | Site | Group | Disposition | Scores E/T/R | Signals exported | Too old | Grades (exported) | Contacts | Review date |",
       "|---|---|---|---|---|---|---|---|---|---|"]
out += [f"| {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7] or ''} | {r[8]} | {r[9]} | {r[10]} |" for r in rows]
sig = list(csv.DictReader(open(ROOT / "ca/out/signals.csv")))
part = [r for r in sig if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["event_date"])]
out += ["", "## Data notes", "",
        f"- {len(part)} of {len(sig)} signal rows have a partial or blank `event_date` (e.g. '2026-02', '2019', or no date in the source). "
        "Dates are kept as the source gives them rather than invented.",
        "- Grade B rows: the document was identified but could not be opened (blocked host or aggregator listing).", "",
        "## Hosts that refused the site jobs (limits what could be verified)", ""]
out += [f"- `{h}`: {', '.join(sorted(v))}" for h, v in sorted(host_sites.items())]
with open(ROOT / "ca/out/coverage_report.md", "a") as f: f.write("\n".join(out) + "\n")
print("\n".join(out))
