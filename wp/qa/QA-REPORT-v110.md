# QA Report — Correlate and Express, v1.1.0 (public edition)

**Date:** 2026-11-29 · **Build:** Template v1.0 design; `wp/build.py` → HTML; WeasyPrint 70 (print variant, @font-face stripped per the v1.0.0 fix) → PDF, 26 pages
**Integrator:** Sadie Weaving, CAO · **Basis:** v1.0.0 frozen pack (SHA-256 695316d9…21585ec2) copied to a new folder; the frozen bundle was not edited.

## Evidence verification
- Derivation checks re-run on the v1.1.0 evidence file: **all pass** (`exp/results/verification.json`, `all_pass: true`) — smoke loss delta 0.568; GPU headroom margin 1,657 MiB (4160 free − 2503 peak, matching the independent review's calculated margin); 12 classes × 4 = 48 smoke rows; Graphiti partition 18 + 2 = 20; H7 cap 0.343; Beam shortfalls 11.0× / 5.5×; adapter leak share 0.60.
- New v1.1.0 figures were entered into `summary.json` only from their source records, each with provenance: Golden OilGas v1 + baseline FINDINGS and Run 1 FINDINGS + Boone re-score (Thox-ai/thoxmind-oilgas `results/`), teacher canonical re-score (commits cfffe2c, c0c43e5), rule set v1 program record (issue #21 lane), Imogen validation REPORT.md (ttracx/thoxultra `research/correlate-express-validation/`, byte-identical fetch, 30,407 bytes, matching the connector listing).
- Claim spot-checks against the shipped HTML: baseline 6 of 86 / 3 of 43, leaks 80 / 40, offline-to-cloud 104 of 108 / 51 of 54; Run 1 route accuracy 0.787 / 0.769, leaks 16 of 86 / 8 of 43, contract failures 3 / 2, tokens max 49; teacher parse 216 of 216, agreement 116 of 216 = 53.7%; route-policy matrix 320 of 320; dataset sha256 printed in Appendix A matches the registrar record.
- The withdrawn 85.3% figure appears only inside its withdrawal statement and the Appendix A change list — never as a measurement.

## Gather provenance (Step 1 of the build order)
- Paper: v1.0.0 pack, hash-verified as above.
- Imogen virtual lab: uploaded files cross-checked against the merged repo copy. The repo package manifest excludes "user-facing PDF/HTML" from its payload, so the uploads are the deliverable originals; the copies in `companion/` are byte-identical to the uploads (PDF sha256 74719ca9…, lab HTML a82209a2…). Repo REPORT.md/README.md fetched read-only via the GitHub API and used as the text source.
- Claude's reports included: baseline FINDINGS (Odette Lark), Run 1 FINDINGS + Boone re-score (Claude / OGX-09), Golden v1 non-author validation (tracker issue #3), rule set v1 record (issue #21 lane). Excluded: Claude's v0 training package (superseded by its author, invented route names — mentioned only as stopped), the UX contrast fix and lab-lane merges (not evidence for this paper), and the teacher full-run's originally circulated figures (false completion record; superseded by the canonical re-score, which is what the paper prints).

## Visual inspection
- Contact sheet of all 26 PDF pages inspected; full-res reads of p. 1 (cover: title bounded, byline with roles, names unsplit, abstract carries the v1.1.0 delta) and p. 17 (Table 4 + Run 1 / teacher / validation text: table renders, citations resolve to bracketed numbers, no overflow).
- Mobile-width render (print engine, 390×844): cover + abstract hold, no overflow, names unsplit. As in v1.0.0, this is a mobile-width render, not a device browser screenshot; the browser screenshot pass belongs to the website publication step.
- Demo (`dist/AliveLoop_Demo_v1.1.0.html`): single file, zero external references (scan), JS parses under Node, real POC rejection strings present (H1 affect-without-cause, H4 conclusion-without-evidence, H3 priority ≥ 0.8 — the reconciled normative value), H7 cap arithmetic present. Logic identical to the v1.0.0 demo (12/12 assertions there); only the version string changed.

## Public-edition blocker sweep (Process v1.0 §4)
- Placeholders: none in the shipped HTML/PDF text.
- Byline: cover + Appendix B carry Craig Ross, Tommy Xaypanya (corresponding, ORCID), Sadie Weaving with role and the synthetic-contributor disclosure. No consent-stage or pending-approval language anywhere in the paper (standing global approval basis is recorded in HANDOFF.md, not carried as a caveat in the paper).
- Confidentiality marks: none.
- Security sweep: internal host names anonymised to host class (the v1.0.0 sweep item 1 — the §6.1 host name and the smoke reference title); no credentials, no API key paths, no tailnet or internal IPs, no internal file paths in the shipped text (verified by pattern scan of the dist HTML: thox-train-01, uat-rnd-desktop-01, 100.64–127 strings, /srv/, api_key, mac-tommy — zero hits after anonymisation).
- Brand: THOX rendered correctly; tagline exact ("Your AI. Your Data. Your Rules."); sole accent #05A451 per Template v1.0.

## Carried items (recorded, not hidden)
1. Reference [35] (SPE Caspian KM paper) author metadata remains as verified in the v1.0.0 literature pass; completing it from OnePetro is a v1.1.1 candidate, not a factual claim in the text.
2. Inkling 2 Mini active-parameter count: the paper uses the maker's Ollama card figure (5.4B active); a discrepancy with HF derivative cards (3.4B) is recorded in the v1.0.0 QA report and remains open against the official Mini card.
3. Qwen3.8 is cited from its Ollama library record only (no primary technical report in the corpus) — acceptable for a system description; not upgraded.
4. G4 (device latency/budget on named hardware) remains unmeasured and is printed as such.
