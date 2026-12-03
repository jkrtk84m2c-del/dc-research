"""Stage 3: merge ca/results/*.json -> signals.csv, contacts.csv, updated ledger, coverage report.
Validates every row against the CRM spec; invalid rows go to rejects.csv, never silently fixed.
Event-date check: every signal whose event_date is blank or before the run date must have a decision in
config/event_date_review_<state>.csv (keep / keep-flag / exclude, with a reason). "keep-flag" = judgment call:
the row is exported, its inferences start with "EVENT PASSED - KEPT AS JUDGMENT CALL: <reason>.", and it is listed in
the coverage report under "Kept, judgment call" for David to confirm. "exclude" = the project, bid or event
has passed and there is no follow-on opportunity; those rows leave signals.csv and are listed in the coverage
report under "Excluded as too old". A past-dated row with no decision is rejected, not exported.
Usage: python pipeline/merge_export.py [--scope scale_test|all] [--out ca/out]
"""
import csv, json, pathlib, collections, argparse, datetime
from crm_spec import SIGNAL_COLUMNS, CONTACT_COLUMNS, validate_signal, validate_contact
from territory import not_mine, LABEL

ROOT = pathlib.Path(__file__).resolve().parent.parent
DONE = {"TIER 1", "TIER 2", "TIER 3", "SCREENED - NO CURRENT PRIORITY SIGNAL", "EXCLUDED"}


def load_review(path):
    if not path.exists(): return {}
    return {(r["site_id"], r["signal_type"], r["event_date"], r["source_url"]): r
            for r in csv.DictReader(open(path, newline="", encoding="utf-8"))}


