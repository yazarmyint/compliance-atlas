"""Shared constants for the compliance-atlas dataset builders."""

VERIFIED_DATE = "2026-07-16"

# ---------------------------------------------------------------------------
# Data re-verification passes (AUDIT-FINDINGS SS22).
#
# last_verified is a claim about when a row's facts were last checked against an
# authoritative source, so it is bumped only where that is true. A row earns a
# pass's date on exactly one of three bases:
#
#   A  its license_requirement changed in that pass
#   B  its sources changed in that pass
#   C  the licensing constant governing it was re-fetched live in that pass and
#      confirmed still correct (a PASS is a verification, not a non-event)
#
# A and C are both derived from the pass's LIC-key set: it names every constant
# whose governing authoritative source was actually fetched on that date, whether
# the string changed or passed. Constants absent from every set were NOT re-checked
# at all, so rows resting solely on them keep their authoring date. That is the
# point of the mechanism, and it is why the 2026-07-19 pass moved 324 of 378 rows
# rather than all of them. Do not add a key without fetching its source.
#
# Passes are applied in order by REVERIFY_PASSES, so a row touched by more than one
# pass ends on the latest date that actually verified something it rests on.
# ---------------------------------------------------------------------------
REVERIFY_DATE = "2026-07-19"

# (dict name, key) pairs re-derived or re-confirmed against a live fetch on 2026-07-19.
REVERIFIED_LIC_KEYS = {
    # Purview service description per-feature tables
    ("LIC", "labels_manual"), ("LIC", "labels_auto"), ("LIC", "label_encryption"),
    ("LIC", "customer_key"), ("LIC", "classification_analytics"), ("LIC", "dlp_core"),
    ("LIC", "dlp_teams"), ("LIC", "dlp_endpoint"), ("LIC", "retention_basic"),
    ("LIC", "retention_advanced"), ("LIC", "records"), ("LIC", "audit_std"),
    ("LIC", "audit_prem"), ("LIC", "ediscovery_std"), ("LIC", "irm"), ("LIC", "cc"),
    ("LIC", "ib"), ("LIC", "cm"),
    # Entra licensing article
    ("ENTRA_LIC", "ca"), ("ENTRA_LIC", "mfa"), ("ENTRA_LIC", "id_protection"),
    ("ENTRA_LIC", "pim"), ("ENTRA_LIC", "gov_core"), ("ENTRA_LIC", "gov_lcw"),
    ("ENTRA_LIC", "free"),
    # Defender service description + Defender XDR prerequisites
    ("DEFENDER_LIC", "mde_p1"), ("DEFENDER_LIC", "mde_p2"), ("DEFENDER_LIC", "mdvm"),
    ("DEFENDER_LIC", "mdo_p1"), ("DEFENDER_LIC", "mdo_p2"), ("DEFENDER_LIC", "mdi"),
    ("DEFENDER_LIC", "mdca"), ("DEFENDER_LIC", "xdr"),
    # Sentinel billing article (+ Partner Center announcement for the 50 GB tier)
    ("SENTINEL_LIC", "ingest"), ("SENTINEL_LIC", "retention"), ("SENTINEL_LIC", "soar"),
    ("SENTINEL_LIC", "included"),
    # Azure pricing page for Defender for Cloud
    ("MDC_LIC", "foundational"), ("MDC_LIC", "cspm"), ("MDC_LIC", "workload"),
}

# ---------------------------------------------------------------------------
# Completion pass, 2026-07-20 (AUDIT-FINDINGS SS22.11). The eight constants the
# 2026-07-19 pass left unverified, and the five source families it did not reach,
# were fetched live on 2026-07-20. Nothing is now carried as "not re-verified".
# ---------------------------------------------------------------------------
REVERIFY_DATE_2 = "2026-07-20"

# (dict name, key) pairs re-derived or re-confirmed against a live fetch on 2026-07-20.
#   INTUNE_LIC p1, p1_ca, epm      - Intune licensing article + planning guide step 3
#   MDC_LIC servers_p1, servers_p2 - Defender for Servers plan-selection / overview / FAQ
#   MDC_LIC dashboard              - update-regulatory-compliance-packages prerequisites
#   SENTINEL_LIC free_benefit      - Microsoft 365 Sentinel benefit offer page
#   LIC dspm, dspm_ai              - DSPM get-started + DSPM-for-AI prerequisites
REVERIFIED_LIC_KEYS_2 = {
    ("INTUNE_LIC", "p1"), ("INTUNE_LIC", "p1_ca"), ("INTUNE_LIC", "epm"),
    ("MDC_LIC", "servers_p1"), ("MDC_LIC", "servers_p2"), ("MDC_LIC", "dashboard"),
    ("SENTINEL_LIC", "free_benefit"),
    ("LIC", "dspm"), ("LIC", "dspm_ai"),
}

# Rows whose sources array changed on 2026-07-19 (basis B, PR-038 URL currency).
REVERIFIED_SOURCE_ROWS = {
    "171-3-14-6-sentinel", "171-3-3-4-sentinel", "171-3-3-5-sentinel", "171-3-4-1-intune",
    "53-au-6-sentinel", "53-ia-5-entra", "53-ir-4-sentinel", "53-si-4-sentinel",
    "csf-de-ae-02-sentinel", "csf-de-ae-03-sentinel", "csf-de-cm-01-sentinel",
    "csf-id-am-01-intune", "csf-pr-aa-01-entra", "csf-pr-aa-02-entra",
    "csf-rs-mi-01-02-sentinel", "dpr-j35-intune", "dpr-j38-mdc", "dpr-j40-sentinel",
    "gdpr-32-1-b-sentinel", "gdpr-32-1-d-sentinel", "gdpr-33-34-sentinel",
    "glba-314-4-c2-intune", "glba-314-4-c8-sentinel", "glba-314-4-d-sentinel",
    "glba-314-4-h-sentinel", "hipaa-308-a1-d-sentinel", "hipaa-308-a5-b-mdc",
    "hipaa-310-d1-intune", "iso-a-5-17-entra", "iso-a-5-25-sentinel",
    "iso-a-5-26-sentinel", "iso-a-5-9-intune", "iso-a-8-16-sentinel", "iso-a-8-7-mdc",
    "pci-10-4-1-sentinel", "pci-10-7-2-sentinel", "pci-8-2-1-entra",
    "soc2-cc6-8-defender", "soc2-cc6-8-mdc", "soc2-cc7-2-sentinel",
    "soc2-cc7-3-sentinel", "soc2-cc7-4-sentinel",
}


# ---------------------------------------------------------------------------
# Pass 3, 2026-11-14 (AUDIT-FINDINGS SS37). The first pass after the atlas went
# quiet for about three months. Scope was every licensing constant, not only the
# ones past cadence, so that all six dicts restart their clocks together.
# ---------------------------------------------------------------------------
REVERIFY_DATE_3 = "2026-11-14"

# (dict name, key) pairs re-derived or re-confirmed against a live fetch on 2026-11-14.
# 48 of the 49 licensing constants. A key is listed only if its source was fetched that day.
REVERIFIED_LIC_KEYS_3 = {
    # Purview service description (page revised 2026-11-06), DSPM get-started, DSPM for AI
    # considerations, Audit overview. ("LIC", "ib") is deliberately ABSENT: the service
    # description's Information Barriers section no longer lists SKUs and no fetched page
    # confirmed them, so rows resting on it keep their July date.
    ("LIC", "labels_manual"), ("LIC", "labels_auto"), ("LIC", "label_encryption"),
    ("LIC", "customer_key"), ("LIC", "classification_analytics"), ("LIC", "dlp_core"),
    ("LIC", "dlp_teams"), ("LIC", "dlp_endpoint"), ("LIC", "retention_basic"),
    ("LIC", "retention_advanced"), ("LIC", "records"), ("LIC", "audit_std"),
    ("LIC", "audit_prem"), ("LIC", "ediscovery_std"), ("LIC", "irm"), ("LIC", "cc"),
    ("LIC", "cm"), ("LIC", "dspm"), ("LIC", "dspm_ai"),
    # Entra licensing article + ID Governance licensing fundamentals
    ("ENTRA_LIC", "ca"), ("ENTRA_LIC", "mfa"), ("ENTRA_LIC", "id_protection"),
    ("ENTRA_LIC", "pim"), ("ENTRA_LIC", "gov_core"), ("ENTRA_LIC", "gov_lcw"),
    ("ENTRA_LIC", "free"),
    # Intune licensing article + planning guide + Intune pricing page
    ("INTUNE_LIC", "p1"), ("INTUNE_LIC", "p1_ca"), ("INTUNE_LIC", "epm"),
    # Defender service description, Defender for Office 365 service description, Defender XDR
    # prerequisites, Defender for Endpoint Plan 1 article, MDVM capabilities article
    ("DEFENDER_LIC", "mde_p1"), ("DEFENDER_LIC", "mde_p2"), ("DEFENDER_LIC", "mdvm"),
    ("DEFENDER_LIC", "mdo_p1"), ("DEFENDER_LIC", "mdo_p2"), ("DEFENDER_LIC", "mdi"),
    ("DEFENDER_LIC", "mdca"), ("DEFENDER_LIC", "xdr"),
    # Sentinel billing article, Sentinel pricing page, data lake overview, log plans,
    # Microsoft 365 benefit offer page, Partner Center announcements Jun/Sep/Oct/Nov 2026
    ("SENTINEL_LIC", "ingest"), ("SENTINEL_LIC", "retention"), ("SENTINEL_LIC", "free_benefit"),
    ("SENTINEL_LIC", "soar"), ("SENTINEL_LIC", "included"),
    # Defender for Cloud pricing page, CSPM concept, Servers overview / plan selection / FAQ,
    # assign-standards prerequisites, data-ingestion benefit
    ("MDC_LIC", "foundational"), ("MDC_LIC", "cspm"), ("MDC_LIC", "servers_p1"),
    ("MDC_LIC", "servers_p2"), ("MDC_LIC", "workload"), ("MDC_LIC", "dashboard"),
}

# Rows whose sources array changed on 2026-11-14: the Intune "monitor device encryption"
# article moved from /intune/device-management/ to /intune/device-configuration/endpoint-security/
# (check_urls REDIRECT). The cited page is the same article at its new address.
REVERIFIED_SOURCE_ROWS_3 = {
    "dpr-j48-intune", "171-3-13-16-intune", "53-sc-28-intune",
}


# When the next full re-verification pass is due (REVIEW-2026-11 E-03). Shown to the reader on the
# landing page and the about page, beside the date of the last pass, so a reader can tell when the
# atlas is overdue. Hand-set when a pass closes, never computed from the clock: the page must show
# the promise as it was made, so an overdue atlas shows a date in the past. The build asserts it
# falls after the latest pass in lic_pass_ledger() and within the twice-a-year promise the about
# page makes (at most NEXT_PASS_MAX_DAYS after it), and the maintenance report warns once it passes.
NEXT_PASS_DUE = "2027-05-14"
NEXT_PASS_MAX_DAYS = 184


def lic_pass_ledger():
    """Every re-verification pass as (date, licensing keys, source rows), in date order.

    The single list both consumers read: reverify_passes() derives last_verified from
    it, and the staleness report in assemble.py derives each constant's verification
    date from it. Add a pass here and nowhere else.
    """
    return [
        (REVERIFY_DATE, REVERIFIED_LIC_KEYS, REVERIFIED_SOURCE_ROWS),
        (REVERIFY_DATE_2, REVERIFIED_LIC_KEYS_2, frozenset()),
        (REVERIFY_DATE_3, REVERIFIED_LIC_KEYS_3, REVERIFIED_SOURCE_ROWS_3),
    ]


def reverified_license_strings(keys=None):
    """The literal license strings governed by a constant re-verified in a pass."""
    dicts = lic_dicts()
    out = set()
    for dict_name, key in (REVERIFIED_LIC_KEYS if keys is None else keys):
        value = dicts[dict_name][key]
        assert value, f"re-verified key names an empty constant: {dict_name}[{key!r}]"
        out.add(value)
    return out


def reverify_passes():
    """Re-verification passes in date order: (date, license strings, source rows).

    Applied in this order, so a row covered by more than one pass ends on the
    latest date that verified something it actually rests on.
    """
    return [(date, reverified_license_strings(keys), source_rows)
            for date, keys, source_rows in lic_pass_ledger()]

# ---------------------------------------------------------------------------
# Maintenance triggers (PR-050), the forward-looking twin of the re-verification
# ledger above. That ledger records what WAS verified; this table records what is
# DUE. Both use the same (dict name, key) coordinate vocabulary, which is why they
# live side by side, and why a coordinate here can be validated against the very
# constants defined below it.
#
# THE ONE RULE: everything in this block is DECLARATIVE. Static dates, static text,
# static integers. Nothing here is derived from the current date, and nothing
# derived from the current date is ever written back into it. Staleness is
# EVALUATED in assemble.py and EMITTED to stderr; it is never stored, because a
# stored staleness value would put a moving field into compliance-atlas.json and
# destroy the empty-diff drift check that a rebuild depends on.
#
# This table is the SINGLE definition of a trigger. docs/MAINTENANCE.md points here
# and does not restate them; two copies would drift, which is the defect PR-050 was
# raised about in the first place.
# ---------------------------------------------------------------------------

TRIGGER_TYPES = ("licensing", "naming", "retirement", "framework", "sovereign", "watch")

# Cadence per trigger type, in days. `None` means the trigger has no clock of its
# own: its next_review is a fixed announced date, re-set by hand when it passes.
TYPE_CADENCE = {
    "licensing":  90,   # fastest-moving field in the dataset (AUDIT-FINDINGS SS22.2)
    "naming":     120,  # SKU and product renames; the class that produced PR-035
    "retirement": None, # announced date; next_review = that date minus a 90-day lead
    "framework":  365,  # clause text and regulation text move in years, not months
    "sovereign":  180,  # gov-cloud gap lists; features reach GCC High/DoD late
    "watch":      365,  # informational, no action expected
}

# Staleness classes for the LICENSING CONSTANTS, which are the unit of re-verification.
# Not for rows: a row's last_verified is DERIVED from these constants by the passes
# above (assemble.py), so warning per row would print 370 lines saying what 49 lines
# already say. 370 of 378 rows rest on at least one of these; the other 8 are the
# `licensing_model: "n/a"` boundary rows, which carry no licensing claim and age at
# framework speed under the "boundary" class.
STALENESS_CLASSES = {
    "consumption": {
        "cadence_days": 90,
        "dicts": ("SENTINEL_LIC", "MDC_LIC"),
        "why": "Meters, promotional windows, and preview-to-GA transitions, which move on "
               "Azure pricing-page cadence rather than SKU-table cadence. Both PR-036 misses "
               "were here.",
    },
    "sku-volatile": {
        "cadence_days": 120,
        "dicts": ("DEFENDER_LIC", "ENTRA_LIC", "INTUNE_LIC"),
        "why": "The rename-prone SKU families. SS22.2 shows 7 of 8 DEFENDER_LIC keys changed in one "
               "pass, five of them for a single genuine upstream rename (PR-035); the Intune Suite "
               "restructure and Entra's E7/F1/F3 additions landed in the same six-month window.",
    },
    "sku-stable": {
        "cadence_days": 180,
        "dicts": ("LIC",),
        "why": "Purview, held against one authoritative source (the service description per-feature "
               "tables) on one publisher cadence. SS22.2 looks volatile at 14 of 20 keys changed, but "
               "12 of those 14 were a single systemic authoring defect (the Office 365 entitlement "
               "path, missing from 12 constants at once, SS22.4) and 9 were one Purview Suite naming "
               "catch-up. Only 3 keys showed genuine upstream movement, and 2 of those 3 were add-on "
               "SKU renames, which the RETIRED_NAMES lint catches without a clock. Treat 180 as a "
               "prior, not a measurement: it rests on a single pass over a dataset three days old, "
               "so recalibrate it from `last_executed` history once real cycles have run.",
    },
    "sovereign": {
        "cadence_days": 180,
        "dicts": ("GOV", "ENTRA_GOV", "INTUNE_GOV", "DEFENDER_GOV", "SENTINEL_GOV", "MDC_GOV"),
        "why": "Government-cloud availability notes. Features reach GCC High and DoD late and gap "
               "lists shrink without announcement, so a note can go stale in the generous direction "
               "(a gap that has closed) or the harmful one (a feature withdrawn). Clock added in "
               "pass 3 (2026-11-14); until then these strings had no verification date at all.",
    },
    "boundary": {
        "cadence_days": 365,
        "dicts": (),
        "why": "The 8 `licensing_model: \"n/a\"` rows. A `Not Covered` verdict rests on framework "
               "text, not on a licensing constant, so it ages at framework speed.",
    },
}

# Renames the project has already confirmed. The lint in assemble.py warns when a
# retired name appears UN-GLOSSED — that is, not inside a "(formerly ...)" or
# "(ABBR; formerly ...)" construction, which is the form the atlas deliberately uses
# so holders of older paperwork still recognise a SKU.
#
# LIMITATION, and it matters: this is a deny-list, so it is a REGRESSION check, not a
# discovery mechanism. It cannot catch a rename nobody has heard of yet; it would not
# have caught PR-035 before the rename was known. What it does guarantee is that once
# a rename is fixed, the old name can never quietly come back, and that "Defender
# family renames are frequent" stops being a note and becomes an assertion. Add a pair
# here whenever a re-verification pass confirms a rename (runbook Step 2, naming).
RETIRED_NAMES = [
    {"current": "Microsoft Defender Suite",
     "retired": ["Microsoft 365 E5 Security"],
     "note": "PR-035. Six DEFENDER_LIC strings carry the glossed form deliberately."},
    {"current": "Microsoft Entra ID",
     "retired": ["Azure Active Directory", "Azure AD"],
     "note": "Retired 2023; docs/AUTHORING.md SSAdd a product calls this out explicitly."},
    {"current": "Microsoft Defender for Cloud Apps",
     "retired": ["Microsoft Cloud App Security", "MCAS"],
     "note": "SOLUTIONS['Defender for Cloud Apps'] carries the glossed form."},
    {"current": "Microsoft Defender XDR",
     "retired": ["Microsoft 365 Defender", "Microsoft Threat Protection", "MTP"],
     "note": "Two renames deep: MTP -> M365 Defender -> Defender XDR."},
    {"current": "Microsoft Purview eDiscovery (unified)",
     "retired": ["Advanced eDiscovery", "eDiscovery (Premium)"],
     "note": "Classic eDiscovery retired Aug 2025; the atlas already reflects the unified experience."},
    {"current": "learn.microsoft.com/intune",
     "retired": ["/mem/intune"],
     "note": "Intune docs migrated off the /mem/ path."},
    {"current": "intune/fundamentals/licensing",
     "retired": ["intune/fundamentals/licenses"],
     "note": "The canonical Intune licensing article moved; the old path still redirects."},
]

