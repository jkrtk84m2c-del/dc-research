"""Sites owned by other channel managers ("Excluded – not my territory"). Read from config/excluded_other_cm.txt.
Used by Stage 0 (ledger), the merge (signals/contacts guard) and the coverage report."""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
LABEL = "Excluded – not my territory"


def load():
    ids, swis, names = {}, {}, {}
    for line in (ROOT / "config/excluded_other_cm.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"): continue
        key, reason = (x.strip() for x in line.split("\t", 1))
        if key.lower().startswith("swis:"): swis[key[5:].strip().upper()] = reason
        elif key.lower().startswith("name:"): names[key[5:].strip().lower()] = reason
        else: ids[key] = reason
    return ids, swis, names


def not_mine(site_id="", swis_no="", *texts):
    """Return the reason if the site is another channel manager's, else ''."""
    ids, swis, names = load()
    if site_id and site_id in ids: return ids[site_id]
    if swis_no and swis_no.strip().upper() in swis: return swis[swis_no.strip().upper()]
    blob = " ".join(t for t in texts if t).lower()
    return next((r for n, r in names.items() if n in blob), "")
