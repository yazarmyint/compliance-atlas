# Changelog

All notable changes to Compliance Atlas — the dataset (`compliance-atlas.json`), the rendered artifact
(`compliance-atlas.html`), and the licensing and provenance position around them.

## Versioning policy

| Bump | Means |
|---|---|
| **MAJOR** | A data-model change, or a change to what the atlas is scoped to cover. Consumers of `compliance-atlas.json` may need to change their code; readers may find rows organized differently. |
| **MINOR** | A framework, product, industry lens, or reader-facing feature added. Existing rows keep their shape and their meaning. |
| **PATCH** | Row corrections and re-verifications. Claims may change; nothing structural does. |

**Rows added to a framework already shipped are MINOR** (owner ruling, 2026-11-27, AUDIT-FINDINGS §41). They
make readable a part of the framework that readers could not see before, which is a reader-facing addition, not a
correction. Corrections to existing rows stay PATCH.

**Machinery-only changes are PATCH.** Build code, tooling, documentation, and process — where no
reader gains anything, no claim moves, and the shape of `compliance-atlas.json` does not change — sort
PATCH, because the version number speaks to readers and consumers and to them nothing happened. All
three conditions must hold: a change that alters the dataset's shape is sorted by that change, not by
who it was for. This is why 2.10.0 was a MINOR — it added `meta.maintenance` to the published dataset,
which is consumer-visible — while the runbook that shipped alongside it would have been a PATCH on its
own.

**A change that never touches the built artifact takes no version bump at all — not even PATCH.** Editing
documentation that ships outside `compliance-atlas.json` (this changelog, `FRAMEWORK-SELECTION.md`, the
maintenance runbook, the READMEs) leaves the artifact byte-identical, so there is nothing to version: the
version number identifies the artifact, and a bump whose only effect would be to rewrite `meta.version`
would tell every consumer the artifact moved when it did not. The converse is the harder half, and it is
absolute: anything that *does* change the published bytes takes a bump, machinery included, down to PATCH —
because one version must identify exactly one artifact, and two different `compliance-atlas.json` files may
never both claim the same number. That is why the two `meta.maintenance` triggers added in 3.1.2 are a
PATCH, not a free ride, even though they are pure backlog bookkeeping.

**Where a bump is argued from consequence, that argument is scoped to `meta.*`.** 2.10.1 removed a
published key, `meta.generated`, and was sorted PATCH on the grounds that no realistic consumer was
relying on it. That reasoning is admissible **only for the shape of the `meta.*` namespace**, whose
keys describe the artifact rather than form part of it. Any shape change to **rows, to claims, or to
the dataset model is MAJOR unconditionally** — no argument about how few consumers exist, how recently
a field shipped, or how little the field mattered is admitted there. 2.10.1 is not a precedent for
removing a row-level field, and may not be cited as one.

Two things this deliberately does **not** track. A rebuild that changes no content does not move the version —
the footer's "built" timestamp moves instead, which is why the two are shown separately. And the per-row
`last_verified` dates, not the version, are the authoritative currency signal for any individual claim.

**Entries before 2.9.0 are backfilled** from the project's own audit record (`AUDIT-FINDINGS.md`), which was
kept from the first release. They are reconstructions of milestones that were never published under a version
number, dated to when the work actually landed; the policy above was applied to them retroactively. Nothing
before 2.9.0 was ever public.

---

## 3.9.0 — 2026-11-29

Two reader features: CSV export with a shareable coverage filter, and an AI lens across frameworks (Session 27,
REVIEW-2026-11 findings C-03 and E-02).

**For readers.**

- **Download CSV.** Framework, solution, matrix-cell, search, and lens views have a Download CSV button. The file
  holds exactly the rows on screen, after every filter, in the order shown, with 24 columns: the row's framework,
  control, product and solution, coverage and confidence, license band and requirement, the support and capability
  text, dependencies, the government-cloud note, both evidence examples, sources, verification status and date,
  and a link back to the row on the hosted atlas. The solution view adds whether each row is primary or
  contributing. The file name records the view and its filters, for example
  `compliance-atlas-framework-iso-27001-2022-partial-support-e5-v3.9.0.csv`. It opens correctly in Excel, and
  works from the offline copy too.
- **The coverage filter is in the link.** Pressing Direct Support on a framework page now writes `?cov=` to the
  URL, so a filtered view can be shared or bookmarked, alongside the license-tier filter that was already there.
- **AI governance lens.** A new page, reached from a card under the industry lenses on the landing page, gathers
  the 55 rows where the stack meets AI governance: ISO/IEC 42001 and NIST AI RMF in full, SSPA DPR Section K,
  and seven rows from CSF 2.0, ISO/IEC 27001, the SSPA DPR, and GDPR whose mapping names an AI capability. The page
  states its inclusion rule.

**For consumers of `compliance-atlas.json`.** `meta.lenses` is new: a list of lenses, each with `id`, `name`,
`note`, `rule`, the `frameworks` and `domains` included whole, `excluded` (row id to reason, empty today), and
`row_ids` in the order the lens page shows them. `meta.version` and `meta.brand.atlas_version` are 3.9.0. No row
changed in any field, and no row gained a field.

**Build.** `build/lenses.py` validates the lens on every build. A row outside the two AI frameworks and Section K
whose control intent, capability, or support text names AI, Copilot, or generative AI must be in the lens or
excluded with a reason, or the build fails; a listed row that stops matching fails too. Five new guard tests cover
it (41 in all). The accessibility gate gains the lens page and a framework page filtered by `cov` (26 routes).

**Why MINOR.** Reader-facing features and a new `meta` key; no row changed. Detail in AUDIT-FINDINGS §45.