# ---------------------------------------------------------------------------
# Spelling lint (session 12). Beside RETIRED_NAMES because both are un-glossed-token guards, but this
# one is BUILD-FAILING, not advisory: RETIRED_NAMES emits a NAMING warning you can ship past unless
# --strict-maintenance is set; a banned spelling in shipped bytes is a plain defect and fails the
# build outright (build_html.py exits non-zero). The atlas standard is American English -- "license"
# for both noun and verb -- and a mid-session manual edit had leaked British "licence" into the
# reader-facing band definitions (AUDIT-FINDINGS §30).
#
# Each pair is (banned_substring, correct); matched case-insensitively, so one entry also catches the
# plural (licences -> licenses) and any casing.
BANNED_SPELLINGS = [("licence", "license")]

# What the lint scans: the two build OUTPUTS plus the docs a reader can actually reach.
#
# What it deliberately does NOT scan, and why:
#   - build/*.py source -- comments are not shipped output; the outputs they generate are scanned.
#   - AUDIT-FINDINGS.md, PROJECT-REVIEW.md, CONTENT-REVIEW.md, FRAMEWORK-SELECTION.md -- DATED
#     RECORDS. Their history is not retro-edited, and §30's own drift ledger quotes the British
#     before-strings into AUDIT-FINDINGS, which a lint scanning it would flag as a violation of the
#     very fix it documents.
# Paths are repo-root-relative; a target that does not exist is skipped, not an error.
SPELLING_LINT_TARGETS = [
    "compliance-atlas.json", "compliance-atlas.html",
    "README.md", "CHANGELOG.md", "LICENSE-CONTENT.md",
    "docs/AUTHORING.md", "docs/MAINTENANCE.md", "tools/README.md",
]

# Exact substrings allowed to carry a banned spelling -- reserved for a future verbatim external
# quotation whose source uses British spelling. Empty today: nothing shippable legitimately needs it.
# A line containing any allow-substring is skipped whole (coarse by design; revisit if it ever holds
# more than a handful of entries).
SPELLING_ALLOW = []


def scan_banned_spellings(root, targets=None):
    """Return [(relpath, lineno, line, banned, correct), ...] for every banned spelling in the
    shippable files under `root`. Pure and root-parameterized so it can be pointed at a scratch copy
    to prove it fires (see the session-12 gate). Skips any line matching a SPELLING_ALLOW entry."""
    import os as _os, re as _re
    targets = SPELLING_LINT_TARGETS if targets is None else targets
    hits = []
    for rel in targets:
        path = _os.path.join(root, rel)
        if not _os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                if any(a in line for a in SPELLING_ALLOW):
                    continue
                for banned, correct in BANNED_SPELLINGS:
                    if _re.search(banned, line, _re.IGNORECASE):
                        hits.append((rel, lineno, line.rstrip("\n"), banned, correct))
    return hits

