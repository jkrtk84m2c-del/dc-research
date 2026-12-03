"""CRM import format, spec v1.2 (as supplied by David, 2026-12-02). Single source of truth."""

SIGNAL_COLUMNS = ["facility_name", "state", "epa_facility_id", "state_facility_id", "operator",
                  "signal_type", "event_date", "summary", "source_url", "source_date", "evidence_grade",
                  "facts", "inferences", "suggested_disposition", "suggested_next_action"]

CONTACT_COLUMNS = ["name", "organization", "org_type", "title", "functional_role", "email", "email_status",
                   "phone", "phone_status", "facility_name", "state", "source_url", "notes"]

SIGNAL_TYPES = {
    "ETLF designation / elevated-temperature regulatory action", "Other regulatory / compliance",
    "Elevated temperature (no regulatory action)", "Operational failure", "Expansion / new cell",
    "Capital project", "Bid / RFP (incl. municipal)", "Permit action", "Remediation", "Customer request", "Other"}

# A = official primary record (agency, owner, permit document); B = aggregator / secondary trade source;
# C = news, marketing or indirect. (Agreed 2026-12-02.)
EVIDENCE_GRADES = {"A", "B", "C"}
DISPOSITIONS = {"New", "Promote", "Monitor", "Reject"}
ORG_TYPES = {"Waste operator", "Civil engineering firm", "O&M contractor", "SSP", "Certified installer",
             "Municipality", "Regulator", "Other"}
FUNCTIONAL_ROLES = {"Site decision-maker (EM/GOM)", "Regional approver", "Project engineer",
                    "Corporate finance/engineering/gas ops", "O&M lead", "Procurement", "Partner", "Regulator", "Other"}
CONTACT_STATUSES = {"Verified", "Unverified", "Bounced"}  # research-found = Unverified, always
STATES = {"CA", "NV", "OR", "WA", "AZ", "UT", "ID"}
# operator = parent company as named in the CRM, or the agency name for public sites (David, 2026-12-02).
PARENT_OPERATORS = {"WM", "Republic Services", "Waste Connections", "Recology"}
PARENT_VARIANTS = {"WM": ("waste management", "wm of", "wm inc", "wm,", "usa waste"),
                   "Republic Services": ("republic services", "allied waste", "browning-ferris", "bfi "),
                   "Waste Connections": ("waste connections",), "Recology": ("recology",)}
LEGAL_ENTITY_MARKERS = ("(", ")", " Inc", "Inc.", " LLC", "L.L.C", " Corp", "d/b/a", "Waste Management of", "Waste Management, Inc", "Browning-Ferris")


def validate_signal(r):
    errs = []
    if not r.get("source_url", "").strip(): errs.append("source_url missing (row would be skipped on import)")
    if r.get("signal_type") not in SIGNAL_TYPES: errs.append(f"bad signal_type {r.get('signal_type')!r}")
    if r.get("evidence_grade") not in EVIDENCE_GRADES: errs.append(f"bad evidence_grade {r.get('evidence_grade')!r}")
    if r.get("suggested_disposition", "") and r["suggested_disposition"] not in DISPOSITIONS:
        errs.append(f"bad suggested_disposition {r['suggested_disposition']!r}")
    if r.get("state") not in STATES: errs.append(f"bad state {r.get('state')!r}")
    if not r.get("facility_name", "").strip(): errs.append("facility_name missing")
    op = r.get("operator", "")
    if op not in PARENT_OPERATORS and any(m in op for m in LEGAL_ENTITY_MARKERS):
        errs.append(f"operator looks like a legal entity, not a parent/agency name: {op!r}")
    # A name that starts like a parent ("Republic Services, Inc.", "Waste Management of Alameda County",
    # "Waste Connections of California") must be written as the parent itself, or the CRM suggests a new
    # organization on import. Agency names that merely contain "Waste Management" are fine.
    low = op.lower()
    for parent, variants in PARENT_VARIANTS.items():
        if op != parent and any(low.startswith(v) for v in variants):
            errs.append(f"operator {op!r} must be the parent name {parent!r}")
    return errs


def validate_contact(r, signal_facilities):
    errs = []
    if not r.get("name", "").strip(): errs.append("name missing")
    if r.get("org_type") and r["org_type"] not in ORG_TYPES: errs.append(f"bad org_type {r['org_type']!r}")
    if r.get("functional_role") and r["functional_role"] not in FUNCTIONAL_ROLES:
        errs.append(f"bad functional_role {r['functional_role']!r}")
    for f in ("email_status", "phone_status"):
        if r.get(f) and r[f] not in CONTACT_STATUSES: errs.append(f"bad {f} {r[f]!r}")
        if r.get(f) == "Verified": errs.append(f"{f}=Verified not allowed for research-found contacts")
    for f in ("email", "phone"):
        if any(s in r.get(f, "") for s in (";", ",", " / ")): errs.append(f"more than one {f} in cell")
    if r.get("state") and r["state"] not in STATES: errs.append(f"bad state {r['state']!r}")
    if r.get("facility_name") and (r["facility_name"], r.get("state")) not in signal_facilities:
        errs.append("facility_name+state does not match any signals.csv row")
    return errs