def main(scope, outdir):
    today = datetime.date.today().isoformat()
    review = load_review(ROOT / "config/event_date_review_ca.csv")
    too_old, flagged, territory_drops = [], [], []
    ledger_path = ROOT / "ca/ledger.csv"
    ledger = list(csv.DictReader(open(ledger_path, newline="", encoding="utf-8")))
    in_scope = [s for s in ledger if scope == "all" or s["in_scale_test"]]
    out = ROOT / outdir; out.mkdir(parents=True, exist_ok=True)
    signals, contacts, rejects, problems = [], [], [], {}
    for s in in_scope:
        f = ROOT / "ca/results" / f"{s['site_id']}.json"
        if not_mine(s["site_id"], s["swis"], s["site_name"]):
            continue  # never researched or exported; listed under LABEL in the coverage report
        if not f.exists():
            s["disposition"] = s["disposition"] or "PENDING"; problems[s["site_id"]] = "no result file"; continue
        try:
            res = json.loads(f.read_text())
        except Exception as e:
            s["disposition"] = "BLOCKED"; problems[s["site_id"]] = f"unreadable result file: {e}"; continue
        disp = res.get("disposition", "").replace("—", "-").strip()
        s["disposition"] = disp if disp in DONE | {"BLOCKED"} else "BLOCKED"
        if s["disposition"] == "BLOCKED":
            problems[s["site_id"]] = res.get("blocked_reason") or f"invalid disposition {disp!r}"
        s["tier"] = disp.replace("TIER ", "") if disp.startswith("TIER") else ""
        s["result_file"] = str(f.relative_to(ROOT)); s["checked_date"] = res.get("checked_date", "")
        for r in res.get("signals", []):
            row = {c: str(r.get(c, "") or "") for c in SIGNAL_COLUMNS}
            row["state_facility_id"] = row["state_facility_id"] or s["swis"]
            row["facility_name"] = row["facility_name"] or res.get("facility_name", s["site_name"])
            row["state"] = row["state"] or "CA"
            nm = not_mine("", row["state_facility_id"], row["facility_name"], row["summary"])
            if nm:
                territory_drops.append(f"signal: {row['facility_name']} / {row['signal_type']} / {row['event_date']}"); continue
            errs = validate_signal(row)
            if not errs and (not row["event_date"] or row["event_date"] < today):
                rv = review.get((s["site_id"], row["signal_type"], row["event_date"], row["source_url"]))
                if rv is None or rv["decision"] not in ("keep", "keep-flag", "exclude"):
                    errs = ["event date is past or blank and has no keep/keep-flag/exclude decision in config/event_date_review_ca.csv"]
                elif rv["decision"] == "exclude":
                    too_old.append({**row, "site_id": s["site_id"], "reason": rv["reason"]}); continue
                elif rv["decision"] == "keep-flag":
                    row["inferences"] = f"EVENT PASSED - KEPT AS JUDGMENT CALL: {rv['reason'].rstrip('.')}. " + row["inferences"]
                    flagged.append({**row, "site_id": s["site_id"], "reason": rv["reason"]})
            (rejects.append({"file": "signals", "site_id": s["site_id"], "errors": "; ".join(errs), **row})
             if errs else signals.append(row))
    fac = {(r["facility_name"], r["state"]) for r in signals}
    for s in in_scope:
        f = ROOT / "ca/results" / f"{s['site_id']}.json"
        if not f.exists() or s["site_id"] in problems and s["disposition"] == "BLOCKED": continue
        for r in json.loads(f.read_text()).get("contacts", []):
            row = {c: str(r.get(c, "") or "") for c in CONTACT_COLUMNS}
            if not_mine("", "", row["facility_name"], row["organization"]):
                territory_drops.append(f"contact: {row['name']} / {row['facility_name']}"); continue
            errs = validate_contact(row, fac)
            (rejects.append({"file": "contacts", "site_id": s["site_id"], "errors": "; ".join(errs), **row})
             if errs else contacts.append(row))
    seen = set(); contacts = [c for c in contacts if not ((k := (c["name"].lower(), c["email"].lower(),
                                                               c["facility_name"])) in seen or seen.add(k))]
    for name, cols, rows in [("signals.csv", SIGNAL_COLUMNS, signals), ("contacts.csv", CONTACT_COLUMNS, contacts)]:
        with open(out / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(rows)
    if rejects:
        cols = ["file", "site_id", "errors"] + sorted({k for r in rejects for k in r} - {"file", "site_id", "errors"})
        with open(out / "rejects.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(rejects)
    with open(ledger_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(ledger[0].keys())); w.writeheader(); w.writerows(ledger)

    c = collections.Counter(s["disposition"] for s in in_scope)
    screened = sum(c[k] for k in ("TIER 1", "TIER 2", "TIER 3", "SCREENED - NO CURRENT PRIORITY SIGNAL"))
    assert sum(c.values()) == len(in_scope)
    lines = [f"# Coverage report — {scope} — {datetime.date.today()}", "",
             "*Computed by `pipeline/merge_export.py` from the ledger and result files.*", "",
             f"- Sites in scope: **{len(in_scope)}**",
             f"- Done (result saved, valid disposition): **{len(in_scope) - c['BLOCKED'] - c['PENDING']}**",
             f"- Failed — BLOCKED: **{c['BLOCKED']}** · not run — PENDING: **{c['PENDING']}**", ""]
    lines += ["| Disposition | Sites |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(c.items())]
    lines += ["", f"Tier 1+2+3 + no-signal = {screened} (eligible screened); + excluded/blocked/pending = {len(in_scope)}",
              "", f"- signals.csv rows: {len(signals)} · excluded as too old: {len(too_old)} · kept as judgment call: {len(flagged)} · contacts.csv rows: {len(contacts)} · rows rejected by validation: {len(rejects)}"]
    if problems:
        lines += ["", "## Sites not done, and why", "", "| Site ID | Site | Status | Reason |", "|---|---|---|---|"]
        lines += [f"| {s['site_id']} | {s['site_name']} | {s['disposition']} | {problems[s['site_id']]} |"
                  for s in in_scope if s["site_id"] in problems]
    nm_sites = [x for x in ledger if x["reason"].startswith(LABEL)]
    lines += ["", f"## {LABEL} ({len(nm_sites)} site{'s' if len(nm_sites) != 1 else ''})", "",
              "Other channel managers' sites (`config/excluded_other_cm.txt`). Not researched, not in any site list, "
              "and never exported to signals.csv or contacts.csv.", "",
              "| Site ID | SWIS | Site | Status | Reason |", "|---|---|---|---|---|"]
    lines += [f"| {x['site_id']} | {x['swis']} | {x['site_name']} | {LABEL} | {x['reason'][len(LABEL) + 2:]} |" for x in nm_sites]
    lines += ["", f"Rows dropped at merge because they named one of these sites: {len(territory_drops)}"
              + ("" if not territory_drops else " (" + "; ".join(territory_drops) + ")")]
    lines += ["", f"## Excluded as too old ({len(too_old)} signals)", "",
              "Event already passed (bid closed or awarded, construction finished) with no follow-on opportunity. "
              "Not in signals.csv; decisions in `config/event_date_review_ca.csv`.", ""]
    if too_old:
        lines += ["| Site ID | Facility | Signal type | Event date | Why excluded | Source |", "|---|---|---|---|---|---|"]
        lines += [f"| {r['site_id']} | {r['facility_name']} | {r['signal_type']} | {r['event_date'] or '(blank)'} | "
                  f"{r['reason']} | {r['source_url']} |" for r in too_old]
    else:
        lines += ["None."]
    lines += ["", f"## Kept, judgment call ({len(flagged)} signals)", "",
              "Event or document date has passed, but a source documents a possible follow-on, so the row was kept "
              "(when in doubt, keep). These are in signals.csv; their inferences start with "
              "\"EVENT PASSED - KEPT AS JUDGMENT CALL\". Confirm or reject them when sorting the inbox.", ""]
    if flagged:
        lines += ["| Site ID | Facility | Signal type | Event date | Why kept |", "|---|---|---|---|---|"]
        lines += [f"| {r['site_id']} | {r['facility_name']} | {r['signal_type']} | {r['event_date'] or '(blank)'} | "
                  f"{r['reason']} |" for r in flagged]
    else:
        lines += ["None."]
    full = collections.Counter(s["status"] for s in ledger)
    lines += ["", f"Whole ledger: {len(ledger)} Site IDs → {dict(full)}"]
    (out / "coverage_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--scope", default="scale_test"); ap.add_argument("--out", default="ca/out")
    a = ap.parse_args(); main(a.scope, a.out)