# ---------------------------------------------------------------------------
# The trigger table.
#
# 20 entries migrated from the prose list in docs/MAINTENANCE.md, verbatim except
# TRG-SENTINEL-E5-GRANT and TRG-DEFENDER-SUITE-NAME, whose prose was confirmed wrong
# against this file and corrected in the move (see the PR-050 commit message).
#
# 3 further entries — TRG-ENTRA-LICENSING, TRG-SENTINEL-PRICING-MODEL,
# TRG-MDC-WORKLOAD-METERS — were ADDED here, not migrated. The prose list named no
# owner for ENTRA_LIC's 7 keys, SENTINEL_LIC's soar/included, or MDC_LIC's workload:
# 10 licensing constants, governing real rows, that nothing was scheduled to re-check.
# The "every licensing constant is claimed by a trigger" assertion in assemble.py
# found them on its first run. That is the entire argument for this table existing.
#
# next_review dates are HAND-SEEDED and deliberately staggered across each class
# rather than derived from a common start date. The whole atlas was verified in two
# bulk passes on consecutive days, so a derived clock would bring every trigger of a
# type due on the same morning. Staggering turns one unreadable wave into batches.
# ---------------------------------------------------------------------------
MAINTENANCE = [
    # ---- framework and regulatory milestones -------------------------------
    {"id": "TRG-CMMC-PHASE2", "type": "framework", "framework": "nist-800-171", "cadence_days": None,
     "title": "CMMC Phase 2 suspension: review outcome and any restart date",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [], "rows": ["171-3-12-1-3"],
     "note": "Jul 13, 2026: CMMC Phase 2 (C3PAO Level 2 certification in new applicable contracts, "
             "originally due Nov 10, 2026) was suspended pending a program review. Phase 1 "
             "self-assessment requirements remain in place. No restart date is announced as of "
             "2026-11-14 (program page: dodcio.defense.gov/cmmc). At each review, read the program "
             "page for the review outcome. If Phase 2 is rescheduled or the rule is amended, update "
             "FRAMEWORK['version'] in rows_171.py, the external-dependency text on row 171-3-12-1-3, "
             "and the DIB lens note in assemble.py. History: the 2026-07-16 execution of this trigger "
             "missed the three-day-old suspension, so the atlas published the superseded Nov 10, 2026 "
             "date until 3.4.2."},
    {"id": "TRG-HIPAA-FINAL-RULE", "type": "framework", "framework": "hipaa-security", "cadence_days": None,
     "title": "HIPAA Security Rule final rule",
     "next_review": "2027-04-01", "last_executed": "2026-07-16",
     "affects": [], "rows": [],
     "note": "~Jul 2027: HIPAA Security Rule final rule target (per OMB agenda); rows flag proposed "
             "changes as direction-of-travel."},
    {"id": "TRG-DPR-VERSION", "type": "framework", "framework": "sspa-dpr", "cadence_days": 365,
     "title": "SSPA DPR version refresh",
     "next_review": "2027-02-12", "last_executed": "2026-07-16",
     "affects": [], "rows": [],
     "note": "Annual (~Q1): SSPA DPR version refresh (v12 -> v13 likely early 2027); requirement "
             "numbering can shift."},
    {"id": "TRG-ISO27001-VERSION", "type": "framework", "framework": "iso-27001-2022", "cadence_days": 365,
     "title": "ISO/IEC 27001 edition and amendments",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm on iso.org that ISO/IEC 27001:2022 with Amd 1:2024 is still the current "
             "edition and that no new amendment or revision has been published. iso.org refuses "
             "scripted clients, so read it in a browser. Added in pass 3 (2026-11-14), when the "
             "build gained the rule that every shipped framework has a currency trigger. The version "
             "was last confirmed at authoring in July 2026; this trigger has never been executed."},
    {"id": "TRG-ISO42001-VERSION", "type": "framework", "framework": "iso-42001", "cadence_days": 365,
     "title": "ISO/IEC 42001 edition and amendments",
     "next_review": "2027-11-28", "last_executed": "2026-11-28",
     "affects": [], "rows": [],
     "note": "Confirm on iso.org that ISO/IEC 42001:2023 is still the current edition and that no amendment or "
             "revision has been published. iso.org refuses scripted clients, so read it in a browser. At authoring "
             "(2026-11-27) the edition was taken from Microsoft's ISO 42001 offering page and the Compliance Manager "
             "regulations list, both naming the 2023 edition. 2026-11-28: the owner read iso.org/standard/81230.html in a "
             "browser: Published, Edition 1 (2023), no amendment listed. The browser pane loops on the site's bot "
             "check, so this check needs an ordinary browser."},
    {"id": "TRG-AI-RMF-REVISION", "type": "framework", "framework": "nist-ai-rmf", "cadence_days": 90,
     "title": "NIST AI RMF revision",
     "next_review": "2027-02-27", "last_executed": "2026-11-29",
     "affects": [], "rows": [],
     "note": "Confirm on nist.gov/itl/ai-risk-management-framework whether the announced revision of AI RMF 1.0 "
             "has a draft or a final version. On 2026-11-29 the page said 1.0 \"is being revised as part of the "
             "White House AI Action Plan\", with no draft, version number, or date; a third-party blog claiming a "
             "2.0 draft in April 2026 had no NIST source. Ninety days rather than a year because a revision is "
             "announced and could renumber the subcategories every row cites. When a draft appears, diff its Core "
             "against reference/nist-ai-100-1.txt. Also check whether the Generative AI Profile (NIST AI 600-1, "
             "July 2024) has been revised, and the status of the Critical Infrastructure profile (concept note "
             "April 7, 2026)."},
    {"id": "TRG-SOC2-TSC-VERSION", "type": "framework", "framework": "soc-2", "cadence_days": 365,
     "title": "SOC 2 Trust Services Criteria revision",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm with the AICPA that the 2017 Trust Services Criteria with the 2022 revised "
             "points of focus are still current. Added in pass 3 (2026-11-14), when the build gained "
             "the rule that every shipped framework has a currency trigger. The version was last "
             "confirmed at authoring in July 2026; this trigger has never been executed."},
    {"id": "TRG-80053-RELEASE", "type": "framework", "framework": "nist-800-53", "cadence_days": 365,
     "title": "NIST SP 800-53 release",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm on CSRC that Rev 5 Release 5.2.0 (Aug 2025) is still the latest release. A "
             "patch release can add controls without changing the revision number, as 5.2.0 did. "
             "Added in pass 3 (2026-11-14), when the build gained the rule that every shipped "
             "framework has a currency trigger. The version was last confirmed at authoring in July "
             "2026; this trigger has never been executed."},
    {"id": "TRG-CSF-VERSION", "type": "framework", "framework": "nist-csf-2", "cadence_days": 365,
     "title": "NIST CSF version",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm on nist.gov that CSF 2.0 (Feb 2024) is still current. Also check whether the "
             "Cyber AI Profile (NIST IR 8596, an initial preliminary draft as of 2026-11-11) has "
             "been finalized: it is a CSF 2.0 profile and a candidate framework. Added in pass 3 "
             "(2026-11-14), when the build gained the rule that every shipped framework has a "
             "currency trigger. The version was last confirmed at authoring in July 2026; this "
             "trigger has never been executed."},
    {"id": "TRG-PCI-VERSION", "type": "framework", "framework": "pci-dss-4", "cadence_days": 365,
     "title": "PCI DSS version",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm in the PCI SSC document library that v4.0.1 is still the sole active version. "
             "Third-party reports say PCI SSC ran a stakeholder comment period on v4.0.1 from June 3 "
             "to July 20, 2026 toward the next iteration; not verified at the source. Added in pass "
             "3 (2026-11-14), when the build gained the rule that every shipped framework has a "
             "currency trigger. The version was last confirmed at authoring in July 2026; this "
             "trigger has never been executed."},
    {"id": "TRG-GLBA-AMENDMENTS", "type": "framework", "framework": "glba-safeguards", "cadence_days": 365,
     "title": "GLBA Safeguards Rule amendments",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm on eCFR that 16 CFR Part 314 has not been amended since the May 2024 breach- "
             "notification amendment. Added in pass 3 (2026-11-14), when the build gained the rule "
             "that every shipped framework has a currency trigger. The version was last confirmed at "
             "authoring in July 2026; this trigger has never been executed."},
    {"id": "TRG-FERPA-RULEMAKING", "type": "framework", "framework": "ferpa", "cadence_days": 365,
     "title": "FERPA rulemaking",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "Confirm on eCFR that 34 CFR Part 99 is unchanged and check the Department of Education "
             "rulemaking agenda the framework notes already flag. Added in pass 3 (2026-11-14), when "
             "the build gained the rule that every shipped framework has a currency trigger. The "
             "version was last confirmed at authoring in July 2026; this trigger has never been "
             "executed."},
    {"id": "TRG-GDPR-OMNIBUS", "type": "framework", "framework": "gdpr", "cadence_days": 365,
     "title": "GDPR amendments under the EU Digital Omnibus",
     "next_review": "2027-02-12", "last_executed": None,
     "affects": [], "rows": [],
     "note": "The Digital Omnibus data proposal would amend GDPR articles these rows cite. As of "
             "2026-11-11 only the AI part had become law (Regulation (EU) 2026/1744); the data part "
             "was still in negotiation, per secondary sources. Confirm on EUR-Lex whether Regulation "
             "(EU) 2016/679 has been amended. Added in pass 3 (2026-11-14), when the build gained "
             "the rule that every shipped framework has a currency trigger. The version was last "
             "confirmed at authoring in July 2026; this trigger has never been executed."},

    # ---- Purview -----------------------------------------------------------
    {"id": "TRG-PURVIEW-SD-LICENSING", "type": "licensing", "cadence_days": 180,
     "title": "Purview service description: per-feature licensing tables and naming",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("LIC", k) for k in ("labels_manual", "labels_auto", "label_encryption", "customer_key",
                                      "classification_analytics", "dlp_core", "dlp_teams", "dlp_endpoint",
                                      "retention_basic", "retention_advanced", "records", "audit_std",
                                      "audit_prem", "ediscovery_std", "irm", "cc", "ib", "cm",
                                      "dspm", "dspm_ai")],
     "rows": [],
     "note": "Microsoft renames: check the Purview service description and solution overview pages; the "
             "atlas already reflects the unified eDiscovery (classic retired Aug 2025), Data explorer, "
             "DSPM current version, and \"Microsoft Purview Suite\" SKU naming."
             " 2026-11-14: 19 of 20 constants re-read against the service description revised 2026-11-06. "
             "LIC['ib'] was NOT re-verified: the Information Barriers section no longer lists SKUs and no "
             "fetched page confirmed them. Two changes: the automatic-labeling row, and the Teams DLP row, "
             "whose Office 365 E5/A5/G5 cell is now blank. The page also gained sections for DLP for "
             "Microsoft Copilot and for agentic workloads (Microsoft 365 E7 and Agent 365), which no "
             "current row rests on."},
    {"id": "TRG-DSPM-CLASSIC", "type": "naming", "cadence_days": 120,
     "title": "Classic DSPM pages retire: re-evaluate the dspm / dspm_ai constant split",
     "next_review": "2027-03-14", "last_executed": "2026-11-14",
     "affects": [("LIC", "dspm"), ("LIC", "dspm_ai"), ("GOV", "dspm_ai"), ("SOLUTIONS", "DSPM for AI")],
     "rows": ["csf-de-cm-03-ai", "gdpr-35"],
     "note": "Both /purview/dspm-for-ai and /purview/data-security-posture-management now carry "
             "\"(classic)\" banners pointing at the unified data-security-posture-management-learn-about "
             "article. As of 2026-07-20 the split is still correct: the portal shows DSPM and DSPM for AI "
             "(classic) as separate solutions with separate entitlements, so LIC['dspm']/LIC['dspm_ai'], "
             "GOV['dspm_ai'], and the two SOLUTIONS entries all describe real distinctions. "
             "URLS['dspm_ai'] is already gone -- the two rows that cited the classic article were "
             "repointed to the unified one (AUDIT-FINDINGS SS23). THE TRIGGER: once the classic solutions "
             "leave the portal, collapse dspm_ai into dspm, fold GOV['dspm_ai'] into the unified GCC High "
             "note, and drop the \"(classic; converging into DSPM)\" gloss from SOLUTIONS['DSPM for AI']. "
             "That is a row-modeling change (purview_solution on csf-de-cm-03-ai and the also_involves "
             "entry on gdpr-35), so it needs a session authorized to touch protected fields."
             " 2026-11-14: unchanged. Both classic articles still exist with '(classic)' banners and the "
             "unified article is current, so the split stands."},

    # ---- Entra -------------------------------------------------------------
    {"id": "TRG-ENTRA-LICENSING", "type": "licensing", "cadence_days": 120,
     "title": "Entra licensing article: P1/P2 inclusion lists and Governance split",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("ENTRA_LIC", k) for k in ("ca", "mfa", "id_protection", "pim", "gov_core", "gov_lcw", "free")],
     "rows": [],
     "note": "ADDED by PR-050, not migrated: the prose trigger list named no owner for any ENTRA_LIC "
             "constant, despite SS22.2 finding two of the seven changed in the last pass (ENTRA_LIC['ca'] "
             "missing E7/F1/F3/EMS E3, PR-037a; ENTRA_LIC['id_protection'] missing E7, Microsoft Defender "
             "Suite, EMS E5). Re-derive all seven from the Entra licensing article."
             " 2026-11-14: six PASS, one CHANGED (id_protection gained the two FLW suites). The article now "
             "also states that Microsoft 365 E7 includes the Entra Suite and Agent 365; the governance "
             "strings were left naming the Governance SKU and the Suite, which stays accurate."},

    # ---- Intune ------------------------------------------------------------
    {"id": "TRG-INTUNE-LICENSING", "type": "licensing", "cadence_days": 90,
     "title": "Intune licensing restructure: Suite capabilities distributed into M365 tiers",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("INTUNE_LIC", "p1"), ("INTUNE_LIC", "p1_ca"), ("INTUNE_LIC", "epm")],
     "rows": [],
     "note": "Intune licensing restructure (July 2026 -- in effect, documentation still catching up): "
             "Suite capabilities are now distributed into Microsoft 365 tiers (E3: Plan 2 + Remote Help + "
             "Advanced Analytics; E5/E7: adds EPM, Cloud PKI, EAM). Confirmed live 2026-07-20 and "
             "INTUNE_LIC['epm'] was rewritten to the present tense. STILL PENDING: the restructure is "
             "stated in exactly one Learn location, the planning guide step 3. The canonical Intune "
             "licensing article was rewritten to drop per-bundle contents entirely (it now names only "
             "Plan 1 / Plan 2 / Suite and defers to the commercial pricing page), and "
             "fundamentals/advanced-capabilities says only \"select Microsoft 365 bundles\" without naming "
             "them. Re-check both once they carry the mapping again; until then the planning guide is the "
             "sole first-party citation for which tier includes EPM. Note also the article moved from "
             "fundamentals/licenses to fundamentals/licensing."
             " 2026-11-14: PASS on all three constants. The planning guide still states the July 2026 "
             "distribution, and the Intune pricing page now corroborates it (Microsoft 365 E5 carries all "
             "advanced endpoint management capabilities), so the claim no longer rests on one page. The "
             "licensing article still defers bundle contents to the pricing page."},
    {"id": "TRG-INTUNE-DOCS-MOVE", "type": "naming", "cadence_days": 120,
     "title": "Intune documentation path migration",
     "next_review": "2027-03-14", "last_executed": "2026-11-14",
     "affects": [("INTUNE_URLS", "what_is"), ("INTUNE_URLS", "licensing"), ("INTUNE_URLS", "advanced")],
     "rows": [],
     "note": "Intune docs migrated to learn.microsoft.com/intune/* (off /mem/intune). (The forward "
             "defender-xdr links on Intune/Entra rows were reconciled when Defender XDR landed; see "
             "AUDIT-FINDINGS SS13.4.) Both legs are enforced by RETIRED_NAMES; this trigger covers "
             "redirect retirement, which the lint cannot see."
             " 2026-11-14: one old path stopped being canonical. device-management/monitor-encryption now "
             "redirects to device-configuration/endpoint-security/monitor-encryption, and INTUNE_URLS was "
             "repointed."},

    # ---- Defender XDR ------------------------------------------------------
    {"id": "TRG-MDO-P1-E3G3", "type": "licensing", "cadence_days": 90,
     "title": "MDO Plan 1 inclusion in E3/G3 completes rollout",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("DEFENDER_LIC", "mdo_p1")],
     "rows": [],
     "note": "MDO Plan 1 in E3/G3 (effective July 1, 2026): encoded in DEFENDER_LIC['mdo_p1']. Confirmed "
             "live 2026-07-19: rollout began June 2026 and Microsoft expects completion during 2026, but "
             "the Defender service description's MDO Plan 1 SKU list does NOT yet name E3/G3. Re-check "
             "that list once the rollout completes and drop the dated qualifier from the string when the "
             "service description catches up. "
             "ALSO OWNS THE BAND (PR-015, Session 10 escalation E2): license_bands.BANDS maps this "
             "constant to ('e3', partial=True). The band is e3 because the effective date has passed; "
             "THE PARTIAL FLAG'S ONLY BASIS IS THE INCOMPLETE ROLLOUT -- that an E3/G3 tenant may not "
             "have received it yet -- and nothing else about the capability is reduced at E3. So when "
             "this trigger fires: if the rollout has completed and the service description names E3/G3, "
             "flip that entry to ('e3', False) in the same pass. If the rollout has NOT completed, leave "
             "it and re-diarize. The pair is a hard-coded literal on purpose and must never be computed "
             "from the current date -- a clock-derived band would move with no commit behind it and "
             "break the strict empty-diff drift check (SS27.1)."
             " 2026-11-14: RESOLVED for E3. Both the Defender service description and the Defender for "
             "Office 365 service description now list Microsoft 365 E3 and Office 365 E3 without a rollout "
             "qualifier, so the string was rewritten and the band flipped to ('e3', False). Neither page "
             "names G3; the G3 half of the original announcement was dropped from the string and is the "
             "only thing left for this trigger to watch."},
    {"id": "TRG-DEFENDER-SUITE-NAME", "type": "naming", "cadence_days": 120,
     "title": "Microsoft Defender Suite naming: retire the \"(formerly ...)\" gloss",
     "next_review": "2027-03-14", "last_executed": "2026-11-14",
     "affects": [("DEFENDER_LIC", k) for k in ("mde_p1", "mde_p2", "mdvm", "mdo_p1", "mdo_p2", "mdi", "mdca", "xdr")],
     "rows": [],
     "note": "The SKU formerly called Microsoft 365 E5 Security is now Microsoft Defender Suite, with "
             "EDU/GOV/FLW variants plus Microsoft Defender + Purview Suite FLW. All EIGHT DEFENDER_LIC "
             "strings were re-derived 2026-07-19 (AUDIT-FINDINGS SS22.2); the SIX that name the SKU carry "
             "the \"(formerly Microsoft 365 E5 Security)\" gloss so holders of older paperwork still "
             "recognize it. Drop the gloss once the old name has fully left circulation -- at which point "
             "remove the pair from RETIRED_NAMES too, or the lint will start flagging the gloss itself. "
             "(Corrected in the PR-050 migration: the prose list said \"all six strings were re-derived\", "
             "conflating the eight re-derived with the six glossed.)"
             " 2026-11-14: gloss KEPT for one more cycle. The Defender service description no longer "
             "carries the old name, but the Entra licensing article still writes the Suite with its former "
             "name in brackets and the Defender XDR prerequisites page still refers to an E5 Security "
             "license."},
    {"id": "TRG-MDVM-GOV", "type": "sovereign", "cadence_days": 180,
     "title": "MDVM add-on purchase availability in GCC High/DoD",
     "next_review": "2027-01-29", "last_executed": "2026-07-19",
     "affects": [("DEFENDER_GOV", "mdvm")],
     "rows": [],
     "note": "MDVM add-on in GCC High/DoD: the add-on trial is unavailable there; confirm purchase "
             "availability for gov tenants before relying on MDVM-premium capabilities in CMMC "
             "assessments."},
    {"id": "TRG-DEFENDER-RENAMES", "type": "naming", "cadence_days": 120,
     "title": "Defender family product and workload naming",
     "next_review": "2026-12-22", "last_executed": "2026-07-19",
     "affects": [("PRODUCTS", "defender-xdr")],
     "rows": [],
     "note": "Defender family renames are frequent (MTP -> M365 Defender -> Defender XDR; MCAS -> "
             "Defender for Cloud Apps); re-check PRODUCTS['defender-xdr'] naming and the four workload "
             "names at each maintenance pass. The known pairs are enforced continuously by RETIRED_NAMES; "
             "this trigger is the discovery half, which no lint can do."},

    # ---- Sentinel ----------------------------------------------------------
    {"id": "TRG-SENTINEL-PORTAL-RETIRE", "type": "retirement", "cadence_days": None,
     "title": "Microsoft Sentinel Azure-portal retirement",
     "next_review": "2026-12-31", "last_executed": "2026-11-14",
     "affects": [], "rows": [],
     "note": "Mar 31, 2027: Microsoft Sentinel Azure-portal retirement (extended from Jul 1, 2026; "
             "announced Feb 12, 2026). After this date Sentinel is Defender-portal only; the atlas "
             "already describes the Defender-portal experience. Note the date coincidentally matches the "
             "unrelated 50 GB promo lock-in date, which is a trap for a future reader."
             " 2026-11-14: the billing article still states Mar 31, 2027."},
    {"id": "TRG-SENTINEL-50GB", "type": "licensing", "cadence_days": 90,
     "title": "Sentinel 50 GB commitment tier: GA status and promo extension",
     "next_review": "2027-01-08", "last_executed": "2026-11-14",
     "affects": [("SENTINEL_LIC", "ingest")],
     "rows": [],
     "note": "Dec 31, 2026 / Mar 31, 2027: Sentinel 50 GB commitment tier promo. Launched Oct 1, 2025 in "
             "public preview; promotional pricing extended twice and now runs through Dec 31, 2026, with "
             "sign-ups in that window locking the discounted rate through Mar 31, 2027 (Partner Center "
             "announcement, Jun 26, 2026; re-verified 2026-07-19). Encoded in SENTINEL_LIC['ingest']. Two "
             "things to check at the next pass: whether the tier reaches GA, and whether the promo is "
             "extended a third time. Note the billing article still describes commitment tiers as "
             "starting at 100 GB/day, so the 50 GB tier is documented only in the promo announcement and "
             "the pricing page. THIS IS THE TRIGGER THAT FAILED SILENTLY BEFORE PUBLICATION (PR-036): it "
             "was correctly diarised, its underlying fact changed twice, and nothing said so."
             " 2026-11-14: PASS. The Sentinel pricing page (now served from "
             "microsoft.com/security/pricing/microsoft-sentinel) itself documents the 50 GB tier: public "
             "preview, promotional pricing Oct 1, 2025 through Dec 31, 2026, rate locked through Mar 31, "
             "2027. No Partner Center announcement from September to November 2026 mentions it. Next "
             "review sits just after the promotional window closes, when the string needs rewriting either "
             "way."},
    {"id": "TRG-SENTINEL-LAKE-METERS", "type": "licensing", "cadence_days": 90,
     "title": "Sentinel data lake meters",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("SENTINEL_LIC", "retention")],
     "rows": [],
     "note": "Ingestion, processing, storage (6:1 compression), and query are encoded in "
             "SENTINEL_LIC['retention']. Two further meters exist on the billing article and are NOT "
             "modelled in any row, deliberately, because no current row makes a claim that rests on them: "
             "advanced data insights (per compute hour for notebook sessions/jobs and custom-graph "
             "node/edge building; pools of 12/32/80 vCores) and the Sentinel graph meters (custom graph "
             "build/query per compute hour; embedded graphs in the Defender and Purview portals are free, "
             "but MCP graph tool access is charged). Revisit if a row ever claims notebook or graph "
             "capability."},
    {"id": "TRG-SENTINEL-E5-GRANT", "type": "licensing", "cadence_days": 365,
     "title": "Sentinel E5/E7 data grant",
     "next_review": "2027-11-14", "last_executed": "2026-11-14",
     "affects": [("SENTINEL_LIC", "free_benefit")],
     "rows": [],
     "note": "5 MB/user/day, eligible SKUs incl. E7. Verified 2026-07-18 on the offer page and "
             "re-verified 2026-07-20 in the completion pass, which fetched the offer page directly "
             "(AUDIT-FINDINGS SS22.11; SENTINEL_LIC['free_benefit'] is in REVERIFIED_LIC_KEYS_2). "
             "Re-check annually. (Corrected in the PR-050 migration: the prose list still carried "
             "\"Not re-verified in the 2026-07-19 pass -- the offer page was not fetched\", a caveat the "
             "next day's pass closed and nobody went back to update. Exactly the failure mode PR-050 "
             "exists to stop.)"},
    {"id": "TRG-SENTINEL-PRICING-MODEL", "type": "licensing", "cadence_days": 90,
     "title": "Sentinel automation and inclusion meters",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("SENTINEL_LIC", "soar"), ("SENTINEL_LIC", "included")],
     "rows": [],
     "note": "ADDED by PR-050, not migrated: SENTINEL_LIC['soar'] (automation rules included, Logic Apps "
             "billed separately) and SENTINEL_LIC['included'] had no trigger owner in the prose list. "
             "Both passed in SS22.2; both are consumption-model claims on the billing article and belong "
             "on the consumption clock."},

    # ---- Defender for Cloud ------------------------------------------------
    {"id": "TRG-MDC-PORTAL-PIVOT", "type": "naming", "cadence_days": 120,
     "title": "Defender for Cloud experiences migrating into the Defender portal",
     "next_review": "2026-12-30", "last_executed": "2026-07-19",
     "affects": [("MDC_URLS", "support_matrix")],
     "rows": [],
     "note": "Defender for Cloud is migrating experiences into the Defender portal: rows describe "
             "capabilities, not portal location; re-check the portal-pivot state (support matrix "
             "\"Defender portal\" column) at each maintenance pass."},
    {"id": "TRG-MDC-DASHBOARD-CATALOG", "type": "licensing", "cadence_days": 90,
     "title": "Regulatory compliance dashboard standards catalog and paid-plan gate",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("MDC_LIC", "dashboard"), ("MDC_GOV", "dashboard")],
     "rows": ["171-3-12-1-3-mdc"],
     "note": "Regulatory compliance dashboard standards catalog churns: the built-in list tracks current "
             "publications (e.g., it now offers NIST 800-171 R3 while the atlas pins R2, noted on "
             "171-3-12-1-3-mdc); re-verify the standards named in dashboard rows and the paid-plan gate "
             "(any plan except Servers P1/APIs P1) at each pass."
             " 2026-11-14: paid-plan gate re-confirmed on the assign-standards prerequisites. The standards "
             "catalog named in dashboard rows was NOT re-read in this pass."},
    {"id": "TRG-MDC-SERVERS-CSPM", "type": "licensing", "cadence_days": 90,
     "title": "Defender for Servers / CSPM feature boundaries and Azure Government gaps",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("MDC_LIC", "cspm"), ("MDC_LIC", "foundational"), ("MDC_LIC", "servers_p1"),
                 ("MDC_LIC", "servers_p2"), ("MDC_GOV", "gaps")],
     "rows": [],
     "note": "Defender for Servers / CSPM feature boundaries move: re-verify the free-vs-paid CSPM split, "
             "the Servers P2 inclusion list (premium MDVM, FIM, JIT, 500 MB/day ingestion benefit), and "
             "the Azure Government gap list (CIEM, Data & AI dashboard, APIs/App Service/AI Services "
             "plans absent as of 2026-07-18)."
             " 2026-11-14: free-versus-paid CSPM split, hourly Servers billing, and the Servers Plan 2 "
             "inclusion list re-confirmed. The Azure Government gap list was NOT re-read in this pass."},
    {"id": "TRG-MDC-WORKLOAD-METERS", "type": "licensing", "cadence_days": 90,
     "title": "Defender for Cloud per-workload meters",
     "next_review": "2027-02-12", "last_executed": "2026-11-14",
     "affects": [("MDC_LIC", "workload")],
     "rows": [],
     "note": "ADDED by PR-050, not migrated: MDC_LIC['workload'] carries the per-resource meters "
             "(including the 73M-transaction Storage threshold that PROJECT-REVIEW SS4.4 challenged and "
             "SS22.5 confirmed against pricing-page footnote 6) and had no trigger owner in the prose "
             "list. Consumption clock, re-derived from the Azure pricing page."
             " 2026-11-14: meter names, the 73M Storage threshold, per-1K-token AI Services billing, the "
             "30-day trial, and the 22% pre-purchase ceiling re-confirmed. The pricing page hides its per- "
             "unit columns from scripted and text reads, so the App Service and database billing units "
             "were not visible; check them in a full browser at the next pass."},

    # ---- CJIS (evaluated and deferred, Session 13 / PR-025) ----------------
    # CJIS Security Policy v6.0 was evaluated live on 2026-07-21 and DEFERRED, not
    # declined and not mapped. Two dated triggers carry the two conditions under which
    # it gets reconsidered. Full rationale, both drafted entries, and the demand
    # thresholds live in FRAMEWORK-SELECTION.md (Session 13); these notes stay compact
    # and point there so the criteria are recorded in one place, not two.
    {"id": "TRG-AI-LICENSING", "type": "licensing", "cadence_days": 90,
     "title": "AI and agent licensing: DLP for Copilot, Agent 365 gating, Purview agentic workloads",
     "next_review": "2027-02-25", "last_executed": "2026-11-27",
     "affects": [("LIC", "dlp_copilot"), ("ENTRA_LIC", "agent_ca"), ("ENTRA_GOV", "agent")],
     "rows": ["42001-a-9-2-dlp", "42001-a-4-2-entra", "airmf-mg-3-1", "airmf-mg-2-4-entra"],
     "note": "Written 2026-11-27 (Session 25). Agent licensing moved twice in 2026 (Microsoft 365 E7 GA May 1; "
             "Defender agent posture to Agent 365 July 1), so this runs on a 90-day clock. Re-read the Purview "
             "service description's DLP for Microsoft Copilot section, the Entra licensing article's Agent ID and "
             "Conditional Access sections, and the Agent 365 service description's feature-availability table. "
             "Also check the service description's agentic-workloads section: on 2026-11-27 it said those workloads "
             "\"will be supported by\" E7 and Agent 365. Once that is present tense, decide whether any AI row "
             "should rest on it."},
    {"id": "TRG-EU-AI-ACT", "type": "watch", "cadence_days": None,
     "title": "EU AI Act: decide whether it becomes a framework module or stays out",
     "next_review": "2027-06-01", "last_executed": "2026-11-27",
     "affects": [], "rows": [],
     "note": "Deferred in Session 23 (owner ruling 2026-11-27, AUDIT-FINDINGS SS41.2). Regulation (EU) 2024/1689 as "
             "amended by the 2026 AI Omnibus: high-risk obligations apply from 2 Dec 2027 (Annex III) and 2 Aug 2028 "
             "(Annex I). The technical articles bind mainly high-risk providers, and the harmonised standards were "
             "not settled in November 2026. When this fires, six months before the Annex III date: re-read the "
             "Commission's AI Act page for dates and the standards' status, then choose between a module, a "
             "note on the ISO 42001 and NIST AI RMF rows, or another deferral."},
    {"id": "TRG-CJIS-DEMAND", "type": "watch", "cadence_days": None,
     "title": "CJIS demand-criterion check: does sustained interest justify the framework increment?",
     "next_review": "2027-05-14", "last_executed": "2026-11-14",
     "affects": [], "rows": [],
     "note": "CJIS v6.0 was evaluated and deferred in Session 13 (2026-07-21); the full go/no-go "
             "thresholds and rationale are in FRAMEWORK-SELECTION.md. When this fires, judge demand over "
             "a post-bot-wave 4-week window using repo-side and inbound signals only (no page "
             "instrumentation is added, by design): GitHub stars/forks, substantive issues, engagement "
             "requests, and the repo unique-visitor trend. A concrete state/local-government engagement "
             "satisfies the criterion immediately and overrides the wait. If unmet, re-defer and advance "
             "next_review; if met, promote CJIS to a framework increment (about 22-28 h)."
             " 2026-11-14: criterion NOT met on any test. GitHub on 2026-11-11: 0 stars, 0 forks, 0 issues, "
             "and over 14 days 0 views and 3 clones. Re-deferred for six months. Third-party reports say "
             "the FBI published CJIS Security Policy v6.1 in June 2026 as a corrections release on v6.0; "
             "confirm that at the FBI source before any CJIS work starts."},
    {"id": "TRG-CJIS-V6-REVISIT", "type": "framework", "cadence_days": None,
     "title": "CJIS Security Policy v6.0: P2-P4 controls become fully auditable",
     "next_review": "2027-10-01", "last_executed": "2026-07-21",
     "affects": [], "rows": [],
     "note": "Oct 1, 2027: CJIS Security Policy v6.0 P2-P4 controls become fully auditable and "
             "sanctionable (P1 already are; FBI v6.0 audits began Oct 1, 2025). This is the point at "
             "which mapping CJIS stops risking rework against a still-phasing control set. The "
             "evaluation, the NIST 800-53 Rev 5 moderate-baseline rebasing discount (roughly 18-20 of "
             "the atlas's 22 mapped 800-53 controls fall inside the moderate baseline that CJIS v6.0 now "
             "incorporates), and the cross-reference authoring technique are recorded in "
             "FRAMEWORK-SELECTION.md, so a future pass starts from the research, not from scratch."},
]