## 3.8.0 — 2026-11-29

NIST AI RMF 1.0, the thirteenth framework (Session 26, REVIEW-2026-11 finding B-03).

**For readers.**

- **NIST AI RMF 1.0 (NIST AI 100-1): 23 rows.** The US framework organizations cite as their AI risk baseline,
  mapped by Core subcategory. No row is Direct: 17 Partial, 2 Evidence, and 4 boundary rows, one per function.
  - **Purview (7):** Data Security Posture Management's AI inventory (GOVERN 1.6) and data risk assessments for
    AI privacy risk (MEASURE 2.10); Communication Compliance over AI responses (MEASURE 2.4); Insider Risk
    Management's Risky AI usage policy (MEASURE 3.1); DLP for Copilot and Endpoint DLP to generative AI sites as
    the control on third-party AI (MANAGE 3.1); Audit of AI interactions for post-deployment monitoring
    (MANAGE 4.1); and the Compliance Manager AI templates for AI legal requirements (GOVERN 1.1).
  - **Defender for Cloud (4):** the AI bill of materials as inventory (GOVERN 1.6), AI threat protection
    (MEASURE 2.4), AI security recommendations and attack paths (MEASURE 2.7), and monitoring of models and AI
    libraries (MANAGE 3.2), with AI model scanning marked as preview.
  - **Defender XDR (4):** Defender for Cloud Apps for discovering generative AI apps (GOVERN 1.6), their risk
    scores (GOVERN 6.1), blocking an AI app across managed devices (MANAGE 2.4), and AI-related incidents
    (MANAGE 4.3).
  - **Sentinel (2):** correlating AI alerts and audit records (MEASURE 2.4) and keeping AI logs as long as the
    monitoring plan needs (MANAGE 4.1).
  - **Entra (2):** Microsoft Entra Agent ID as the agent inventory (GOVERN 1.6) and Conditional Access for agents
    to cut an agent off (MANAGE 2.4).
  - **Four boundary rows:** most of GOVERN, all of MAP, the evaluation and validation part of MEASURE, and the
    risk-treatment decisions in MANAGE.
- The **US federal** and **SaaS & technology** lenses include the NIST AI RMF.
- NIST has announced a revision of AI RMF 1.0, with no draft published on 2026-11-29. The framework card says so.

**For consumers of `compliance-atlas.json`.** 23 rows added (426 in all), all in the new framework
`nist-ai-rmf`, dated 2026-11-29. `frameworks` gains `nist-ai-rmf`; `industries.federal` and `industries.saas`
gain it in `frameworks` and one sentence each in `note_detail`. `meta.maintenance` gains `TRG-AI-RMF-REVISION`
(framework, 90 days), and `TRG-AI-LICENSING` now names two of the new rows. `meta.verified_range` ends on
2026-11-29. No existing row changed in any field.

**Sources.** `reference/` gains NIST AI 100-1 as PDF and text (public domain), the source the subcategory ids
were checked against.

**Why MINOR.** A framework added. Detail in AUDIT-FINDINGS §44.

## 3.7.0 — 2026-11-27

ISO/IEC 42001:2023, the twelfth framework (Session 25, REVIEW-2026-11 finding B-02).

**For readers.**

- **ISO/IEC 42001:2023 (AI management system), Annex A: 18 rows.** The standard organizations certify an AI
  management system against. The mapping is honest rather than full: 1 Direct, 11 Partial, 3 Evidence, and 3
  boundary rows.
  - **Purview (7):** Audit records AI interactions, the one Direct row (A.6.2.8, event logs); Data Security
    Posture Management's AI observability inventory (A.4.2); sensitivity labels honored by Copilot (A.7.2);
    DLP for Copilot and Endpoint DLP to generative AI sites, Communication Compliance over AI interactions, and
    Insider Risk Management's Risky AI usage policy for responsible use (A.9.2); and Compliance Manager's
    42001 template as evidence for the AI policy (A.2.2).
  - **Defender XDR (3):** Defender for Cloud Apps for sanctioning or blocking generative AI apps (A.9.4), their
    risk scores in the supplier review (A.10.3), and Copilot threat detections as the input to incident
    communication (A.8.4).
  - **Defender for Cloud (2):** the AI bill of materials (A.4.4, A.4.5) and AI threat protection for
    operational monitoring (A.6.2.6).
  - **Sentinel (2):** correlating AI alerts and AI audit records (A.6.2.6) and keeping AI logs as long as
    the organization decides (A.6.2.8).
  - **Entra (1):** agent identities in Microsoft Entra Agent ID, with Conditional Access for agents, as the
    record of what each agent can reach (A.4.2).
  - **Three boundary rows** for roles and concern reporting (A.3), impact assessment (A.5), and data
    acquisition, quality, provenance, and preparation (A.7.3 to A.7.6).
- The **SaaS & technology** lens includes ISO/IEC 42001.
- New licensing statements, each re-read on the day: **DLP for Microsoft Copilot** (prompt protection for
  every Copilot user; restricting files and emails needs E5-class plans) and **Conditional Access for agents**
  (Microsoft 365 E7, or Agent 365 with Entra ID P1 or Microsoft 365 E3).

**For consumers of `compliance-atlas.json`.** 18 rows added (403 in all), all in the new framework
`iso-42001`, dated 2026-11-27. `frameworks` gains `iso-42001`; `industries.saas` gains it in `frameworks` and
one sentence in `note_detail`. `meta.maintenance` gains `TRG-ISO42001-VERSION` (framework) and
`TRG-AI-LICENSING` (licensing, 90 days). No existing row changed in any field.

