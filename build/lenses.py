"""Cross-framework lenses (REVIEW-2026-11 E-02, Session 27).

A lens gathers rows from several frameworks under one reader question. An industry lens does that by
whole framework; a cross-framework lens picks rows, because the question ("where does the stack meet
AI governance?") cuts across frameworks that are mostly about something else. The AI lens is the
first and, for now, the only one.

WHERE THIS SHIPS. `assemble.py` calls `resolve_lenses(rows)` and writes the result to
`META["lenses"]`: a list, each entry carrying its id, name, note, the membership rule in words, and
the resolved `row_ids` in the order the lens page renders them. The page and any JSON consumer read
that one list. There is deliberately no row-level `lenses` field: membership is a property of the
lens, and a row field would have put a reader-feature change into 426 rows' diffs.

MEMBERSHIP IS DECLARED, THEN CHECKED. A lens names
  * `frameworks`: frameworks whose every row belongs (new rows join on their own),
  * `domains`:    (framework, control_domain) pairs whose every row belongs, and
  * `rows`:       single rows from other frameworks, each named by id.

THE GUARD IS SELF-HONEST, like check_stack_rationales. For a lens with a `term` pattern, every row
outside the declared frameworks and domains whose mapping text (TERM_FIELDS) matches the pattern
must be either listed in `rows` or listed in `excluded` with a reason. A new row that maps an AI
capability therefore cannot ship without someone deciding whether the AI lens shows it; the build
fails until it is placed. The reverse also holds: a listed row whose text no longer matches the
pattern fails too, so a re-verification that drops the AI clause from a row also drops the row
from the lens, or records why it stays.

TERM_FIELDS are the three fields that state the mapping claim. The licensing and evidence fields
are left out on purpose: Defender for Cloud's licensing strings name the AI threat-protection plan
on rows that have nothing to do with AI, and matching them would pull 19 such rows in.
Nothing here is dated or derived from the clock, so a content-free rebuild leaves the JSON unchanged.
"""
import re

TERM_FIELDS = ("control_intent", "capability_detail", "how_it_supports")

LENSES = [
    {
        "id": "ai",
        "name": "AI governance",
        "note": ("Every row where the Microsoft stack meets AI governance, from any framework: the two AI "
                 "frameworks in full, the AI Systems section of the SSPA DPR, and the rows in other "
                 "frameworks whose mapping names an AI capability."),
        "rule": ("All ISO/IEC 42001 and NIST AI RMF rows; every SSPA DPR Section K row; and any other row "
                 "whose control intent, capability, or support text names AI, Copilot, or generative AI as "
                 "a word. The build fails if a row meets that test and is neither in the lens nor "
                 "excluded with a reason."),
        "frameworks": ["iso-42001", "nist-ai-rmf"],
        "domains": [("sspa-dpr", "K AI Systems")],
        "rows": [
            "dpr-j40",                # Endpoint DLP over staff use of third-party AI sites
            "iso-a-8-16-mdc",         # threat protection that includes AI services
            "csf-pr-ds-10",           # data in use, paste-to-AI channels
            "csf-de-cm-03-ai",        # monitoring the generative AI channel
            "csf-de-cm-03-defender",  # Cloud Discovery of generative AI apps
            "csf-de-cm-09-mdc",       # runtime monitoring that includes AI service interactions
            "gdpr-35",                # DSPM for AI as DPIA input for AI processing
        ],
        "excluded": {},
        "term": r"(?<![a-z0-9])(ai|copilot|generative)(?![a-z0-9])",
    },
]


def _text(r):
    return " ".join(str(r.get(f) or "") for f in TERM_FIELDS).lower()


def resolve_lenses(rows, framework_order):
    """Validate every lens against the rows and return the list that ships in META["lenses"].

    Pure assertions plus a deterministic resolution. Row order follows the framework display order
    and, within a framework, the order the rows are authored in, which is the order the framework
    view shows them.
    """
    by_id = {r["id"]: r for r in rows}
    fw_rank = {f: i for i, f in enumerate(framework_order)}
    seen_ids, out = set(), []
    for lens in LENSES:
        lid = lens["id"]
        assert re.fullmatch(r"[a-z0-9-]+", lid), f"lens id {lid!r} is not a URL-safe slug"
        assert lid not in seen_ids, f"duplicate lens id {lid!r}"
        seen_ids.add(lid)
        for k in ("name", "note", "rule"):
            v = lens.get(k) or ""
            assert v.strip(), f"lens {lid!r} has an empty {k}"
            assert "—" not in v and "–" not in v, f"lens {lid!r} {k} contains an em/en dash"
        for f in lens["frameworks"]:
            assert f in fw_rank, f"lens {lid!r} names unknown framework {f!r}"
        for f, dom in lens["domains"]:
            assert any(r["framework"] == f and r["control_domain"] == dom for r in rows), (
                f"lens {lid!r} names domain ({f!r}, {dom!r}), which has no rows")
        whole = lambda r: (r["framework"] in lens["frameworks"]
                           or (r["framework"], r["control_domain"]) in set(map(tuple, lens["domains"])))
        listed = lens["rows"]
        assert len(listed) == len(set(listed)), f"lens {lid!r} lists a row twice"
        for rid in list(listed) + list(lens["excluded"]):
            assert rid in by_id, f"lens {lid!r} names row {rid!r}, which does not exist"
            assert not whole(by_id[rid]), (
                f"lens {lid!r} names row {rid!r} individually, but its framework or domain is already "
                "included whole")
        both = set(listed) & set(lens["excluded"])
        assert not both, f"lens {lid!r} both includes and excludes {sorted(both)}"
        for rid, why in lens["excluded"].items():
            assert (why or "").strip(), f"lens {lid!r} excludes {rid!r} without a reason"
        if lens.get("term"):
            pat = re.compile(lens["term"])
            matched = {r["id"] for r in rows if not whole(r) and pat.search(_text(r))}
            unplaced = sorted(matched - set(listed) - set(lens["excluded"]))
            assert not unplaced, (
                f"lens {lid!r}: row(s) {unplaced} match the lens term but are neither in the lens nor "
                "excluded with a reason; add each to rows or to excluded in build/lenses.py")
            stale = sorted(set(listed) - matched)
            assert not stale, (
                f"lens {lid!r}: listed row(s) {stale} no longer match the lens term; remove them, "
                "or move them to excluded with a reason")
        member = set(listed)
        ordered = [r["id"] for r in sorted(
            (r for r in rows if whole(r) or r["id"] in member),
            key=lambda r: fw_rank[r["framework"]])]   # sorted() is stable: authored order within a framework
        out.append({"id": lid, "name": lens["name"], "note": lens["note"], "rule": lens["rule"],
                    "frameworks": list(lens["frameworks"]),
                    "domains": [list(d) for d in lens["domains"]],
                    "excluded": dict(lens["excluded"]),
                    "row_ids": ordered})
    return out