def constant_dicts():
    """Every dict a trigger's `affects` coordinate may name, for validation.

    Wider than lic_dicts() on purpose: triggers legitimately point at GOV notes, URL
    registries, and the product/solution registries, not only at licensing strings.
    """
    out = {n: globals()[n] for n in (
        "LIC", "ENTRA_LIC", "INTUNE_LIC", "DEFENDER_LIC", "SENTINEL_LIC", "MDC_LIC",
        "GOV", "ENTRA_GOV", "INTUNE_GOV", "DEFENDER_GOV", "SENTINEL_GOV", "MDC_GOV",
        "URLS", "ENTRA_URLS", "INTUNE_URLS", "DEFENDER_URLS", "SENTINEL_URLS", "MDC_URLS")}
    out["PRODUCTS"] = PRODUCTS
    out["SOLUTIONS"] = SOLUTIONS
    return out


def lic_dicts():
    """The six licensing dicts: the constants that have a verification date.

    These drive last_verified. GOV constants have their own, separate ledger below
    (gov_verified_on); they get a staleness warning but never move a row's date. URLS
    constants deliberately have no ledger at all: tools/check_urls.py tests every cited
    URL for resolution and redirect on every run, which is a better clock than a date.
    """
    return {n: globals()[n] for n in
            ("LIC", "ENTRA_LIC", "INTUNE_LIC", "DEFENDER_LIC", "SENTINEL_LIC", "MDC_LIC")}


# ---------------------------------------------------------------------------
# GOV ledger (pass 3, AUDIT-FINDINGS SS37). The six government-cloud note dicts get a
# verification date per string, so the staleness report can flag them like licensing
# constants. Two deliberate limits:
#   - The baseline is each dict's AUTHORING date, taken from the dated comment above
#     the dict. No GOV string has been re-verified since, and this ledger says so.
#   - A GOV date never feeds a row's last_verified. That field is derived from the
#     licensing constants and sources only; a government note is a caveat on the row,
#     not the claim the row makes.
# ---------------------------------------------------------------------------
GOV_BASELINE = {
    "GOV": "2026-07-16", "ENTRA_GOV": "2026-07-17", "INTUNE_GOV": "2026-07-17",
    "DEFENDER_GOV": "2026-07-17", "SENTINEL_GOV": "2026-07-18", "MDC_GOV": "2026-07-18",
}

# GOV re-verification passes, in date order: [(date, {(dict name, key), ...}), ...].
# Empty on purpose: none has run. Add a pass here when one does, listing only the
# coordinates whose government source was fetched that day.
REVERIFIED_GOV_PASSES = [
    # 2026-11-27: Defender for Cloud support matrix (page updated 2026-11-24), fetched for the Section K
    # rows. Two claims in MDC_GOV['gaps'] had gone stale and were corrected; MDC_GOV['ai'] was written.
    # Same day, Session 25: ENTRA_GOV['agent'] written from the Agent 365 service description.
    ("2026-11-27", {("MDC_GOV", "gaps"), ("MDC_GOV", "ai"), ("ENTRA_GOV", "agent")}),
]


def gov_dicts():
    """The six government-cloud note dicts: the `sovereign` staleness class's domain."""
    return {n: globals()[n] for n in GOV_BASELINE}


def gov_verified_on():
    """{(dict name, key): date} for every GOV string: baseline, then any later pass."""
    out = {(d, k): GOV_BASELINE[d] for d, keys in gov_dicts().items() for k in keys}
    for date, keys in REVERIFIED_GOV_PASSES:
        for coord in keys:
            assert coord in out, f"GOV pass {date} names a missing constant: {coord}"
            out[coord] = date
    return out


def staleness_class(dict_name):
    """(class name, cadence_days) for a licensing dict, or None if it has no clock."""
    for cls, spec in STALENESS_CLASSES.items():
        if dict_name in spec["dicts"]:
            return cls, spec["cadence_days"]
    return None

# ---------------------------------------------------------------------------
# Product dimension (platform generalization, 2026-07-17).
# PRODUCTS = products that HAVE mapping rows in the atlas. Seeded with Purview only.
# RELATED_PRODUCTS = Microsoft products that rows may reference as dependencies
# (related_microsoft.product slugs). When one of these is promoted to a full atlas
# product, it moves into PRODUCTS and row-level links can be attached without a
# further data migration (the slug is already the join key).
# ---------------------------------------------------------------------------
PRODUCTS = {
    "purview": {
        "id": "purview",
        "official_name": "Microsoft Purview",  # verified 2026-07-17 against https://learn.microsoft.com/purview/purview ("Learn about Microsoft Purview")
        "short_name": "Purview",
        "naming_source": "https://learn.microsoft.com/purview/purview",
        "solutions": [],  # derived at import bottom from SOLUTIONS entries tagged product="purview"
        "licensing_source": "https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description",
        "default_licensing_model": "per_user",
        "notes": "Microsoft's data security, governance, and compliance suite for the Microsoft 365 estate: classification and labeling, data loss prevention, lifecycle and records, insider risk, eDiscovery, and audit. Licensed per user. It implements and evidences data-layer controls, and records its gaps as boundary rows rather than claiming coverage it lacks.",
        "notes_detail": ("Microsoft Purview: data security, governance, and compliance across the Microsoft 365 estate: "
                  "classification and labeling, DLP, data lifecycle and records, insider risk, communication compliance, "
                  "eDiscovery, and audit. Licensed per user, drawn exclusively from the Microsoft Purview service "
                  "description per-feature tables (E3-tier for the baseline capabilities, E5-tier or the Purview Suite for "
                  "the advanced ones). Mapping discipline: Purview implements and evidences data-layer controls; deliberate "
                  "gaps render as 'None (boundary row)'."),
    },
    "entra": {
        "id": "entra",
        # Family name is "Microsoft Entra"; the core directory is "Microsoft Entra ID" (formerly Azure AD — retired). Verified 2026-07-17.
        "official_name": "Microsoft Entra",
        "short_name": "Entra",
        "naming_source": "https://learn.microsoft.com/entra/fundamentals/what-is-entra",
        "solutions": [],  # derived at import bottom from SOLUTIONS entries tagged product="entra"
        "licensing_source": "https://learn.microsoft.com/entra/fundamentals/licensing",
        "default_licensing_model": "per_user",
        "notes": "Microsoft's identity and access platform (formerly Azure AD), covering conditional access, authentication, privileged access, and identity governance. Licensing is tiered and capability-specific, so the exact entitlement depends on the feature. Permissions Management was retired and is deliberately left off the map.",
        "notes_detail": ("Microsoft Entra identity & access. 'Azure AD' is retired; the directory is 'Microsoft Entra ID'. "
                  "Licensing tiers: Entra ID Free / P1 / P2, plus the Microsoft Entra ID Governance SKU and Microsoft Entra Suite. "
                  "Per-capability tiers matter: Conditional Access = P1; ID Protection & PIM = P2; Lifecycle Workflows = ID Governance SKU. "
                  "Microsoft Entra Permissions Management (CIEM) was retired 2025-10-01 and is deliberately not mapped (historical note in AUDIT-FINDINGS §11)."),
    },
    "intune": {
        "id": "intune",
        # Product name is "Microsoft Intune" (the "Microsoft Endpoint Manager" umbrella branding was retired;
        # Configuration Manager is a separate product). Docs moved to learn.microsoft.com/intune/* (no /mem/). Verified 2026-07-17.
        "official_name": "Microsoft Intune",
        "short_name": "Intune",
        "naming_source": "https://learn.microsoft.com/intune/fundamentals/what-is-intune",
        "solutions": [],  # derived at import bottom from SOLUTIONS entries tagged product="intune"
        "licensing_source": "https://learn.microsoft.com/intune/fundamentals/licensing",
        "default_licensing_model": "per_user",
        "notes": "Microsoft's cloud endpoint management for devices and apps: compliance, configuration, security baselines, app protection, and enrollment. Licensing is tiered with several separately gated add-ons, and a 2026 restructure is redistributing them across Microsoft 365 plans. Configuration Manager and Endpoint DLP sit outside its scope here.",
        "notes_detail": ("Microsoft Intune cloud-based unified endpoint management (devices + apps). Licensing: Intune Plan 1 (base) / "
                  "Plan 2 / Microsoft Intune Suite, plus per-capability add-ons (Endpoint Privilege Management, Advanced Analytics, "
                  "Remote Help, Cloud PKI, Enterprise App Management), each separately gated. July 2026 restructure distributes Suite "
                  "capabilities across Microsoft 365 tiers (E3: Plan 2 + Remote Help + Advanced Analytics; E5/E7: adds EPM, Cloud PKI, EAM). "
                  "Scope decisions: Configuration Manager (ConfigMgr/SCCM) is not a separate atlas product (cloud-forward scope); "
                  "co-management is noted on relevant Intune rows only (AUDIT-FINDINGS §12). Endpoint DLP belongs to Purview, not Intune."),
    },
    "defender-xdr": {
        "id": "defender-xdr",
        # Product name is "Microsoft Defender XDR" (lineage: Microsoft Threat Protection → Microsoft 365 Defender →
        # Microsoft Defender XDR). ONE product; the four workloads (MDE, MDO, MDI, MDCA) are solutions under the
        # unified portal (security.microsoft.com), not separate atlas products. Verified 2026-07-17.
        "official_name": "Microsoft Defender XDR",
        "short_name": "Defender XDR",
        "naming_source": "https://learn.microsoft.com/defender-xdr/microsoft-365-defender",
        "solutions": [],  # derived at import bottom from SOLUTIONS entries tagged product="defender-xdr"
        "licensing_source": "https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-defender-service-description",
        "default_licensing_model": "per_user",
        "notes": "Microsoft's unified detection and response across endpoints, email, identity, and SaaS apps, run from one portal. Each workload has its own plan gating, so the covered capabilities depend on what is licensed. Azure-resource posture and SIEM live in separate atlas products, a deliberate seam rather than a gap.",
        "notes_detail": ("Microsoft Defender XDR: unified pre-/post-breach detection & response across endpoints (Defender for "
                  "Endpoint), email & collaboration (Defender for Office 365), on-prem/hybrid identity (Defender for "
                  "Identity), and SaaS apps (Defender for Cloud Apps). Per-workload plan gating matters: MDE Plan 1 "
                  "(E3-tier) has no EDR/AIR/vulnerability-management (those are Plan 2, E5-tier); MDO Plan 2 (not Plan 1) "
                  "carries Threat Explorer/AIR/attack simulation and full XDR integration. Defender XDR has no separate "
                  "license; entitlement follows the onboarded workloads. Defender for Cloud (CSPM/CWPP) and Sentinel are "
                  "separate atlas products, so no Azure-resource posture is mapped here (a seam; Defender for Cloud "
                  "alerts surface in the same Defender portal). MDCA session/access controls are reverse-proxy/"
                  "browser-scoped and never rated as covering native-client scenarios (AUDIT-FINDINGS §13)."),
    },
    "sentinel": {
        "id": "sentinel",
        # Product name is "Microsoft Sentinel" ("Azure Sentinel" is retired branding). Cloud-native SIEM + SOAR,
        # generally available in the Microsoft Defender portal (unified SecOps) including for customers without
        # Defender XDR or E5; the Azure-portal experience retires March 31, 2027 (extended from July 1, 2026 —
        # partner announcement Feb 12, 2026). New tenants are auto-onboarded to the Defender portal since July 2025.
        # Verified 2026-07-18.
        "official_name": "Microsoft Sentinel",
        "short_name": "Sentinel",
        "naming_source": "https://learn.microsoft.com/azure/sentinel/overview",
        "solutions": [],  # derived at import bottom from SOLUTIONS entries tagged product="sentinel"
        "licensing_source": "https://learn.microsoft.com/azure/sentinel/billing",
        "default_licensing_model": "consumption",
        "notes": "Microsoft's cloud-native SIEM and SOAR: it collects security logs from across the estate, correlates them into incidents, and retains them for the long-dated mandates other tools cannot satisfy. Priced by data volume rather than per user. It evidences and detects; it does not enforce.",
        "notes_detail": ("Microsoft Sentinel: cloud-native SIEM + SOAR, and the first consumption-priced atlas product, billed "
                  "on data ingestion and retention, never per user (pay-as-you-go or commitment tiers; per-row "
                  "license_requirement carries the meter detail). The 2025 platform change mirrors the analytics tier "
                  "(90-day included retention, extendable to 2 years) into the Microsoft Sentinel data lake for total "
                  "retention up to 12 years, the mechanism behind long-dated log-retention mandates. Cost levers that "
                  "matter: free data sources (Office 365 audit, Azure Activity, all Defender alerts) and the Microsoft 365 "
                  "E5/E7 data grant. Mapping discipline: Sentinel evidences and detects, it does not enforce; Direct "
                  "Support only where the namesake activity is log collection, retention, correlation/analysis, or "
                  "security monitoring/alerting. Defender for Cloud (product #6) owns posture and cloud-workload detection."),
    },
    "defender-cloud": {
        "id": "defender-cloud",
        # Product name is "Microsoft Defender for Cloud" (lineage: Azure Security Center + Azure Defender →
        # Microsoft Defender for Cloud). CNAPP: CSPM + CWPP for Azure, AWS, and GCP resources. Verified 2026-07-18.
        # FIRST NON-M365 product in the atlas — it assesses and protects cloud infrastructure, not M365 workloads.
        "official_name": "Microsoft Defender for Cloud",
        "short_name": "Defender for Cloud",
        "naming_source": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-cloud-introduction",
        "solutions": [],  # derived at import bottom from SOLUTIONS entries tagged product="defender-cloud"
        "licensing_source": "https://azure.microsoft.com/pricing/details/defender-for-cloud/",
        "default_licensing_model": "consumption",
        "notes": "Microsoft's cloud-native protection for Azure, AWS, and GCP infrastructure rather than Microsoft 365: posture management plus workload threat detection. Priced per protected resource, with a free posture tier. It assesses and detects rather than remediates, so many hardening controls rate partial, and its compliance dashboard scores cloud resources, not the whole estate.",
        "notes_detail": ("Microsoft Defender for Cloud: cloud-native application protection (CNAPP): CSPM plus CWPP for Azure, "
                  "AWS, and GCP resources, and the first non-M365 atlas product (it assesses cloud infrastructure, not "
                  "Microsoft 365 workloads). Second consumption-priced product: billed per protected resource, with a "
                  "free Foundational CSPM tier (secure score, MCSB recommendations, asset inventory, multicloud "
                  "connectors); per-row license_requirement carries the meter detail. Mapping discipline: it assesses and "
                  "detects, it does not remediate; recommendations are advisory, so hardening controls rate Partial "
                  "where the product only finds the gap; Direct is reserved for configuration/compliance assessment, "
                  "vulnerability assessment, inventory, and cloud-workload threat detection. The regulatory compliance "
                  "dashboard covers onboarded cloud resources against a standard's technically-assessable subset only, "
                  "not M365, on-premises, or procedural controls, and not an attestation (Purview Compliance Manager "
                  "assesses the M365 estate: a seam, not an overlap). Azure platform services (Key Vault, Firewall/WAF, "
                  "Azure Policy, RBAC) are not this product; they appear only as external dependencies."),
    },
}

# Products a row may reference as a dependency (related_microsoft.product) but that do NOT yet
# have their own rows. When one graduates to a full atlas product it moves into PRODUCTS above.
# Entra graduated 2026-07-17; Intune graduated 2026-07-17 (same day, later session);
# Defender XDR graduated 2026-07-17 (later session again); Sentinel graduated 2026-07-18;
# Defender for Cloud graduated 2026-07-18 (final product — the roadmap is complete; priva stays
# reference-only permanently, per the roadmap-closure decision in AUDIT-FINDINGS §15).
# prodFull()/relatedBlock() in the template resolve either map.
RELATED_PRODUCTS = {
    "priva": "Microsoft Priva",
    # Session 23 ruling (AUDIT-FINDINGS SS41.2): admitted reference-only for AI rows. Agent 365 because
    # Microsoft now licenses agent-level security through it (Conditional Access for agents; Defender
    # agent posture since 2026-07-01); Foundry because it is where custom AI applications are built.
    "agent-365": "Microsoft Agent 365",
    "foundry": "Microsoft Foundry",
}