**Machinery.** The URL checker records hand checks per page for a host that serves more than one cited page,
so the ISO 27001 page's hand check no longer vouches for the ISO 42001 page. A cited page on such a host with
no record of its own is reported as never checked.

**Why MINOR.** A framework added. Detail in AUDIT-FINDINGS §43.

## 3.6.0 — 2026-11-27

DPR Section K: AI Systems (Session 24, REVIEW-2026-11 finding B-01). The first AI rows in the atlas.

**For readers.**

- **Microsoft SSPA DPR now maps Section K (AI Systems, #51 to #63)**, which applies only to suppliers whose
  service to Microsoft involves AI Systems. Until now the section was listed as a deliberate exclusion, a
  call that was right when the DPR was mapped to Purview alone. Seven rows, none of them Direct:
  - **Defender for Cloud (5):** AI threat protection as the detection input to the AI incident plan (#53)
    and as evidence for the jailbreak and poisoning mitigations a supplier must disclose (#60); AI
    security posture for the security part of the risk assessment (#57) and for keeping third-party AI
    libraries current (#62); continuous monitoring of AI workloads (#59).
  - **Purview Audit (1):** a record of AI interactions for misuse investigations (#58), rated low because
    the requirement is mostly about transparency and explainability.
  - **One boundary row** for the contractual, disclosure, and accountability duties (#51, #52, #54 to
    #56, #61, #63).
- **Microsoft Agent 365 and Microsoft Foundry appear as reference-only products** on AI rows, the way
  Microsoft Priva does on privacy rows: named where they matter, with no rows of their own. Agent 365
  because Microsoft now licenses agent-level security through it (Defender for Cloud's agent posture
  moved to it on July 1, 2026); Foundry because it is where custom AI applications are built.
- **Correction:** the Azure Government note on 18 Defender for Cloud rows said Defender for AI Services
  and Defender for Azure Cosmos DB were unavailable there. Both are now GA in Azure Government.
- The Microsoft supplier lens no longer says identity and supplier AI systems are unmapped; it names
  the rows that carry them.

**For consumers of `compliance-atlas.json`.** 7 rows added (385 in all), all in `sspa-dpr`, dated
2026-11-27. `related_products` gains `agent-365` and `foundry`. Changed: `cloud_availability_note` on 18
rows, `frameworks[sspa-dpr].notes`, the `ms-supplier` industry notes, and `meta.maintenance` (one new
watch trigger, `TRG-EU-AI-ACT`, for 2027-06-01). No existing row changed in any other field.
`last_verified` is now moved forward only by a re-verification pass, so a row authored after a pass keeps
its own date; no existing date moved.

**Why MINOR.** Rows added to a framework already shipped, under the rule set on 2026-11-27 (see the
versioning policy above). Detail in AUDIT-FINDINGS §42.

## 3.5.0 — 2026-11-26

Reader fixes (Session 21, REVIEW-2026-11 findings C-01, C-04, C-05, C-07, and E-03, plus the card
accessibility fix deferred from Session 20).

**For readers.**

- **The landing page and the about page now say when the next full re-verification pass is due**
  (2027-05-14), beside the date of the last one. The date is the promise as made, never computed from
  your clock, so if it is in the past when you read it, the atlas is overdue and the per-row dates
  matter more than usual.
- **Search treats short terms as whole words.** A term of three characters or fewer ("AI", "MFA",
  "E5") must match a whole word, so "AI" no longer matches "maintain" and "detail": it returns 26 rows
  instead of 348. Longer terms and anything with punctuation in it (control refs such as `A.8.12`,
  row ids) still match partially. Results for a short term say so in one line.
- **The glossary has 12 more entries** (AMA, CEF, CMDB, EASM, FIDO2, FIPS, KQL, M365, NDR, NRT, PAN,
  SIS), the acronyms met most often in row text without one. 59 in all.
- **Framework version strings on cards keep their own casing** instead of spaced capitals, which made
  the longer ones (NIST 800-171 / CMMC) hard to read.
- **Cards meet WCAG 2.5.3 (Label in Name).** The link is now the card's heading, with its click area
  stretched over the card: the whole card still clicks, keyboard users still get one stop per card,
  and the focus ring still outlines the card. What a screen reader announces and what a speech-input
  user says are now the same text.
- **Prose.** Em dashes are gone from the about page and the explanatory strings around the rows, and
  four sentences that commented on the atlas's own honesty now say the plain thing instead. No row's
  text changed.

**For consumers of `compliance-atlas.json`.** One key added: `meta.reverification_schedule`
(`last_pass`, derived from the re-verification ledger; `next_due`, hand-set). `meta.glossary` gains
12 terms. Eight strings changed: `meta.reverification_policy`, `meta.license_band_partial`,
`meta.license_band_scope`, `meta.license_bands.na`, `meta.absent_industries[0].reason`, the `legal`
and `insurance` industry `note_detail`, and `products.purview.notes`. No row changed in any field.

**Why MINOR.** A reader-facing feature (the next-pass date) and a new published `meta` key, sorted the
way 2.10.0 sorted `meta.maintenance`. The review had planned a PATCH; the owner ruled MINOR on
2026-11-26. Detail in AUDIT-FINDINGS §39.

## 3.4.3 — 2026-11-14

Re-verification pass 3 (Session 19). The first full pass since publication: every licensing claim was
re-read against Microsoft's own live source on 2026-11-14, two open findings were closed, and the
maintenance machinery gained two clocks it was missing.

**For readers.** 369 of 378 rows now carry a last-verified date of 2026-11-14. Four licensing statements
changed, touching 38 rows:

- **Defender for Office 365 Plan 1** is listed as included in Microsoft 365 E3 and Office 365 E3 without
  the earlier "rollout in progress" qualifier. The G3 half of that claim is gone, because neither service
  description names it. One row's "partial" tier badge clears as a result.
- **Entra ID Protection**: the plans that include Entra ID P2 now also name the two frontline (FLW) suites.
- **Automatic sensitivity labeling**: the plan list follows the service description's current row.
- **DLP for Teams**: the Office 365 E5/A5/G5 path is removed. The service description still shows that
  column for the feature but no longer marks it included, and the row text says so.

Two ratings changed. The Defender for Cloud row on the HIPAA risk-analysis requirement keeps Partial
Support and drops from High to Medium confidence, and its wording now says what the product does there
(it performs a risk assessment over cloud resources) instead of "feeds". The Information Protection row
on NIST 800-53 AC-3 rises from Low to Medium confidence, matching the same contribution on ISO A.8.3 and
SOC 2 CC6.1. Three Intune rows cite a source at its new address.

One row was **not** re-verified and says so by keeping its July date: the Information Barriers row, whose
licensing could not be confirmed from any page fetched.

**For consumers of `compliance-atlas.json`.** No row key added or removed. Changed row fields:
`last_verified` (369 rows), `license_requirement` (38), `sources` (3), `confidence` (2),
`how_it_supports` (2), `license_band_partial` (1). Under `meta.maintenance`: two expired watch triggers
removed, eight framework triggers added, an optional `framework` key on framework-type triggers, and a
new `sovereign` staleness class covering the government-cloud note constants.

**Why PATCH.** Row corrections and re-verifications, plus machinery that changes the published bytes.
Claims moved; nothing structural did. Per-constant results and every before/after are in AUDIT-FINDINGS §37.

## 3.4.2 — 2026-11-14

CMMC Phase 2 correction (Session 18, REVIEW-2026-11 finding A-01). The atlas said that third-party (C3PAO)
Level 2 certification begins in new contracts on Nov 10, 2026. That requirement was suspended on
July 13, 2026 pending a program review, and no restart date has been announced.

**For readers.** The NIST 800-171 / CMMC framework header, the Defense industrial base lens notes, and the
external-dependency line on the security-assessment row (3.12.1, 3.12.3) now state the suspension. Phase 1
self-assessment requirements remain in place, and the lens says so. The mappings themselves are unchanged:
they rest on NIST SP 800-171 Rev 2, which the suspension does not touch.

**For consumers of `compliance-atlas.json`.** Four strings changed: `frameworks[nist-800-171].version`, the
DIB industry `note_detail`, and `external_dependencies` / `legacy_dependencies` on row `171-3-12-1-3`. The
`TRG-CMMC-PHASE2` maintenance trigger was retitled and re-dated. No row key added or removed, and no
coverage, confidence, licensing, source, or last-verified value moved on any row.

**Why PATCH.** A claim was corrected and nothing structural moved. This entry also records a miss: the date
was already superseded when the atlas was first published on 2026-07-20, because the trigger's 2026-07-16
check did not catch a suspension announced three days earlier. Full record in AUDIT-FINDINGS §36.

## 3.4.1 — 2026-07-22

Priva reference-only treatment (PR-031, Session 17). Microsoft Priva is named on eleven privacy-row mentions
as a contributing product and has no page of its own, by design. The atlas now says so where a reader meets
it, and says why in About.

**For readers.** Every expanded row's **Related Microsoft products** block now opens with a short muted line
— *"Related-product mentions are pointers to adjacent products, not banded or audited claims"* — the same
wording the license-tier scope note already carries, so the two surfaces state one policy. And the About
page's *"Some products appear only as references"* passage is rewritten: it now says what Microsoft Priva is,
that the atlas treats it as reference-only on purpose rather than as an unfinished edge, and why — the
product roadmap closed at six mapped products and Priva sits outside it, so where a privacy control needs it
the atlas points to it rather than authoring a seventh product. No row moved; the eleven mentions are
unchanged.

**For consumers of `compliance-atlas.json`.** Nothing. Both additions live in the page template; the dataset
is byte-identical to 3.4.0 apart from `meta.version` / `meta.brand.atlas_version`, this bump itself. No row,
no `meta` key, no protected field changed.

**Why PATCH.** The change clarifies existing presentation and adds no reader capability — no route, filter,
card, or toggle. That is the line between this and 3.1.0, which was a MINOR because it *added* features (a
social card, an error-report path): the policy sorts by what a reader gains, and a reader here gains a
clarification, not a feature, while nothing structural moves. The built HTML bytes changed, so it still takes
a bump (§31). Full reasoning in AUDIT-FINDINGS §35.

## 3.4.0 — 2026-07-22

Stacked-control tier rationales (PR-013, Session 16). On the framework view, one control can carry several
product cards, and where their coverage badges differ the order can read as an inconsistency before the row
prose resolves it — the clearest case being CSF `PR.PS-04`, where the product that *generates* the log
records (Purview, Partial) sits below the one that makes them available (Sentinel, Direct). A new
group-level line now states, for the 22 stacks where that misreading risk is real, why the tiers
legitimately differ.

**For readers.** Above the stacked cards on a control whose products rate differently, a short **"Why the
tiers differ"** line explains the split in terms of role and scope — which product runs the namesake
activity, which covers a slice, which reaches a different part of the estate. It appears only where a
reader could reasonably misread the badges; stacks whose spread is self-explanatory (the primary product
rates highest) are left unannotated. The lines make no new coverage or licensing claim: they restate what
the rows already say, and licensing stays with the tier legend.

**For consumers of `compliance-atlas.json`.** The dataset gains one key, `meta.stack_rationales` (a
`framework → control_ref → rationale` map, 22 entries), and is otherwise byte-identical to 3.3.0 apart from
`meta.version` and `meta.brand.atlas_version`. No row moved — every row is byte-identical, including every
coverage, confidence, licensing, source, and last-verified field. The lines live in one place
(`build/stack_rationales.py`), and a build guard fails if any key is not a live coverage-tier spread, so the
prose cannot drift from the data it explains.

**Why MINOR.** A reader-facing feature was added and existing rows kept their shape and meaning — the exact
shape of 3.3.0's `meta.glossary` and 2.10.0's `meta.maintenance`: a new consumer-visible key under `meta`,
additive, no data-model or scope change, so no consumer must change code. Not PATCH — readers gain a
capability, not a correction; no protected field moved. Full record in AUDIT-FINDINGS §34.

## 3.3.0 — 2026-07-22

Reader glossary (PR-011, Session 15). The atlas assumes fluency in two vocabularies at once — compliance
frameworks and the Microsoft security stack — and a reader who knows one half hits an acronym wall in the
other. A new **Glossary** defines the 47 acronyms and initialisms that recur across the rows, in plain
language, reachable from the footer and cross-linked from About.

**For readers.** `#/glossary` lists every recurring acronym (DLP, XDR, CSPM, MDCA, ROPA, CDE, C3PAO, GCC
High …) with a one- or two-sentence definition written for whichever half of the material you don't
already know. Definitions describe the term and never make a coverage or licensing claim — those stay on
the rows. A restrained first-use `<abbr>` pass in the About page expands the framework short-forms and a
handful of capability acronyms on hover; row and list prose are deliberately left unmarked, because
"first use" is meaningless once a filter reorders the page.

**For consumers of `compliance-atlas.json`.** The dataset gains one key, `meta.glossary` (a
`term → definition` map), and is otherwise byte-identical to 3.2.0 apart from `meta.version` and
`meta.brand.atlas_version`. No row key added or removed, no schema or scope change. The definitions live
in one place (`build/glossary.py`), so the rendered page and the JSON cannot drift.

**Why MINOR.** A reader-facing feature was added and existing rows kept their shape and meaning. This is
the exact shape of 2.10.0, which added `meta.maintenance`: a new consumer-visible key under `meta`,
additive, no data-model or scope change, so no consumer must change code. Not PATCH — readers gain a
capability, not a correction. Full record in AUDIT-FINDINGS §33.

## 3.2.0 — 2026-07-21

Row deep links (PR-004, Session 14). Any single mapping row is now citable on its own. `#/row/<id>`
resolves to a dedicated view of that row, rendered expanded, with a breadcrumb and product chip so the
reader can see which framework, control, and product it is and reach the surrounding framework in one
click. Every row's expanded footer gains a **Copy link** button.

**For readers.** Paste `#/row/<id>` and you land on that one row, the same way regardless of any filter
active when the link was made. A copy button on each row hands you the public link to it. An unknown id
shows a not-found state that names the id and points back to the framework index, rather than a blank
page. The copied link is always the hosted `compliance-atlas.html` address, even when you are reading a
downloaded `file://` copy, because a local path was never shareable and the row id is the same in both.

**For consumers of `compliance-atlas.json`.** Nothing changes but the version. The dataset is
byte-identical to 3.1.2 apart from `meta.version` and `meta.brand.atlas_version`: no row key added or
removed, no schema or scope change. Row ids, always present, are now also **permanent public
identifiers** — a published id is never renamed or reused, so a link minted today keeps resolving. A new
committed inventory, `reference/row-ids.txt`, and a build check enforce that; both live in the repo, not
the dataset.

**Why MINOR.** A reader-facing feature was added and existing rows kept their shape and meaning, which is
the MINOR band. It is not MAJOR: no data-model or scope change, and the id inventory and its build guard
are machinery, not part of the dataset. It is not PATCH: readers gain a capability, not a correction. The
feature's bytes live in `compliance-atlas.html`, which moved, so a bump is required. Full record in
AUDIT-FINDINGS §32.

## 3.1.2 — 2026-07-21

Framework-backlog decisions (Session 13). CJIS Security Policy v6.0 was evaluated and **deferred** —
not declined, not mapped — and two dated maintenance triggers were added to record the conditions under
which it is reconsidered. The rest of the session is docs-only decision records that do not touch the
artifact.

**For consumers of `compliance-atlas.json`.** `meta.maintenance.triggers` gains two entries:
`TRG-CJIS-DEMAND` (a demand-criterion check, next review 2026-08-20) and `TRG-CJIS-V6-REVISIT` (CJIS v6.0
P2-P4 controls fully auditable, next review 2027-10-01). No row, no claim, and no other `meta` value moved.

**For readers.** Nothing visible changes: the maintenance table is maintainer metadata carried in the
dataset, not rendered in the page.

**Recorded elsewhere.** The full evaluation (both drafted entries, the demand thresholds, and the
no-page-instrumentation ruling), the SEC 17a-4/FINRA re-ranking, and the NIS2 / DORA / ISO 27701:2025
rejection rationales are in `FRAMEWORK-SELECTION.md` and AUDIT-FINDINGS §31; the framework backlog in
`docs/MAINTENANCE.md` is re-ranked to match.

**Why PATCH.** The two triggers change the published bytes of `compliance-atlas.json`, so the
machinery-only rule applies: machinery that alters the artifact is a PATCH. The version must uniquely
identify one artifact — two different JSON files may never both claim 3.1.1 — so bookkeeping that changes
the bytes still bumps. The docs-only records that shipped alongside touch no artifact and take no bump,
per the clarifying line added to the versioning policy this session.

## 3.1.1 — 2026-07-21

Spelling unification. A manual edit had left the British spelling of "license" mixed in with the
American spelling the atlas uses everywhere else, and the mix had become reader-visible — most
obviously in the license-tier legend, where a boundary row's definition carried the British form.
Every occurrence in shipped text is now American "license" (noun and verb).

**For readers.** The four license-tier legend/definition strings read "license" consistently. Nothing
else visible changes.

**For consumers of `compliance-atlas.json`.** Four `meta.license_band*` definition strings change by a
single letter each; the four values are otherwise byte-identical. No row, no claim, no
`license_requirement`, no source, and no `last_verified` moved — spelling is not verification, so live
source re-verification was waived (drift ledger and the three-way protected-field check in
AUDIT-FINDINGS §30).

**Guardrail.** A build-failing spelling lint (`BANNED_SPELLINGS`) now scans the outputs and shippable
docs on every build, so the British spelling cannot creep back in — including into this changelog,
which is why the before-form is recorded only in the §30 ledger (a dated record the lint excludes).

**Why PATCH.** Corrections, not features: no claim moved, no row shape changed, and the §27.4
row-shape-is-MAJOR fence does not apply (nothing at row level was touched). Squarely a PATCH.

## 3.1.0 — 2026-07-20

Reader-facing polish: a legend that fits again, an invitation to report errors, and a social card
for shared links. No row changed — `compliance-atlas.json` is byte-identical to 3.0.0 apart from the
version field itself.

**For readers.**

- **The "How to read a mapping" legend is compact again (PR-059).** Its four taxonomies had spilled
  onto two rows with the License tier column running more than twice the height of its neighbours;
  the legend now lays out in balanced columns whose width drives the column count, and the long
  commercial-licensing scope note moved into a collapsed **"scope & limitations"** disclosure beneath
  it. The taxonomy definitions themselves stay visible by default, and the commercial-only caveat
  stays in the always-visible summary. The legend block is 30–47% shorter at desktop widths.
- **A way to say something's wrong.** The footer now carries *"Spotted an error? Open an issue,"*
  and the about page's existing corrections invitation is unchanged. Corrections are recorded.
- **A social card.** Sharing an atlas link now previews a card with the atlas name and subtitle in
  the site's own visual language, instead of a bare URL.

**For consumers of `compliance-atlas.json`.** Nothing. The dataset is unchanged; the additions are
in the page template, the docs, and a committed image asset. The only JSON movement is
`meta.version` / `meta.brand.atlas_version`, this bump itself.

**Why MINOR.** The policy sorts a bump by what a reader gains, and a reader gains a link-preview card
and a clearer error-report path — "reader-facing feature added," the MINOR trigger. Existing rows
keep their shape and meaning (not MAJOR), and nothing here is a row correction (PATCH would undersell
it). The counter-argument — that every prior MINOR coincided with a *dataset* addition and this one
leaves the JSON byte-identical — was weighed and set aside: the policy says *reader*, not *JSON
consumer*. Full reasoning in AUDIT-FINDINGS §29.5.

## 3.0.0 — 2026-07-20

The license-tier lens (PR-015). Both stated user stories end "…and at what license tier?", and
until now the artifact could not answer it: the entitlement string was on every row but reachable
only by expanding rows one at a time.

**For readers.** Every row now carries a coarse **license tier band** — `E3`, `E5`, `Add-on`,
`Consumption`, or `n/a` — shown as a chip in the row summary and explained in the row's license
block. The framework view gains a **tier filter**, so you can ask "what does ISO 27001 look like
if I only own E3?" and get an answer. Rows where the band is the *floor* rather than the whole
story carry a **partial** badge meaning "reduced capability at this tier — read the license
requirement". That badge is not decoration: **114 of the 175 E3-band rows carry it**, so "E3"
alone would systematically over-promise without it.

The band never replaces the verbatim license string, which stays rendered in full on every row.
It is a coarse signpost derived from that string, and where the two seem to disagree the string
is the authority.

Two limits stated wherever the feature is explained: bands describe **commercial** Microsoft 365
licensing only (no G3/G5, F-series, or Business Premium dimension — government licensing stays in
the per-row cloud availability notes), and **consumption-priced products have no seat tier at
all**. Sentinel and Defender for Cloud are metered per GB and per resource and do not care which
seat SKU you hold, so they sit on their own axis: a separate include/exclude toggle, defaulting to
include, rather than a fifth tier. Related-product "(if licensed)" mentions are pointers, not
banded claims.

**For consumers of `compliance-atlas.json`.** Two new row keys, both **additive** — no existing
key changed, moved, or was removed:

- `license_band` — one of `e3` | `e5` | `addon` | `consumption` | `na`
- `license_band_partial` — boolean

Plus `meta.license_bands`, `meta.license_band_partial`, and `meta.license_band_scope` carrying the
reader-facing definitions. Existing code that ignores unknown keys needs no change.

**Why MAJOR rather than MINOR,** given the change is additive and breaks nothing: the policy above
defines MAJOR as *a data-model change*, not as a breaking change, and defines MINOR as *existing
rows keep their shape* — which they do not here. AUDIT-FINDINGS §27.4 additionally rules that any
shape change to rows is MAJOR unconditionally, with no consumer-population argument admitted. The
argument that additive changes are harmless is exactly the class of reasoning that scoping was
written to exclude. Sorted MAJOR on the policy as written; amending the policy to sort additive
row changes as MINOR is a separate discussion to have on its own merits, not while holding a
change that would benefit from it.

- **Added** `build/license_bands.py`: the 49-entry mapping from licensing constant to band, the
  floor-determination rules F1–F7, and the two-entry row-override table. The mapping is keyed on
  the **constant coordinate**, not on the 110 distinct prose strings those constants compose into
  and not on substring heuristics over prose — so it is a reviewed table, not a pile of guesses.
- **Added** four build guards, all hard failures: a licensing constant with no band (G1), a row
  whose license string matches no constant and is not the `n/a` literal (G2), a band that
  disagrees with `licensing_model` about consumption or boundary status (G3), and a tier claim
  written into row prose where the mapping cannot see it (G4). There is no silent default band.
- **Added** URL state for the tier filter and consumption toggle: `#/framework/<id>?tier=e3`,
  `?meter=exclude`. A filtered view is now linkable. The complete key registry — including `cov`
  and PR-004's `#/row/<id>`, both reserved and deliberately unimplemented — is in
  `docs/AUTHORING.md` so PR-004 inherits the scheme instead of retrofitting it.
- **Unchanged:** `license_requirement` and `licensing_model` were read and not written. No claim
  moved, no coverage or confidence rating changed, and no `last_verified` date moved.

## 2.10.1 — 2026-07-20

Build integrity. Nothing a reader sees changes; nothing in any row changes.

- **Removed** `meta.generated` from `compliance-atlas.json`. The dataset now contains nothing
  time-derived, so a rebuild that changes no content leaves it byte-identical — which turns
  `git diff compliance-atlas.json` into a strict drift check instead of one that tolerated a
  one-line floor. The footer's **built** timestamp is unaffected as a feature: `build_html.py`
  stamps it into the page at generation time, in the same format, rendering the same line.
- **Changed** `compliance-atlas.html` accordingly: it now carries the moving timestamp on its own and
  diffs on every rebuild. That is deliberate. The dataset is the artifact held byte-stable; the
  timestamp is a property of the page.
- **Fixed** a build defect that could produce a confidently wrong artifact. Python validates cached
  bytecode on `(mtime, size)`, so a same-length edit — a date or a SKU string changed in place,
  rebuilt in the same second — could leave the build importing stale code and regenerating the
  dataset from the old values, silently and with exit 0. The build entry points now clear
  `build/__pycache__` before importing anything. This replaces a manual step in the maintenance
  runbook, which only worked as far as it was remembered.
- **Note on the version bump.** Machinery only, so PATCH under the policy above — with one argument
  against it recorded rather than buried: removing `meta.generated` removes a *published* key, and
  the MAJOR row covers changes where consumers of the JSON may need to change their code. The key was
  a build timestamp carrying no claim, it was public for two weeks, and a 3.0.0 on an atlas whose
  content did not move would misinform every reader about what happened. Sorted PATCH on that
  reasoning; the full argument both ways is in AUDIT-FINDINGS §27.4.

---

## 2.10.0 — 2026-07-20

Maintenance machinery. Nothing a reader sees changes; nothing in any row changes.

- **Added** a structured maintenance-trigger table to the dataset at `meta.maintenance`, replacing the
  prose list that had grown to twenty undated bullets in `docs/MAINTENANCE.md`. Each trigger carries a
  type, a cadence, a next-review date, the constants and rows it affects, and the date it was last
  executed. Triggers are now defined in exactly one place.
- **Added** build-time staleness warnings. `python build/assemble.py` reports triggers past their
  review date and licensing constants past their volatility-class cadence, and flags retired product
  names appearing without their "(formerly …)" gloss. Warnings go to stderr and are advisory — the
  build still succeeds, so an unrelated fix can ship while claims are aging.
- **Added** the re-verification runbook to `docs/MAINTENANCE.md`: how a recurring pass is scoped,
  sourced, recorded, and gated. The project's recurring process had never been written down.
- **Note on the version bump.** This is additive and structural: the JSON gained a key under `meta`,
  and the row data model is untouched. The policy below sorts MINOR by what a reader gains and PATCH
  by what a claim gains, and this is neither — it is maintainer machinery. It is filed as MINOR
  because the discriminator that actually separates the bands is compatibility: MAJOR is reserved for
  changes where consumers of `compliance-atlas.json` may need to change their code, and nobody needs
  to change code for an added key.
- No coverage level, confidence level, cited source, or `last_verified` date was touched, and the row
  count is unchanged at 378.

## 2.9.1 — 2026-07-20

- **Fixed** inconsistent spelling: the atlas mixed British and American English, sometimes within a
  single view. Rendered text is now American English throughout — 53 strings across 27 rows, plus the
  README, changelog, license documents and authoring docs. The most visible cases were
  `organisational`, `pseudonymisation`, `minimisation`, `labelled` and `fulfilment`.
- **Note on the GDPR rows.** Eleven of them carried `organisational` and `minimisation` because that
  is the spelling of the regulation's own authentic English text. They were changed anyway: these are
  `control_intent` and `how_it_supports` fields, which this project defines as paraphrase and which
  deliberately reproduce no source text, so nothing quoted was altered. Readers searching the
  regulation's exact phrasing should expect the `-isation` forms there.
- No claim changed. No coverage level, confidence level, cited source, or `last_verified` date was
  touched, and the row count is unchanged at 378.

## 2.9.0 — 2026-07-20

Everything a reader needs around the dataset, rather than in it.

- **Added** an about/methodology page at `#/about`, linked from the header nav and the footer: what the atlas
  is and is not, how a row is made and sourced, what the coverage and confidence taxonomies mean, where scope
  stops, how current it is, who maintains it, and how to report an error.
- **Added** two industry lenses, both drawn entirely from frameworks already shipped: **Legal & professional
  services** (SOC 2, ISO 27001, GDPR, HIPAA) and **Insurance** (GLBA Safeguards, SOC 2, PCI DSS, NIST CSF 2.0).
  Zero new rows. The Insurance lens states the caveat that the FTC Safeguards Rule these rows cite exempts
  state-regulated insurers, whose operative text is normally the NAIC model law.
- **Added** a statement of which industries are deliberately absent and which framework each would need —
  state & local government (CJIS), energy & utilities (NERC CIP), pharmaceuticals & medical devices
  (21 CFR Part 11) — on the Industries index and in full on the about page.
- **Added** this changelog, and a footer license line: content CC BY 4.0, build code MIT.
- **Changed** the footer to separate content version from build timestamp, so a rebuild that changed nothing
  no longer looks like an update.
- **Changed** two rows' citations (`csf-de-cm-03-ai`, `gdpr-35`) off the deprecated "DSPM for AI (classic)"
  article and onto the current unified Data Security Posture Management article.
- **Changed** the Financial services lens note to stop claiming insurers, who now have their own.

## 2.8.1 — 2026-07-20

- **Fixed** the licensing and source claims across the atlas in a full re-verification pass against live
  sources. Every coverage and confidence verdict survived unchanged; the defects were naming drift and
  under-listed SKU entitlements. Seven cited URLs were repointed to current canonical targets, and
  `tools/check_urls.py` was added as standing QA for citation resolution and redirect drift.
- **Fixed** an over-broad `last_verified` policy: 324 of 378 rows were re-dated on evidence, and 54 were
  deliberately left alone rather than bulk-stamped.

## 2.8.0 — 2026-07-19

- **Added** keyboard and screen-reader accessibility: reachable navigation, per-view focus management, a
  status region that announces the view a reader lands on, and a skip link that works with the hash router.
- **Fixed** nested interactive controls inside row disclosures and several color-contrast failures, both
  found by tooling rather than by review. Clean at WCAG 2.1 A/AA on every check axe can automate.

## 2.7.0 — 2026-07-19

- **Added** per-route document titles, so a bookmark or a pasted link identifies the view.
- **Added** page metadata (description, social preview) and taxonomy legends rendered from the dataset's own
  definitions, so the on-screen explanation of a term cannot drift from the data.
- **Changed** the public name to **Compliance Atlas**, retiring the "working title" marker the header carried.

## 2.6.1 — 2026-07-19

Repository and licensing only — the built artifact is byte-identical to 2.6.0.

- **Added** the license position: MIT for the build code, CC BY 4.0 for the content, with the paraphrase-only
  authoring rule promoted to a condition on anyone adapting the work.
- **Removed** redistribution-restricted source documents (AICPA, PCI SSC, and vendor material) from the tree
  before any commit history existed, and recorded the provenance and re-download route for every file kept.

## 2.6.0 — 2026-07-19

- **Changed** the presentation layer to progressive disclosure: a plain-language summary on top, the full
  detail one interaction away. Nothing was deleted — depth moved rather than shrank.

## 2.5.1 — 2026-07-18

- **Changed** prose across all six products in a style-only pass, removing machine-writing tells and the
  consultant-reader lens so the atlas reads the same for an in-house engineer or a curious reader. No claim,
  citation, or verdict changed.

## 2.5.0 — 2026-07-18

- **Added** Microsoft Defender for Cloud (40 rows) — the sixth and final product. **The product roadmap is
  now closed.** Atlas total 378 rows.
- Mapping discipline for it: assesses and detects, does not remediate. Its regulatory compliance dashboard
  rows all carry the caveat that the dashboard assesses onboarded cloud resources, never Microsoft 365
  workloads, and is not an attestation.

## 2.4.0 — 2026-07-18

- **Added** Microsoft Sentinel (46 rows), and with it the first consumption-priced product, which required a
  licensing model expressed as meters rather than SKUs. Atlas total 338 rows.
- Mapping discipline for it: evidences and detects, does not enforce.

## 2.3.0 — 2026-07-17

- **Added** Microsoft Defender XDR (53 rows) across four workloads. Atlas total 292 rows.

## 2.2.0 — 2026-07-17

- **Added** Microsoft Intune (41 rows). Atlas total 239 rows.

## 2.1.0 — 2026-07-17

- **Added** Microsoft Entra (48 rows) as the second product, establishing the template every later product
  reused. Atlas total 198 rows.

## 2.0.0 — 2026-07-17

**Breaking.** The atlas stopped being a Purview reference and became a multi-product one.

- **Changed** the data model: every row now carries a product, and cross-product relationships became
  structured fields rather than free text.
- **Changed** the canonical filenames to `compliance-atlas.json` / `compliance-atlas.html`.
- No content changed in the same step — the refactor was proven against a field-level diff of the 150-row
  pre-refactor snapshot.

## 1.1.0 — 2026-07-17

- **Added** NIST SP 800-53 Rev 5 as a curated data-protection subset (21 rows) and FERPA (5 rows), taking the
  atlas to 11 frameworks and 150 rows.
- **Added** a US federal / FedRAMP-adjacent industry lens.

## 1.0.0 — 2026-07-16

- First release: 124 rows mapping Microsoft Purview against 9 frameworks — Microsoft SSPA DPR, ISO/IEC
  27001:2022, SOC 2, HIPAA Security Rule, NIST 800-171 R2 / CMMC L2, NIST CSF 2.0, PCI DSS v4.0.1, GLBA
  Safeguards Rule, and EU GDPR — with 9 industry lenses.
- Established the conventions everything since has kept: version-pinned frameworks, paraphrased control
  intent rather than quoted standard text, at least one official and one Microsoft source per row, a
  four-level coverage and three-level confidence taxonomy, and boundary rows that record where a product
  does *not* reach.