# Canonical Purview solution names (pivot keys). Display metadata lives in SOLUTIONS.
SOLUTIONS = {
    "Information Protection": {
        "full_name": "Microsoft Purview Information Protection",
        "scope": "Sensitivity labels with label-based encryption and content marking, Double Key Encryption, and Customer Key; persistent, portable protection that travels with the content",
        "url": "https://learn.microsoft.com/purview/information-protection",
    },
    "Data Classification": {
        "full_name": "Microsoft Purview data classification (SITs, trainable classifiers, EDM, explorers)",
        "scope": "Sensitive information types, trainable classifiers, exact data match, Data explorer / Content explorer (classic), Activity explorer",
        "url": "https://learn.microsoft.com/purview/data-classification-overview",
    },
    "Data Loss Prevention": {
        "full_name": "Microsoft Purview Data Loss Prevention",
        "scope": "DLP for Exchange/SharePoint/OneDrive/Teams, Endpoint DLP, browser & network DLP, on-premises scanner, DLP for AI",
        "url": "https://learn.microsoft.com/purview/dlp-learn-about-dlp",
    },
    "Insider Risk Management": {
        "full_name": "Microsoft Purview Insider Risk Management",
        "scope": "Risk policies (data theft/leaks), sequence & anomaly detection, forensic evidence, Adaptive Protection",
        "url": "https://learn.microsoft.com/purview/insider-risk-management",
    },
    "Communication Compliance": {
        "full_name": "Microsoft Purview Communication Compliance",
        "scope": "Detection and remediation of policy-violating messages across Exchange, Teams, Viva Engage, Copilot",
        "url": "https://learn.microsoft.com/purview/communication-compliance-solution-overview",
    },
    "Information Barriers": {
        "full_name": "Microsoft Purview Information Barriers",
        "scope": "Segment-based restriction of two-way communication and collaboration between conflicting groups (ethical walls) in Teams, SharePoint, and OneDrive",
        "url": "https://learn.microsoft.com/purview/information-barriers",
    },
    "Data Lifecycle Management": {
        "full_name": "Microsoft Purview Data Lifecycle Management",
        "scope": "Retention policies and labels with retain-and-delete actions, adaptive scopes, inactive-mailbox handling, and mailbox archiving across the M365 estate",
        "url": "https://learn.microsoft.com/purview/data-lifecycle-management",
    },
    "Records Management": {
        "full_name": "Microsoft Purview Records Management",
        "scope": "File plan, record and regulatory-record declaration, event-based retention, single- and multi-stage disposition review, and proof of disposal",
        "url": "https://learn.microsoft.com/purview/records-management",
    },
    "eDiscovery": {
        "full_name": "Microsoft Purview eDiscovery",
        "scope": "Unified eDiscovery: searches, holds, cases; premium features (custodians, review sets, analytics). Classic experiences retired Aug 2025",
        "url": "https://learn.microsoft.com/purview/edisc",
    },
    "Audit": {
        "full_name": "Microsoft Purview Audit (Standard/Premium)",
        "scope": "Unified audit log; Premium: 1-yr default retention (10-yr add-on), crucial events (MailItemsAccessed), higher API bandwidth",
        "url": "https://learn.microsoft.com/purview/audit-solutions-overview",
    },
    "Compliance Manager": {
        "full_name": "Microsoft Purview Compliance Manager",
        "scope": "Regulatory assessment templates, improvement actions with continuous control testing, and a compliance score tracking control implementation across the tenant",
        "url": "https://learn.microsoft.com/purview/compliance-manager",
    },
    "DSPM": {
        "full_name": "Microsoft Purview Data Security Posture Management",
        "scope": "Data risk discovery/analytics across M365 + Azure/Fabric/third-party (current version); DSPM (classic) for M365",
        "url": "https://learn.microsoft.com/purview/data-security-posture-management-learn-about",
    },
    "DSPM for AI": {
        "full_name": "Microsoft Purview DSPM for AI (classic; converging into DSPM)",
        "scope": "Visibility and policy for AI interactions: M365 Copilot, agents, Entra-registered and third-party AI apps",
        "url": "https://learn.microsoft.com/purview/dspm-for-ai",
    },
}

# License strings — sourced ONLY from the Microsoft Purview service description per-feature rows.
SD = "https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description"
LIC = {
    "labels_manual": "Manual sensitivity labeling: Microsoft 365 E5/A5/G5/E3/A3/G3/F1/F3 or Business Premium; also Office 365 E5/A5/E3/A3, Enterprise Mobility + Security E3/E5, OneDrive for Business (Plan 2), and Azure Information Protection Plan 1/Plan 2",
    "labels_auto": "Automatic/policy-based sensitivity labeling: Microsoft 365 E5/A5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5 Information Protection & Governance",
    "label_encryption": "Label-based encryption: included with sensitivity labeling entitlements (manual E3+; automatic application E5-tier)",
    "customer_key": "Customer Key: Microsoft 365 E5/A5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, or Microsoft 365 E5/A5/F5/G5 Information Protection & Governance",
    "classification_analytics": "Data classification analytics (Data/Content/Activity explorer): Microsoft 365 E5/A5/G5, Office 365 E5, Microsoft 365 E5/A5/G5 Compliance (Purview Suite), or Microsoft 365 E5/A5/G5 Information Protection & Governance; E3/A3/G3 tenants keep the underlying Content explorer data aggregation without the explorer interfaces",
    "dlp_core": "DLP for Exchange/SharePoint/OneDrive: Microsoft 365 E5/A5/G5/E3/A3/G3 or Business Premium; also Office 365 E5/A5/G5/E3/A3/G3, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, SharePoint Online Plan 2, OneDrive for Business (Plan 2), or Exchange Online Plan 2",
    "dlp_teams": "DLP for Teams: Microsoft 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Information Protection & Governance (the service description lists an Office 365 E5/A5/G5 column for this feature but does not mark it included)",
    "dlp_endpoint": "Endpoint DLP: Microsoft 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Information Protection & Governance (no Office 365 path; Endpoint DLP is Microsoft 365 only)",
    # Added 2026-11-27 (Session 25) from the service description's "DLP for Microsoft Copilot" section, read that day.
    "dlp_copilot": "DLP for Microsoft Copilot and Copilot Chat: DLP that safeguards prompts is available to every user of Microsoft Copilot and Copilot Chat, Business and Enterprise plans included; DLP that restricts Copilot from processing files and emails needs Microsoft 365 E5/A5, Office 365 E5/A5, Microsoft Purview Suite/EDU/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5 Information Protection and Governance",
    "retention_basic": "Org/location-wide retention policies & manual retention labels: Microsoft 365 E5/A5/G5/E3/A3/G3 or Business Premium; also Office 365 E5/A5/G5/E3/A3/G3, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Information Protection & Governance",
    "retention_advanced": "Adaptive scopes / auto-apply retention: Microsoft 365 E5/A5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Information Protection & Governance",
    "records": "Records Management (file plan, record declaration, disposition review): Microsoft 365 E5/A5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Information Protection & Governance",
    "audit_std": "Audit (Standard): included across Microsoft 365/Office 365 enterprise, government, and business plans (180-day retention)",
    "audit_prem": "Audit (Premium): Microsoft 365 E5/A5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/G5/F5 eDiscovery & Audit; 10-year retention needs the add-on license",
    "ediscovery_std": "eDiscovery (search, cases, hold, export): Microsoft 365 E3 or Office 365 E3/A3/G3/F3; premium features (custodians, review sets, analytics): Microsoft 365 E5/A5/F5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, or Microsoft 365 E5/A5/F5/G5 eDiscovery & Audit",
    "irm": "Insider Risk Management: Microsoft 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Insider Risk Management",
    "cc": "Communication Compliance: Microsoft 365 E5/A5/G5, Office 365 E5/A5/G5, Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/A5/F5/G5 Insider Risk Management",
    "ib": "Information Barriers: Microsoft 365 E5/A5/G5, Microsoft Purview Suite, or E5 Insider Risk Management add-on (restricted users need licenses)",
    "cm": "Compliance Manager: baseline included with Microsoft 365/Office 365 plans; premium regulation templates licensed separately (3 premium templates included at E5/A5/G5)",
    "dspm": "DSPM: Microsoft 365 E5 or Microsoft Purview Suite (per DSPM get-started documentation; not yet a service-description row)",
    "dspm_ai": "DSPM for AI: Microsoft 365 E5 or Microsoft Purview Suite; monitored Copilot users need Microsoft 365 Copilot licenses; some non-M365 sources are pay-as-you-go",
}

# Frequently cited Learn URLs
URLS = {
    "labels": "https://learn.microsoft.com/purview/sensitivity-labels",
    "label_encrypt": "https://learn.microsoft.com/purview/encryption-sensitivity-labels",
    "ip": "https://learn.microsoft.com/purview/information-protection",
    "sit": "https://learn.microsoft.com/purview/sit-sensitive-information-type-entity-definitions",
    "classifiers": "https://learn.microsoft.com/purview/trainable-classifiers-learn-about",
    "data_explorer": "https://learn.microsoft.com/purview/data-classification-data-explorer",
    "content_explorer": "https://learn.microsoft.com/purview/data-classification-content-explorer",
    "activity_explorer": "https://learn.microsoft.com/purview/data-classification-activity-explorer",
    "dlp": "https://learn.microsoft.com/purview/dlp-learn-about-dlp",
    "dlp_endpoint": "https://learn.microsoft.com/purview/endpoint-dlp-learn-about",
    "dlp_policy": "https://learn.microsoft.com/purview/dlp-policy-reference",
    "retention": "https://learn.microsoft.com/purview/retention",
    "dlm": "https://learn.microsoft.com/purview/data-lifecycle-management",
    "records": "https://learn.microsoft.com/purview/records-management",
    "disposition": "https://learn.microsoft.com/purview/disposition",
    "edisc": "https://learn.microsoft.com/purview/edisc",
    "audit": "https://learn.microsoft.com/purview/audit-solutions-overview",
    "audit_search": "https://learn.microsoft.com/purview/audit-search",
    "audit_ai": "https://learn.microsoft.com/purview/audit-copilot",
    "irm": "https://learn.microsoft.com/purview/insider-risk-management",
    "adaptive": "https://learn.microsoft.com/purview/insider-risk-management-adaptive-protection",
    "cc": "https://learn.microsoft.com/purview/communication-compliance-solution-overview",
    "ib": "https://learn.microsoft.com/purview/information-barriers",
    "cm": "https://learn.microsoft.com/purview/compliance-manager",
    "cm_regs": "https://learn.microsoft.com/purview/compliance-manager-regulations-list",
    "dspm": "https://learn.microsoft.com/purview/data-security-posture-management-learn-about",
    # No "dspm_ai" URL: /purview/dspm-for-ai now carries a "(classic)" banner naming
    # data-security-posture-management-learn-about as its replacement (confirmed live 2026-07-20), so
    # the two rows that cited it were repointed to URLS["dspm"] — which both already cited, making the
    # repoint a de-duplication. LIC["dspm_ai"] and the "DSPM for AI" solution stay: the classic solution
    # is still a distinct licensed thing in the portal, and SOLUTIONS["DSPM for AI"] correctly keeps the
    # classic article as its own documentation. See docs/MAINTENANCE.md for the retirement trigger.
    "customer_key": "https://learn.microsoft.com/purview/customer-key-overview",
    # AI pages added 2026-11-27 (Session 25, ISO/IEC 42001).
    "dlp_copilot": "https://learn.microsoft.com/purview/dlp-microsoft365-copilot-location-learn-about",
    "ai_copilot": "https://learn.microsoft.com/purview/ai-m365-copilot",
    "ai_agents": "https://learn.microsoft.com/purview/ai-agents",
    "cc_ai": "https://learn.microsoft.com/purview/communication-compliance-copilot",
    "irm_templates": "https://learn.microsoft.com/purview/insider-risk-management-policy-templates",
    "cm_ai": "https://learn.microsoft.com/purview/compliance-manager-assessments",
    "sd": SD,
    "gcch": "https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/plan-for-microsoft-purview-gcc-high-deployments",
}

# GCC High/DoD note fragments (verified against the GCC High deployment guide, 2026-07-16)
GOV = {
    "dlp_endpoint": "Endpoint DLP, Teams DLP, and on-premises scanner: Available in GCC/GCC High/DoD (Purview GCC High deployment guide).",
    "labels_auto": "Auto-labeling for Exchange/SharePoint/OneDrive, Office apps, and containers: Available in GCC High; named-entity SITs remain on engineering backlog in GCC High.",
    "classification": "Content/Activity explorer analytics: Available in GCC High (Teams data in Content explorer still in development).",
    "audit": "Audit (Standard/Premium) incl. 1-year and 10-year retention: Available in GCC High/DoD.",
    "edisc": "eDiscovery standard and premium features: Available in GCC High (a few premium items, e.g., Teams transcript collection, in development).",
    "records": "Records Management incl. disposition review and proof of disposal: Available in GCC High; auto-apply record labels via trainable classifiers in development.",
    "irm": "IRM core policies (data theft by departing users, general data leaks, forensic evidence): Available in GCC High; analytics and several policy templates in preview/development.",
    "cc": "Communication Compliance core: Available in GCC High.",
    "ib": "Information Barriers: Available in GCC High.",
    "cm": "Compliance Manager: Available in GCC/GCC High/DoD; CMMC templates included by default for government tenants.",
    "customer_key": "Customer Key and Double Key Encryption: Available in GCC High.",
    "dspm_ai": "DSPM for AI in GCC High/DoD: available for supported AI sites only; browse-to-URL policies cannot be created.",
}

# ===========================================================================
# Entra (product #2, added 2026-07-17).
# Licensing verified against the Microsoft Entra licensing service description
# (https://learn.microsoft.com/entra/fundamentals/licensing) and ID Governance
# licensing fundamentals — NOT the Purview service description. Naming and
# government-cloud availability verified on Microsoft Learn 2026-07-17.
# ===========================================================================
ENTRA_SOLUTIONS = {
    "Conditional Access & Authentication": {
        "product": "entra",
        "full_name": "Microsoft Entra ID core: Conditional Access, authentication & directory access controls",
        "scope": "Entra ID core: Conditional Access policy engine (grant/block/session; device, location, app, risk conditions); MFA; authentication methods and strengths (phishing-resistant/FIDO2); authentication policies; RBAC; self-service password reset & password protection; unique identities; sign-in and audit logs",
        "url": "https://learn.microsoft.com/entra/identity/conditional-access/overview",
    },
    "Entra ID Protection": {
        "product": "entra",
        "full_name": "Microsoft Entra ID Protection",
        "scope": "Sign-in and user risk detection, risk-based Conditional Access, risky users / risky sign-ins reports, automated risk remediation",
        "url": "https://learn.microsoft.com/entra/id-protection/overview-identity-protection",
    },
    "Privileged Identity Management": {
        "product": "entra",
        "full_name": "Microsoft Entra Privileged Identity Management (PIM)",
        "scope": "Just-in-time, time-bound, approval-gated privileged role activation; activation MFA; PIM for Entra ID / Azure roles and groups; privileged-access alerts and audit history",
        "url": "https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-configure",
    },
    "Entra ID Governance": {
        "product": "entra",
        "full_name": "Microsoft Entra ID Governance",
        "scope": "Access reviews / recertification, entitlement management (access packages, approvals, expiration), lifecycle workflows (joiner-mover-leaver automation), separation-of-duties via incompatible access packages",
        "url": "https://learn.microsoft.com/entra/id-governance/identity-governance-overview",
    },
}

# ===========================================================================
# Intune (product #3, added 2026-07-17).
# Naming, capability surfaces, licensing, and government-cloud availability
# verified on Microsoft Learn 2026-07-17 against the Intune docs (current base
# learn.microsoft.com/intune/*), the Intune licensing article, and the
# "Microsoft Intune for US Government GCC High and DoD service description".
# ===========================================================================
INTUNE_SOLUTIONS = {
    "Device Compliance": {
        "product": "intune",
        "full_name": "Microsoft Intune device compliance policies",
        "scope": "Per-platform device compliance rules (encryption required, minimum OS version, password/PIN, jailbreak/root detection, Defender or Mobile Threat Defense threat level), tenant-wide compliance policy settings, actions for noncompliance with grace periods, and compliance status reported to Microsoft Entra ID, which is the device signal Conditional Access consumes",
        "url": "https://learn.microsoft.com/intune/device-security/compliance/overview",
    },
    "Device Configuration & Baselines": {
        "product": "intune",
        "full_name": "Microsoft Intune device configuration (settings catalog, configuration profiles, security baselines)",
        "scope": "Settings catalog and configuration profiles across Windows/macOS/iOS/Android/Linux, Microsoft-recommended security baselines (Windows MDM, Defender for Endpoint, Edge, M365 Apps), device restrictions, Wi-Fi/VPN/certificate deployment, Windows update rings and update policies",
        "url": "https://learn.microsoft.com/intune/device-configuration/overview",
    },
    "Endpoint Security": {
        "product": "intune",
        "full_name": "Microsoft Intune endpoint security policies",
        "scope": "Focused security policy surfaces: antivirus (Defender settings management), disk encryption (BitLocker/FileVault/Personal Data Encryption), firewall, attack surface reduction, App Control for Business, account protection incl. Windows LAPS, EDR onboarding policy, Endpoint Privilege Management (separately licensed add-on)",
        "url": "https://learn.microsoft.com/intune/device-security/endpoint-security-policies",
    },
    "App Protection & Management": {
        "product": "intune",
        "full_name": "Microsoft Intune app management and app protection policies (MAM)",
        "scope": "App protection policies for iOS/iPadOS and Android with or without device enrollment (encrypt org data inside managed apps, restrict cut/copy/paste and save-to-personal, app PIN, selective wipe of org data), app configuration policies, managed app deployment",
        "url": "https://learn.microsoft.com/intune/app-management/protection/overview",
    },
    "Enrollment & Device Lifecycle": {
        "product": "intune",
        "full_name": "Microsoft Intune device enrollment and lifecycle management",
        "scope": "Enrollment across Windows (automatic enrollment, Windows Autopilot), Apple (Automated Device Enrollment), and Android Enterprise; enrollment restrictions by platform/ownership; device inventory; remote actions (wipe, retire, remote lock); device retirement/decommissioning",
        "url": "https://learn.microsoft.com/intune/device-enrollment/guide",
    },
}

# ===========================================================================
# Defender XDR (product #4, added 2026-07-17).
# Naming, capability surfaces, per-workload licensing, and government-cloud
# availability verified on Microsoft Learn 2026-07-17 against the Microsoft
# Defender service description, the MDO service description, the MDE/MDVM/MDI/
# MDCA product docs, and the Defender US Government pages.
# ONE product, four workload solutions — the same pattern as Entra's CA/PIM/
# ID Protection/Governance. Cross-workload XDR-platform rows (unified incidents,
# advanced hunting, attack disruption) are carried by the workload owning the
# dominant signal (usually Defender for Endpoint) with the others in also_involves.
# ===========================================================================
DEFENDER_SOLUTIONS = {
    "Defender for Endpoint": {
        "product": "defender-xdr",
        "full_name": "Microsoft Defender for Endpoint (MDE)",
        "scope": ("Endpoint protection across Windows/macOS/Linux/iOS/Android: next-generation antivirus, attack surface "
                  "reduction, device control, endpoint firewall, network/web protection (Plan 1); EDR, automated "
                  "investigation & remediation, Defender Vulnerability Management core, threat analytics, advanced hunting "
                  "(Plan 2). Also carries the Defender XDR cross-workload surface (unified incidents, correlation, "
                  "automatic attack disruption)"),
        "url": "https://learn.microsoft.com/defender-endpoint/microsoft-defender-endpoint",
    },
    "Defender for Office 365": {
        "product": "defender-xdr",
        "full_name": "Microsoft Defender for Office 365 (MDO)",
        "scope": ("Email and collaboration threat protection for Exchange Online, Teams, SharePoint, and OneDrive: Safe "
                  "Attachments, Safe Links, anti-phishing/impersonation protection, real-time detections (Plan 1); Threat "
                  "Explorer, automated investigation & response, attack simulation training, campaign views, and full "
                  "Defender XDR integration (Plan 2)"),
        "url": "https://learn.microsoft.com/defender-office-365/mdo-about",
    },
    "Defender for Identity": {
        "product": "defender-xdr",
        "full_name": "Microsoft Defender for Identity (MDI)",
        "scope": ("Identity threat detection for on-premises and hybrid Active Directory: sensors on domain controllers, "
                  "AD FS/AD CS, and Entra Connect servers detecting reconnaissance, credential theft (pass-the-hash, "
                  "DCSync), lateral movement, and domain-dominance techniques; identity posture assessments. Boundary: "
                  "cloud-identity sign-in/user risk is Microsoft Entra ID Protection, a seam, not an overlap"),
        "url": "https://learn.microsoft.com/defender-for-identity/what-is",
    },
    "Defender for Cloud Apps": {
        "product": "defender-xdr",
        "full_name": "Microsoft Defender for Cloud Apps (MDCA; formerly Microsoft Cloud App Security)",
        "scope": ("CASB / SaaS security: Cloud Discovery of shadow IT, app risk scoring and sanctioning, OAuth app "
                  "governance, SaaS activity/anomaly monitoring, SaaS security posture management, and Conditional Access "
                  "App Control access/session policies. Boundary: session controls are reverse-proxy/Edge-in-browser only; "
                  "native desktop and mobile clients bypass them unless access policies block native-client sign-in"),
        "url": "https://learn.microsoft.com/defender-cloud-apps/what-is-defender-for-cloud-apps",
    },
}

# ===========================================================================
# Sentinel (product #5, added 2026-07-18).
# Naming, portal state, data-tier/retention model, consumption pricing, free/
# benefit data sources, and government-cloud availability verified on Microsoft
# Learn 2026-07-18 against the Sentinel overview, the Defender-portal and
# move-to-defender pages, the billing article, manage-data-overview (tiers &
# retention), the data lake overview, the M365 E5 benefit offer page, the
# Sentinel feature-availability page, and the unified-SecOps gov-support page.
# ONE product, seven functional solutions (Sentinel has no workload sub-brands;
# the functional surfaces are the natural pivot to reason in).
# Discipline: Sentinel evidences/detects, it does not enforce (see PRODUCTS notes).
# ===========================================================================
SENTINEL_SOLUTIONS = {
    "Data Collection & Connectors": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel data collection (connectors, Content hub, data collection rules)",
        "scope": ("Centralized security-log collection: 350+ out-of-the-box connectors (Microsoft 365 audit, Entra ID, "
                  "Defender XDR, Azure Activity, Defender for Cloud) plus third-party/on-premises ingestion via CEF/Syslog, "
                  "the Codeless Connector Platform, and Logstash; Content hub solutions; data collection rules; "
                  "SentinelHealth telemetry. Boundary: Sentinel centralizes, it does not create the source audit trail"),
        "url": "https://learn.microsoft.com/azure/sentinel/connect-data-sources",
    },
    "Analytics Rules & Detections": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel analytics (scheduled/NRT rules, Fusion correlation, ML anomalies)",
        "scope": ("KQL scheduled and near-real-time analytics rules, Microsoft security rules, Fusion multistage "
                  "correlation, ML anomaly detections, MITRE ATT&CK mapping, and event-to-incident promotion across every "
                  "connected source. Boundary: coverage follows the connector estate, and Defender XDR remains the native "
                  "detection engine inside Microsoft workloads"),
        "url": "https://learn.microsoft.com/azure/sentinel/threat-detection",
    },
    "Incident Management & Investigation": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel incident management and investigation",
        "scope": ("Unified incident queue in the Defender portal (bi-directional Defender XDR sync), incident tasks, case "
                  "management, entity pages and investigation timeline, incident advanced search, and SOC incident audit "
                  "metrics: the durable, auditable record of what was detected, investigated, decided, and by whom"),
        "url": "https://learn.microsoft.com/azure/sentinel/investigate-cases",
    },
    "Automation & Playbooks (SOAR)": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel automation (automation rules + Azure Logic Apps playbooks)",
        "scope": ("Automation rules for triage at scale (assignment, tagging, severity, suppression, closure) and Logic Apps "
                  "playbooks for response (enrich with TI, notify/ticket, invoke containment). Boundary: SOAR orchestrates; "
                  "remediation executes in the integrated enforcement products (Defender device isolation, Entra account "
                  "disable, firewall block), not Sentinel itself"),
        "url": "https://learn.microsoft.com/azure/sentinel/automate-incident-handling-with-automation-rules",
    },
    "UEBA & Hunting": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel User and Entity Behavior Analytics and threat hunting",
        "scope": ("UEBA behavioral baselining and anomaly scoring over Entra ID, on-premises AD (via MDI), and connected "
                  "activity (BehaviorAnalytics/IdentityInfo tables); proactive hunting queries, hunts, bookmarks, "
                  "livestream; search jobs over long-term data for historical hunts"),
        "url": "https://learn.microsoft.com/azure/sentinel/identify-threats-with-entity-behavior-analytics",
    },
    "Threat Intelligence": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel threat intelligence management",
        "scope": ("Ingestion, curation, and management of threat indicators via STIX/TAXII connectors, the upload API, TI "
                  "platform connectors, and the free Microsoft Defender Threat Intelligence feed; TI matching analytics "
                  "against ingested logs; threat intelligence workbook and research experience"),
        "url": "https://learn.microsoft.com/azure/sentinel/understand-threat-intelligence",
    },
    "Log Retention & Data Lake": {
        "product": "sentinel",
        "full_name": "Microsoft Sentinel data tiers and retention (analytics tier + data lake)",
        "scope": ("Per-table retention: analytics-tier retention (90 days included, extendable to 2 years) mirrored into "
                  "the Microsoft Sentinel data lake for total retention up to 12 years, a lake-only tier for high-volume "
                  "sources, and search/restore jobs for archived data: the mechanism behind 12-month (PCI) and multi-year "
                  "(CMMC/800-53) retention mandates. Boundary: customer-managed keys unsupported for data-lake data"),
        "url": "https://learn.microsoft.com/azure/sentinel/manage-data-overview",
    },
}

# ===========================================================================
# Defender for Cloud (product #6, added 2026-07-18 — the FINAL product; the roadmap is complete).
# Naming, plan structure, free-vs-paid CSPM boundary, regulatory-compliance-dashboard gate,
# CIEM state, Servers P1/P2 content, consumption meters, and Azure Government availability all
# verified live 2026-07-18 against the Defender for Cloud introduction, CSPM concept + enable
# pages, the CIEM page (permissions-management), the regulatory-compliance standards/assign
# pages, the Defender for Servers overview + plan-selection + data-ingestion-benefit pages,
# the support matrix, and the Azure pricing page.
# ONE product, five functional solutions (consolidation decisions: multicloud connectors fold
# into Foundational CSPM's scope — connectors are free and never the control story on their own;
# the eight per-resource CWPP plans other than Servers consolidate into one Workload Protection
# solution — Servers stands alone for its MDE licensing seam and P2 feature band; Defender for
# DNS is legacy-only since Aug 2023 — DNS alerts ride in Servers P2 for new subscriptions and
# no solution is registered; Defender Experts for Servers is a separately-sold managed service,
# out of scope).
# Discipline: Defender for Cloud assesses/detects, it does not remediate (see PRODUCTS notes).
# ===========================================================================
MDC_SOLUTIONS = {
    "Foundational CSPM": {
        "product": "defender-cloud",
        "full_name": "Microsoft Defender for Cloud Foundational CSPM (free tier)",
        "scope": ("The free posture layer on every onboarded subscription: secure score, security recommendations against "
                  "the Microsoft cloud security benchmark (MCSB, the default standard), asset inventory across "
                  "Azure/AWS/GCP, agentless multicloud connectors, and centralized security policy. Boundary: "
                  "recommendations are advisory, not remediation"),
        "url": "https://learn.microsoft.com/azure/defender-for-cloud/concept-cloud-security-posture-management",
    },
    "Defender CSPM": {
        "product": "defender-cloud",
        "full_name": "Microsoft Defender CSPM (paid posture plan)",
        "scope": "The paid posture plan that adds attack-path analysis and risk prioritization, agentless scanning, data-aware posture, and cloud entitlement management on top of the free tier.",
        "scope_detail": ("Advanced posture over the cloud security graph: attack path analysis and risk prioritization, cloud "
                  "security explorer, agentless vulnerability and secrets scanning, agentless container vulnerability "
                  "assessment, data-aware security posture (sensitive data discovery via the Purview classification "
                  "engine), CIEM (continuing after Entra Permissions Management's 2025 retirement), governance rules, and "
                  "AI security posture management. Boundary: identifies and prioritizes risk; remediation executes in the "
                  "resource platform"),
        "url": "https://learn.microsoft.com/azure/defender-for-cloud/tutorial-enable-cspm-plan",
    },
    "Regulatory Compliance Dashboard": {
        "product": "defender-cloud",
        "full_name": "Microsoft Defender for Cloud regulatory compliance dashboard",
        "scope": "Continuous assessment of your onboarded cloud resources against built-in and custom standards, with per-control pass/fail and downloadable reports.",
        "scope_detail": ("Continuous assessment of onboarded cloud resources against built-in standards (MCSB by default; "
                  "assignable standards include ISO/IEC 27001:2022, SOC 2/SOC 2023, PCI DSS v4.0.1, NIST SP 800-53 "
                  "R5.1.1, NIST 800-171, NIST CSF 2.0, CMMC L2 v2.0, HIPAA/HITRUST, GDPR, FedRAMP, and CIS benchmarks; "
                  "custom standards supported) with per-control pass/fail and downloadable reports. Scope boundary: it "
                  "covers onboarded cloud resources against a standard's technically-assessable subset, not M365, "
                  "on-premises, or procedural controls, and not an attestation (Purview Compliance Manager assesses the "
                  "M365 estate: a seam, not an overlap)"),
        "url": "https://learn.microsoft.com/azure/defender-for-cloud/regulatory-compliance-dashboard",
    },
    "Defender for Servers": {
        "product": "defender-cloud",
        "full_name": "Microsoft Defender for Servers (Plan 1 / Plan 2)",
        "scope": "Threat protection for Windows and Linux servers across Azure, AWS, GCP, and on-premises via Azure Arc, split into two plans with progressively deeper coverage.",
        "scope_detail": ("Server workload protection for Windows/Linux across Azure, AWS, GCP, and on-premises via Azure Arc. "
                  "Plan 1 centers on the integrated Defender for Endpoint for Servers (EDR; the MDE license rides with "
                  "the plan, a seam with Defender XDR). Plan 2 adds agentless machine scanning, premium Defender "
                  "Vulnerability Management, file integrity monitoring, just-in-time VM access, OS-baseline and "
                  "system-updates assessment, DNS-layer alerts, and a 500 MB/day ingestion allowance on the associated "
                  "Log Analytics/Sentinel workspace"),
        "url": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-servers-overview",
    },
    "Workload Protection Plans": {
        "product": "defender-cloud",
        "full_name": ("Microsoft Defender for Cloud workload protection plans (Storage, Databases, Containers, "
                      "App Service, Key Vault, Resource Manager, APIs, AI Services)"),
        "scope": "Per-resource threat detection and hardening for storage, databases, containers, App Service, Key Vault, Resource Manager, APIs, and AI services.",
        "scope_detail": ("Per-resource threat detection and hardening plans: Defender for Storage (activity monitoring, "
                  "on-upload malware scanning, sensitive data threat detection), Databases (SQL injection, brute-force, "
                  "anomaly detection, SQL vulnerability assessment across Azure SQL, SQL-on-machines, OSS databases, "
                  "Cosmos DB), Containers (Kubernetes hardening, image vulnerability assessment, runtime protection), "
                  "App Service, Key Vault and Resource Manager (control-plane anomaly detection), APIs, and AI Services. "
                  "Alerts stream into the Defender portal and Sentinel; remediation executes in the resource platform"),
        "url": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-cloud-introduction",
    },
}

# Tag existing (Purview) solutions, then merge Entra + Intune + Defender + Sentinel + Defender-for-Cloud
# solutions into the shared registry.
for _v in SOLUTIONS.values():
    _v.setdefault("product", "purview")
SOLUTIONS.update(ENTRA_SOLUTIONS)
SOLUTIONS.update(INTUNE_SOLUTIONS)
SOLUTIONS.update(DEFENDER_SOLUTIONS)
SOLUTIONS.update(SENTINEL_SOLUTIONS)
SOLUTIONS.update(MDC_SOLUTIONS)

# Derive each product's ordered solution list from the shared registry (product isolation).
PRODUCTS["purview"]["solutions"] = [k for k, v in SOLUTIONS.items() if v.get("product") == "purview"]
PRODUCTS["entra"]["solutions"] = [k for k, v in SOLUTIONS.items() if v.get("product") == "entra"]
PRODUCTS["intune"]["solutions"] = [k for k, v in SOLUTIONS.items() if v.get("product") == "intune"]
PRODUCTS["defender-xdr"]["solutions"] = [k for k, v in SOLUTIONS.items() if v.get("product") == "defender-xdr"]
PRODUCTS["sentinel"]["solutions"] = [k for k, v in SOLUTIONS.items() if v.get("product") == "sentinel"]
PRODUCTS["defender-cloud"]["solutions"] = [k for k, v in SOLUTIONS.items() if v.get("product") == "defender-cloud"]

# Entra licensing strings — from the Entra licensing service description (per-capability tiers).
ENTRA_LIC = {
    "ca": "Microsoft Entra Conditional Access: Microsoft Entra ID P1 (included in Microsoft 365 E3/E5/E7, Microsoft 365 F1/F3, Enterprise Mobility + Security E3, and Business Premium). Risk-based conditions additionally require Entra ID P2.",
    "mfa": "Multifactor authentication & authentication methods: Microsoft Entra ID Free (basic) and P1; authentication strengths and full policy control require Entra ID P1.",
    "id_protection": "Microsoft Entra ID Protection (risk-based policies, risky users/sign-ins): Microsoft Entra ID P2 (included in Microsoft 365 E5/E7, Microsoft Defender Suite (formerly Microsoft 365 E5 Security), Microsoft Defender Suite FLW, Microsoft Defender + Purview Suite FLW, and Enterprise Mobility + Security E5) or Microsoft Entra Suite.",
    "pim": "Privileged Identity Management: Microsoft Entra ID P2 or the Microsoft Entra ID Governance SKU.",
    "gov_core": "Access reviews & entitlement management (baseline capabilities previously GA in Entra ID P2): Microsoft Entra ID P2; advanced governance requires the Microsoft Entra ID Governance SKU or Microsoft Entra Suite.",
    "gov_lcw": "Lifecycle Workflows: Microsoft Entra ID Governance SKU or Microsoft Entra Suite (not included in standalone Entra ID P2).",
    "free": "Included with Microsoft Entra ID Free (all Microsoft cloud subscriptions).",
    # Added 2026-11-27 (Session 25) from the Entra licensing article and the Conditional Access for agents page.
    "agent_ca": "Conditional Access for agents through Microsoft Entra Agent ID: Microsoft 365 E7 (which includes Microsoft Agent 365 and Microsoft Entra Suite), or a Microsoft Agent 365 license paired with at least Microsoft Entra ID P1 or Microsoft 365 E3; agent risk-based policies need Microsoft Entra ID P2 or Microsoft 365 E5 with Agent 365. Agent 365 is an add-on to Microsoft 365 E5/A5 and Business Premium, or to Microsoft Defender Suite with Microsoft Purview Suite.",
}

ENTRA_URLS = {
    "entra_id": "https://learn.microsoft.com/entra/fundamentals/what-is-entra",
    "ca": "https://learn.microsoft.com/entra/identity/conditional-access/overview",
    "mfa": "https://learn.microsoft.com/entra/identity/authentication/concept-mfa-howitworks",
    "auth_methods": "https://learn.microsoft.com/entra/identity/authentication/overview-authentication",
    "auth_strengths": "https://learn.microsoft.com/entra/identity/authentication/concept-authentication-strengths",
    "id_protection": "https://learn.microsoft.com/entra/id-protection/overview-identity-protection",
    "pim": "https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-configure",
    "id_gov": "https://learn.microsoft.com/entra/id-governance/identity-governance-overview",
    "access_reviews": "https://learn.microsoft.com/entra/id-governance/access-reviews-overview",
    "entitlement": "https://learn.microsoft.com/entra/id-governance/entitlement-management-overview",
    "lcw": "https://learn.microsoft.com/entra/id-governance/what-are-lifecycle-workflows",
    "sod": "https://learn.microsoft.com/entra/id-governance/entitlement-management-access-package-incompatible",
    "licensing": "https://learn.microsoft.com/entra/fundamentals/licensing",
    "gov_licensing": "https://learn.microsoft.com/entra/id-governance/licensing-fundamentals",
    "gov_feature": "https://learn.microsoft.com/entra/identity/authentication/feature-availability",
    "sspr": "https://learn.microsoft.com/entra/identity/authentication/concept-sspr-howitworks",
    "rbac": "https://learn.microsoft.com/entra/identity/role-based-access-control/custom-overview",
    "agent_id": "https://learn.microsoft.com/entra/agent-id/what-is-microsoft-entra-agent-id",
    "agent_ca": "https://learn.microsoft.com/entra/identity/conditional-access/agent-id",
    "agent365_sd": "https://learn.microsoft.com/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365",
}

# Entra government-cloud notes (verified against the Entra feature-availability page, 2026-07-17).
ENTRA_GOV = {
    "ca": "Conditional Access: available in Azure Government (GCC, GCC High, DoD).",
    "mfa": "MFA and authentication methods (incl. passwordless/FIDO2, certificate-based auth): available in Azure Government (GCC/GCC High/DoD).",
    "id_protection": "ID Protection risk detections, risky-account investigation, and SIEM connectivity: available in Azure Government; Microsoft Entra threat-intelligence detection is not available in gov clouds.",
    "pim": "Privileged Identity Management: available in Azure Government (GCC/GCC High/DoD).",
    "gov": "Access reviews, entitlement management, PIM, and Lifecycle Workflows (Microsoft Entra ID Governance): available in GCC, GCC High, and DoD.",
    # Added 2026-11-27 (Session 25) from the Agent 365 service description's feature-availability table.
    "agent": "Microsoft Entra Agent ID: available in GCC per the Agent 365 service description, which does not state GCC High or DoD availability. Agent 365 met FedRAMP High controls on Oct 1, 2026, with final authorization pending, so confirm agent features per tenant before relying on them in GCC High or DoD.",
}

# Intune licensing strings — from the Microsoft Intune licensing article + advanced-capabilities
# article (July 2026 licensing model), NOT the Purview or Entra service descriptions.
INTUNE_LIC = {
    "p1": "Microsoft Intune Plan 1 (the base Intune service; included in Microsoft 365 bundles such as E3/E5/E7 and Enterprise Mobility + Security E3/E5, also available standalone)",
    "p1_ca": "Microsoft Intune Plan 1; enforcing the compliance signal through Conditional Access additionally requires Microsoft Entra ID P1",
    "epm": "Endpoint Privilege Management: included in Microsoft 365 E5 and E7 since July 2026, when Intune Suite capabilities were distributed across Microsoft 365 tiers; on any other plan it remains a separate Intune add-on license or the Microsoft Intune Suite, in addition to Intune Plan 1",
}

INTUNE_URLS = {
    "what_is": "https://learn.microsoft.com/intune/fundamentals/what-is-intune",
    "compliance": "https://learn.microsoft.com/intune/device-security/compliance/overview",
    "compliance_actions": "https://learn.microsoft.com/intune/device-security/compliance/configure-noncompliance-actions",
    "ca_integration": "https://learn.microsoft.com/intune/device-security/conditional-access-integration/overview",
    "config": "https://learn.microsoft.com/intune/device-configuration/overview",
    "settings_catalog": "https://learn.microsoft.com/intune/device-configuration/settings-catalog",
    "baselines": "https://learn.microsoft.com/intune/device-security/security-baselines/overview",
    "endpoint_security": "https://learn.microsoft.com/intune/device-security/endpoint-security-policies",
    "es_policy_types": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/manage-policies",
    "disk_encryption": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/disk-encryption",
    "bitlocker": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/encrypt-bitlocker-windows",
    "filevault": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/encrypt-filevault-macos",
    "monitor_encryption": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/monitor-encryption",
    "app_protection": "https://learn.microsoft.com/intune/app-management/protection/overview",
    "enrollment": "https://learn.microsoft.com/intune/device-enrollment/guide",
    "enrollment_windows": "https://learn.microsoft.com/intune/device-enrollment/windows/guide",
    "enrollment_restrictions": "https://learn.microsoft.com/intune/device-enrollment/restrictions",
    "epm": "https://learn.microsoft.com/intune/epm/overview",
    "antivirus": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/antivirus",
    "asr": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/attack-surface-reduction",
    "app_control": "https://learn.microsoft.com/intune/device-configuration/endpoint-security/manage-app-control",
    "device_actions": "https://learn.microsoft.com/intune/device-management/actions/",
    "retire": "https://learn.microsoft.com/intune/device-management/actions/retire",
    "wipe": "https://learn.microsoft.com/intune/device-management/actions/wipe",
    "wipe_corporate_data": "https://learn.microsoft.com/intune/app-management/protection/wipe-corporate-data",
    "app_dp_framework": "https://learn.microsoft.com/intune/app-management/protection/data-protection-framework",
    "update_rings": "https://learn.microsoft.com/intune/device-updates/windows/manage-update-rings",
    "windows_updates": "https://learn.microsoft.com/intune/device-updates/windows/",
    "manage_devices": "https://learn.microsoft.com/intune/device-management/inventory-and-status/device-details",
    "autopatch": "https://learn.microsoft.com/windows/deployment/windows-autopatch/overview/windows-autopatch-overview",
    "licensing": "https://learn.microsoft.com/intune/fundamentals/licensing",
    "gov": "https://learn.microsoft.com/intune/fundamentals/government-service",
    "advanced": "https://learn.microsoft.com/intune/fundamentals/advanced-capabilities",
}

# Intune government-cloud notes (verified against the Intune GCC High/DoD service description, 2026-07-17).
# Note: Intune GCC is the commercial Intune instance; "gov cloud" caveats below are GCC High/DoD.
INTUNE_GOV = {
    "core": "Core Intune MDM (compliance policies, configuration profiles, app policies) is available in GCC High/DoD; Intune for GCC runs on the commercial Intune instance.",
    "esp": "Endpoint security policies, incl. Defender for Endpoint security settings management, are supported in GCC, GCC High, and DoD.",
    "autopilot": "Windows Autopilot is not available in GCC High/DoD; Windows Autopilot device preparation is partially available (user-driven today; self-deploying and pre-provisioning modes still planned).",
    "updates": "Windows Autopatch and Windows feature/quality/expedite/driver update policies are not yet available in GCC High/DoD (planned).",
    "dha": "Windows Device Health Attestation is not yet available in GCC High/DoD, so compliance evaluations that rely on health attestation are limited there.",
    "suite": "In GCC High/DoD: Endpoint Privilege Management, Advanced Analytics, Enterprise App Management, Tunnel for MAM, firmware-over-the-air updates, and specialty devices management are supported; Cloud PKI (GCC High) and Remote Help are planned/not available.",
}

# Defender licensing strings — from the Microsoft Defender service description (per-workload sections),
# the MDO service description, and the MDE/MDVM/MDI product docs. NOT the Purview/Entra/Intune sources.
# Highest-risk axis in this product: MDE Plan 1 vs Plan 2 (EDR/AIR/vuln-mgmt/threat-analytics are P2-only)
# and MDO Plan 1 vs Plan 2 (Explorer/AIR/attack-sim/XDR-integration are P2-only).
DEFENDER_LIC = {
    "mde_p1": ("Microsoft Defender for Endpoint Plan 1: standalone or included in Microsoft 365 E3/A3/G3. "
               "P1 covers next-gen antivirus, attack surface reduction, device control, endpoint firewall, network "
               "protection, and manual response actions. EDR, automated investigation & remediation, vulnerability "
               "management, and threat analytics require Plan 2."),
    "mde_p2": ("Microsoft Defender for Endpoint Plan 2: standalone or included in Microsoft 365 E5/A5/G5, "
               "Windows 11/10 Enterprise E5/A5, Microsoft Defender Suite (formerly Microsoft 365 E5 Security)/EDU/GOV/FLW, "
               "or Microsoft Defender + Purview Suite FLW."),
    "mdvm": ("Defender Vulnerability Management core capabilities: included with Microsoft Defender for Endpoint Plan 2 "
             "(Microsoft 365 E5/A5/G5, Microsoft Defender Suite (formerly Microsoft 365 E5 Security)/EDU/GOV/FLW, or "
             "standalone P2). Premium capabilities (security baselines assessment, block vulnerable applications, "
             "browser-extension/certificate/hardware-firmware assessment) require the Defender Vulnerability Management "
             "add-on, available to Defender for Endpoint Plan 2, Microsoft 365 E5/A5/G5, Microsoft Defender Suite/EDU/GOV/FLW, "
             "Microsoft Defender + Purview Suite FLW, and Windows 11/10 Enterprise E5/A5/G5 customers; an MDVM standalone "
             "exists for non-P2 customers."),
    "mdo_p1": ("Microsoft Defender for Office 365 Plan 1: standalone, Microsoft 365 Business Premium, Microsoft 365 E3, "
               "Microsoft 365 E5/A5/G5, Office 365 E3, Office 365 E5/A5/G5, Microsoft Defender Suite (formerly Microsoft 365 "
               "E5 Security)/EDU/GOV/FLW, or Microsoft Defender + Purview Suite FLW. Microsoft 365 E3 and Office 365 E3 "
               "have included Plan 1 since July 1, 2026; that inclusion does not extend to Plan 2 capabilities."),
    "mdo_p2": ("Microsoft Defender for Office 365 Plan 2: standalone or included in Microsoft 365 E5/A5/G5, "
               "Office 365 E5/A5/G5, Microsoft Defender Suite (formerly Microsoft 365 E5 Security)/EDU/GOV/FLW, or Microsoft "
               "Defender + Purview Suite FLW. Threat Explorer, automated investigation & response, attack simulation training, "
               "campaign views, and Defender XDR integration are Plan 2-only."),
    "mdi": ("Microsoft Defender for Identity: standalone or included in Enterprise Mobility + Security E5/A5, "
            "Microsoft 365 E5/A5/G5, Microsoft Defender Suite (formerly Microsoft 365 E5 Security)/EDU/GOV/FLW, Microsoft "
            "Defender + Purview Suite FLW, or Microsoft Defender for Identity for Users."),
    "mdca": ("Microsoft Defender for Cloud Apps: standalone or included in Enterprise Mobility + Security E5, "
             "Microsoft 365 E5/A5/G5, Microsoft Defender Suite (formerly Microsoft 365 E5 Security)/EDU/GOV/FLW, "
             "Microsoft Purview Suite/EDU/GOV/FLW, Microsoft Defender + Purview Suite FLW, or Microsoft 365 E5/F5/G5 "
             "Information Protection and Governance. Conditional Access App Control additionally requires Microsoft "
             "Entra ID P1 licensing."),
    "xdr": ("Microsoft Defender XDR has no separate license; the unified portal and correlation come with any "
            "qualifying workload license (Microsoft 365 E5/A5; Microsoft 365 E3 with the Microsoft Defender Suite or "
            "Enterprise Mobility + Security E5 add-on; Microsoft 365 A3 with the A5 Security add-on; Windows 11/10 "
            "Enterprise E5/A5; Enterprise Mobility + Security E5/A5; Office 365 E5/A5; Microsoft 365 Business Premium; "
            "or standalone Defender workload licenses). Automatic attack disruption and threat analytics require "
            "Defender for Endpoint Plan 2."),
}

DEFENDER_URLS = {
    "xdr": "https://learn.microsoft.com/defender-xdr/microsoft-365-defender",
    "xdr_prereq": "https://learn.microsoft.com/defender-xdr/prerequisites",
    "incidents": "https://learn.microsoft.com/defender-xdr/investigate-incidents",
    "hunting": "https://learn.microsoft.com/defender-xdr/advanced-hunting-overview",
    "custom_detections": "https://learn.microsoft.com/defender-xdr/custom-detections-overview",
    "attack_disruption": "https://learn.microsoft.com/defender-xdr/automatic-attack-disruption",
    "air": "https://learn.microsoft.com/defender-xdr/m365d-autoir",
    "threat_analytics": "https://learn.microsoft.com/defender-xdr/threat-analytics",
    "mde": "https://learn.microsoft.com/defender-endpoint/microsoft-defender-endpoint",
    "mde_p1": "https://learn.microsoft.com/defender-endpoint/defender-endpoint-plan-1",
    "ngav": "https://learn.microsoft.com/defender-endpoint/microsoft-defender-antivirus-windows",
    "edr": "https://learn.microsoft.com/defender-endpoint/overview-endpoint-detection-response",
    "asr": "https://learn.microsoft.com/defender-endpoint/attack-surface-reduction-overview",
    "device_control": "https://learn.microsoft.com/defender-endpoint/device-control-overview",
    "network_protection": "https://learn.microsoft.com/defender-endpoint/network-protection",
    "web_content_filtering": "https://learn.microsoft.com/defender-endpoint/web-content-filtering",
    "mdvm": "https://learn.microsoft.com/defender-vulnerability-management/defender-vulnerability-management",
    "mdvm_plans": "https://learn.microsoft.com/defender-vulnerability-management/defender-vulnerability-management-capabilities",
    "mdo": "https://learn.microsoft.com/defender-office-365/mdo-about",
    "safe_attachments": "https://learn.microsoft.com/defender-office-365/safe-attachments-about",
    "safe_links": "https://learn.microsoft.com/defender-office-365/safe-links-about",
    "anti_phishing": "https://learn.microsoft.com/defender-office-365/anti-phishing-protection-about",
    "attack_sim": "https://learn.microsoft.com/defender-office-365/attack-simulation-training-get-started",
    "threat_explorer": "https://learn.microsoft.com/defender-office-365/threat-explorer-real-time-detections-about",
    "mdi": "https://learn.microsoft.com/defender-for-identity/what-is",
    "mdca": "https://learn.microsoft.com/defender-cloud-apps/what-is-defender-for-cloud-apps",
    "caac": "https://learn.microsoft.com/defender-cloud-apps/proxy-intro-aad",
    "cloud_discovery": "https://learn.microsoft.com/defender-cloud-apps/set-up-cloud-discovery",
    "app_governance": "https://learn.microsoft.com/defender-cloud-apps/app-governance-manage-app-governance",
    "sd": "https://learn.microsoft.com/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-defender-service-description",
    "mdo_sd": "https://learn.microsoft.com/office365/servicedescriptions/office-365-advanced-threat-protection-service-description",
    "gov": "https://learn.microsoft.com/defender-xdr/usgov",
    "mde_gov": "https://learn.microsoft.com/defender-endpoint/gov",
    "mdo_gov": "https://learn.microsoft.com/defender-office-365/mdo-gov",
    "mdi_gov": "https://learn.microsoft.com/defender-for-identity/us-govt-gcc-high",
    # AI pages added 2026-11-27 (Session 25, ISO/IEC 42001).
    "ai_protect": "https://learn.microsoft.com/security/security-for-ai/protect",
    "mdca_govern": "https://learn.microsoft.com/defender-cloud-apps/governance-discovery",
    "mdca_mde_govern": "https://learn.microsoft.com/defender-cloud-apps/mde-govern",
    "mdca_risk_score": "https://learn.microsoft.com/defender-cloud-apps/risk-score",
    "ai_discover": "https://learn.microsoft.com/security/security-for-ai/discover",
}

# Defender government-cloud notes (verified against the Defender XDR US Government page and the
# per-workload US Government pages, 2026-07-17).
DEFENDER_GOV = {
    "xdr": ("Defender XDR (unified portal, incidents, advanced hunting, attack disruption): available in GCC, GCC High, "
            "and DoD; Microsoft Threat Experts is not available in gov clouds; preview features are commercial-only."),
    "mde": ("Defender for Endpoint: available in GCC, GCC High, and DoD (G3 includes Plan 1; G5/G5 Security include "
            "Plan 2); some capabilities lag commercial, so verify per feature on the MDE US Government page."),
    "mdvm": ("Defender Vulnerability Management core (with MDE Plan 2): available in GCC, GCC High, and DoD; the MDVM "
             "add-on trial is not available in GCC High/DoD, so confirm add-on purchase options for gov tenants."),
    "mdo": ("Defender for Office 365: available in GCC, GCC High, and DoD (Plan 2 via G5, E5 for GCC High, G5 for DoD, "
            "Defender Suite, or standalone licenses)."),
    "mdi": ("Defender for Identity: available in GCC, GCC High, and DoD (dedicated gov offerings; sensor endpoints on "
            ".azure.us for GCC High/DoD)."),
    "mdca": ("Defender for Cloud Apps: available in GCC, GCC High, and DoD as dedicated gov offerings (commercial-tenant "
             "MDCA must transition to the GCC version for gov eligibility)."),
}

# Sentinel licensing strings — CONSUMPTION model, from the Sentinel billing article, the manage-data-overview
# tiers/retention article, and the Microsoft 365 E5 benefit offer page (azure.microsoft.com/offers/
# sentinel-microsoft-365-offer). NOT per-user, NOT from any service description. Every Sentinel row sets
# licensing_model="consumption". Highest-risk axes: free-vs-paid data types (alerts free, raw logs paid)
# and the retention meters (analytics-tier vs data-lake) behind multi-year retention mandates.
SENTINEL_LIC = {
    "ingest": ("Microsoft Sentinel is consumption-priced on data ingestion (no per-user license): pay-as-you-go per GB "
               "into the analytics tier, or commitment tiers from 100 GB/day at discounted effective rates; simplified "
               "pricing combines Log Analytics + Sentinel meters. A 50 GB/day commitment tier launched Oct 1, 2025 and "
               "remains in public preview: its promotional pricing was extended through Dec 31, 2026, and customers who "
               "sign up in that window lock in the discounted rate through Mar 31, 2027."),
    "retention": ("Consumption-priced retention: analytics-tier retention beyond the included 90 days is billed per GB "
                  "(extendable to 2 years); Microsoft Sentinel data lake total retention up to 12 years is billed per "
                  "compressed GB/month (6:1 compression assumption) plus per-GB query/processing meters when archived "
                  "data is scanned. These are the meters behind 12-month (PCI DSS) and multi-year (CMMC/800-53) retention mandates."),
    "free_benefit": ("Free data sources: Office 365 audit activity (SharePoint/Exchange/Teams), Azure Activity, and all "
                     "Microsoft Defender security alerts/incidents ingest at no charge. Microsoft 365 E7/E5/A5/F5/G5 and "
                     "their Security counterparts additionally get a data grant of up to 5 MB/user/day covering Entra ID "
                     "sign-in/audit logs, Defender for Cloud Apps shadow-IT discovery, Purview Information Protection "
                     "logs, and Defender XDR advanced-hunting tables; the grant requires an Enterprise, Enterprise "
                     "Subscription, or CSP agreement, and raw Microsoft logs beyond it are paid ingestion."),
    "soar": ("Microsoft Sentinel automation rules are included with the workspace (consumption-priced service); Logic "
             "Apps playbooks are billed separately under Azure Logic Apps consumption meters."),
    "included": ("Included with Microsoft Sentinel on the workspace (no separate license); cost follows the "
                 "consumption-priced data volume the capability operates over."),
}

SENTINEL_URLS = {
    "overview": "https://learn.microsoft.com/azure/sentinel/overview",
    "defender_portal": "https://learn.microsoft.com/azure/sentinel/microsoft-sentinel-defender-portal",
    "billing": "https://learn.microsoft.com/azure/sentinel/billing",
    "offer": "https://azure.microsoft.com/offers/sentinel-microsoft-365-offer/",
    "tiers": "https://learn.microsoft.com/azure/sentinel/manage-data-overview",
    "table_mgmt": "https://learn.microsoft.com/azure/sentinel/manage-table-tiers-retention",
    "datalake": "https://learn.microsoft.com/azure/sentinel/datalake/sentinel-lake-overview",
    "connect": "https://learn.microsoft.com/azure/sentinel/connect-data-sources",
    "connectors_ref": "https://learn.microsoft.com/azure/sentinel/data-connectors-reference",
    "cef_syslog": "https://learn.microsoft.com/azure/sentinel/connect-cef-syslog-ama",
    "xdr_connector": "https://learn.microsoft.com/azure/sentinel/connect-microsoft-365-defender",
    "o365_connector": "https://learn.microsoft.com/azure/sentinel/connect-services-api-based",
    "analytics": "https://learn.microsoft.com/azure/sentinel/threat-detection",
    "nrt": "https://learn.microsoft.com/azure/sentinel/near-real-time-rules",
    "fusion": "https://learn.microsoft.com/azure/sentinel/fusion",
    "anomalies": "https://learn.microsoft.com/azure/sentinel/soc-ml-anomalies",
    "incidents": "https://learn.microsoft.com/azure/sentinel/investigate-cases",
    "incident_tasks": "https://learn.microsoft.com/azure/sentinel/incident-tasks",
    "soc_metrics": "https://learn.microsoft.com/azure/sentinel/manage-soc-with-incident-metrics",
    "automation_rules": "https://learn.microsoft.com/azure/sentinel/automate-incident-handling-with-automation-rules",
    "playbooks": "https://learn.microsoft.com/azure/sentinel/automation/automate-responses-with-playbooks",
    "ueba": "https://learn.microsoft.com/azure/sentinel/identify-threats-with-entity-behavior-analytics",
    "hunting": "https://learn.microsoft.com/azure/sentinel/hunting",
    "search": "https://learn.microsoft.com/azure/sentinel/search-jobs",
    "ti": "https://learn.microsoft.com/azure/sentinel/understand-threat-intelligence",
    "ti_matching": "https://learn.microsoft.com/azure/sentinel/use-matching-analytics-to-detect-threats",
    "health": "https://learn.microsoft.com/azure/sentinel/health-audit",
    "workbooks": "https://learn.microsoft.com/azure/sentinel/monitor-your-data",
    "feature_avail": "https://learn.microsoft.com/azure/sentinel/feature-availability",
    "gov": "https://learn.microsoft.com/unified-secops/gov-support",
    "cloud_support": "https://learn.microsoft.com/azure/security/fundamentals/feature-availability",
    "copilot_table": "https://learn.microsoft.com/azure/azure-monitor/reference/tables/copilotactivity",
}

# Sentinel government-cloud notes (verified 2026-07-18 against the unified-SecOps gov-support page, the
# Sentinel feature-availability page, and the cloud feature-availability fundamentals page).
SENTINEL_GOV = {
    "portal": ("Sentinel in the Defender portal: all generally-available unified-SecOps features are supported in GCC, "
               "GCC High, and DoD (portal URLs security.microsoft.us / security.apps.mil); preview features are "
               "commercial-cloud only; in GCC, advanced-hunting queries spanning both Sentinel and Defender XDR tables "
               "are not supported."),
    "azgov": ("Azure Government feature gaps: summary rules, SOC optimization, SIEM migration, repositories, MDTI "
              "matching analytics, URL detonation, and TI GeoLocation/WhoIs enrichment are not available; scheduled/NRT/"
              "Fusion analytics, automation rules, playbooks, watchlists, and core UEBA are GA (peer/blast-radius "
              "enrichments commercial-only). The M365 E5/G5 Sentinel data-grant benefit includes USGOV_GCCHIGH and "
              "USGOV_DOD SKUs."),
    "dod": ("Office 365 DoD pairing: the Microsoft Defender XDR connector is listed as not available for DoD tenants "
            "(alert-level data types via other Defender connectors vary), so verify raw XDR-table ingestion per tenant "
            "before relying on it in DoD."),
}

# Defender for Cloud licensing strings — CONSUMPTION model (the Sentinel pattern: meters, not SKUs),
# from the Azure pricing page (azure.microsoft.com/pricing/details/defender-for-cloud/), the CSPM
# concept/enable pages, the assign-regulatory-compliance-standards prerequisites, the Defender for
# Servers overview/plan-selection pages, and the data-ingestion-benefit page — all fetched live
# 2026-07-18. NOT per-user, NOT from any service description. Every Defender for Cloud row sets
# licensing_model="consumption". Highest-risk axes: the free-Foundational vs paid-Defender-CSPM
# feature boundary, the regulatory-compliance-dashboard paid-plan gate (any plan EXCEPT Servers P1
# and APIs P1), and the Servers P1/P2 split (MDE license rides with BOTH plans; premium MDVM, FIM,
# JIT, agentless scanning, and the 500 MB/day ingestion benefit are P2).
MDC_LIC = {
    "foundational": ("Foundational CSPM is free on every subscription/account onboarded to Defender for Cloud (secure "
                     "score, MCSB security recommendations, asset inventory, multicloud connectors): no per-user "
                     "license and no charge. The paid plans below are consumption-priced per protected resource."),
    "cspm": ("Defender CSPM: consumption-priced per billable resource per month. It protects all multicloud workloads "
             "but bills only on servers, storage accounts, databases (OSS/SQL incl. servers-on-machines), and "
             "serverless resources (conversion ratios apply). 30-day free trial on first enablement; a 1-year "
             "pre-purchase plan (Commit Units) discounts up to 22%."),
    "servers_p1": ("Defender for Servers Plan 1: consumption-priced per protected server per hour, billed monthly. "
                   "Plan 1 centers on the integrated Microsoft Defender for Endpoint for Servers license (EDR); "
                   "customers already licensed for MDE for Servers can request a price adjustment through Azure "
                   "support (the MDE portion is not double-charged)."),
    "servers_p2": ("Defender for Servers Plan 2: consumption-priced per protected server per hour, billed monthly. "
                   "Includes everything in Plan 1 (incl. the integrated MDE for Servers license) plus agentless "
                   "machine scanning, premium Defender Vulnerability Management capabilities, file integrity "
                   "monitoring, just-in-time VM access, OS baseline/system-updates assessment, DNS-layer alerts, and "
                   "a 500 MB/day free security-data ingestion allowance on the associated Log Analytics/Microsoft "
                   "Sentinel workspace (applies to designated security tables)."),
    "workload": ("Consumption-priced per protected resource, metered by plan: Defender for Storage per storage "
                 "account/month plus per-transaction overage above 73M/month and per-GB malware scanning; Defender "
                 "for Databases per database server (Cosmos DB per provisioned RU); Defender for Containers per vCore "
                 "of Kubernetes worker nodes (includes a monthly image-scan allowance); Defender for App Service per "
                 "app instance; Defender for Key Vault per vault/month; Defender for Resource Manager per "
                 "subscription/month; Defender for APIs by call-volume plan tier (Plans 1–5); AI Services per 1K "
                 "tokens. 30-day free trial on first enablement (malware scanning excluded)."),
    "dashboard": ("Regulatory compliance dashboard: the default Microsoft cloud security benchmark (MCSB) assessment "
                  "is included free with Defender for Cloud. Assigning additional built-in or custom compliance "
                  "standards requires at least one paid Defender for Cloud plan on the assessed scope, meaning any "
                  "plan except Defender for Servers Plan 1 and Defender for APIs Plan 1."),
}

MDC_URLS = {
    "overview": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-cloud-introduction",
    "cspm": "https://learn.microsoft.com/azure/defender-for-cloud/concept-cloud-security-posture-management",
    "cspm_enable": "https://learn.microsoft.com/azure/defender-for-cloud/tutorial-enable-cspm-plan",
    "secure_score": "https://learn.microsoft.com/azure/defender-for-cloud/secure-score-security-controls",
    "recommendations": "https://learn.microsoft.com/azure/defender-for-cloud/security-policy-concept",
    "inventory": "https://learn.microsoft.com/azure/defender-for-cloud/asset-inventory",
    "onboard_aws": "https://learn.microsoft.com/azure/defender-for-cloud/quickstart-onboard-aws",
    "onboard_gcp": "https://learn.microsoft.com/azure/defender-for-cloud/quickstart-onboard-gcp",
    "attack_path": "https://learn.microsoft.com/azure/defender-for-cloud/concept-attack-path",
    "explorer": "https://learn.microsoft.com/azure/defender-for-cloud/how-to-manage-cloud-security-explorer",
    "agentless": "https://learn.microsoft.com/azure/defender-for-cloud/concept-agentless-data-collection",
    "ciem": "https://learn.microsoft.com/azure/defender-for-cloud/permissions-management",
    "dspm": "https://learn.microsoft.com/azure/defender-for-cloud/concept-data-security-posture",
    "governance": "https://learn.microsoft.com/azure/defender-for-cloud/governance-rules",
    "mcsb": "https://learn.microsoft.com/azure/defender-for-cloud/concept-regulatory-compliance",
    "reg_standards": "https://learn.microsoft.com/azure/defender-for-cloud/concept-regulatory-compliance-standards",
    "assign_standards": "https://learn.microsoft.com/azure/defender-for-cloud/assign-regulatory-compliance-standards",
    "dashboard": "https://learn.microsoft.com/azure/defender-for-cloud/regulatory-compliance-dashboard",
    "servers": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-servers-overview",
    "servers_plan": "https://learn.microsoft.com/azure/defender-for-cloud/plan-defender-for-servers-select-plan",
    "mde_integration": "https://learn.microsoft.com/azure/defender-for-cloud/integration-defender-for-endpoint",
    "data_benefit": "https://learn.microsoft.com/azure/defender-for-cloud/data-ingestion-benefit",
    "fim": "https://learn.microsoft.com/azure/defender-for-cloud/file-integrity-monitoring-overview",
    "jit": "https://learn.microsoft.com/azure/defender-for-cloud/just-in-time-access-overview",
    "updates": "https://learn.microsoft.com/azure/defender-for-cloud/enable-periodic-system-updates",
    "os_misconfig": "https://learn.microsoft.com/azure/defender-for-cloud/operating-system-misconfiguration",
    "storage": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-storage-introduction",
    "storage_sensitivity": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-storage-data-sensitivity",
    "malware_scan": "https://learn.microsoft.com/azure/defender-for-cloud/introduction-malware-scanning",
    "containers": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-containers-introduction",
    "databases": "https://learn.microsoft.com/azure/defender-for-cloud/tutorial-enable-databases-plan",
    "sql": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-sql-introduction",
    "app_service": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-app-service-introduction",
    "key_vault": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-key-vault-introduction",
    "arm": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-resource-manager-introduction",
    "apis": "https://learn.microsoft.com/azure/defender-for-cloud/defender-for-apis-introduction",
    "ai": "https://learn.microsoft.com/azure/defender-for-cloud/ai-threat-protection",
    "ai_spm": "https://learn.microsoft.com/azure/defender-for-cloud/ai-security-posture",
    "ai_model": "https://learn.microsoft.com/azure/defender-for-cloud/ai-model-security",
    "alerts": "https://learn.microsoft.com/azure/defender-for-cloud/alerts-overview",
    "xdr_integration": "https://learn.microsoft.com/azure/defender-for-cloud/concept-integration-365",
    "export_siem": "https://learn.microsoft.com/azure/defender-for-cloud/export-to-siem",
    "workflow": "https://learn.microsoft.com/azure/defender-for-cloud/workflow-automation",
    "support_matrix": "https://learn.microsoft.com/azure/defender-for-cloud/support-matrix-defender-for-cloud",
    "pricing": "https://azure.microsoft.com/pricing/details/defender-for-cloud/",
}

# Defender for Cloud government-cloud notes (verified against the Defender for Cloud support matrix
# cloud-support table, 2026-07-18). For an Azure-resource product, "government cloud" = Azure
# Government (US Gov Arizona/Texas/Virginia — the Azure platform serving GCC High/DoD organizations);
# the M365 GCC/GCC High/DoD distinction does not apply to Azure resources.
MDC_GOV = {
    "core": ("Available in Azure Government: Foundational CSPM (asset inventory, MCSB recommendations, secure score), "
             "Defender CSPM, Defender for Servers (P1/P2), Defender for Storage, Containers, Key Vault, Resource "
             "Manager, and the SQL/open-source database plans are GA."),
    # 2026-11-27 (AUDIT-FINDINGS SS42): AI Services threat protection and Defender for Cosmos DB removed from
    # this list; the support matrix (updated 2026-11-24) now shows both GA in Azure Government.
    "gaps": ("Azure Government gaps: Defender for APIs, Defender for App Service, and DevOps security are not "
             "available; within Defender CSPM, CIEM, the Data & AI security dashboard, EASM integration, ServiceNow "
             "integration, and code-to-runtime mapping are not available; Defender for Storage sensitive data threat "
             "detection is not available (DSPM sensitive data scanning is GA)."),
    "ai": ("Defender for AI Services and AI security posture management (Defender CSPM) are GA in Azure "
           "Government. Suspicious prompt evidence, the Data & AI security dashboard, and DevOps security, which "
           "scans code and infrastructure as code, are not available there."),
    "dashboard": ("Regulatory compliance dashboard: GA in Azure Government (configuration via the Azure portal "
                  "experience; available standards vary by cloud, so verify the standard list in the target cloud)."),
    "servers": ("Defender for Servers P1/P2: GA in Azure Government; file integrity monitoring GA (not supported in "
                "GovCon Cloud Moderate)."),
}


# ---------------------------------------------------------------------------
# Reusable structured-row builders for products #2+ (Entra, then Intune/Defender/
# Sentinel/Defender-for-Cloud). Unlike the legacy Purview rows (free-text
# non_purview_dependencies split by the one-time migration), new product rows are
# authored with STRUCTURED dependencies directly — no heuristic parsing, primary/
# contributing stated explicitly. legacy_dependencies is "" (there is no legacy string).
# ---------------------------------------------------------------------------
def rel(product, role, note, solution=None):
    """Build one related_microsoft entry. role ∈ {primary, contributing}."""
    assert role in ("primary", "contributing"), f"bad role {role}"
    return {"product": product, "solution": solution, "role": role, "note": note}


def prow(product, framework, framework_version, id, control_ref, control_domain, control_intent,
         solution, capability_detail, how_it_supports, config_evidence_example, operational_evidence_example,
         related_microsoft, external_dependencies, coverage, confidence, license_requirement,
         cloud_availability_note, sources, last_verified, licensing_model="per_user",
         also_involves=None, status="verified"):
    """Structured row for a non-migrated product. `solution` populates the schema-stable
    `purview_solution` field (the mapped-solution field, product-agnostic despite its name)."""
    return {
        "id": id, "product": product, "framework": framework, "framework_version": framework_version,
        "control_ref": control_ref, "control_domain": control_domain, "control_intent": control_intent,
        "purview_solution": solution, "also_involves": also_involves or [],
        "capability_detail": capability_detail, "how_it_supports": how_it_supports,
        "config_evidence_example": config_evidence_example, "operational_evidence_example": operational_evidence_example,
        "related_microsoft": related_microsoft, "external_dependencies": external_dependencies,
        "legacy_dependencies": "",
        "coverage": coverage, "confidence": confidence,
        "license_requirement": license_requirement, "licensing_model": licensing_model,
        "cloud_availability_note": cloud_availability_note, "sources": sources,
        "status": status, "last_verified": last_verified,
    }
