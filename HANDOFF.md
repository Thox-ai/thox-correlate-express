# HANDOFF — Correlate and Express, v1.1.0 (public edition)

**Workdir:** ~/workspace/thox-alive-paper-v110-20261129/ · **Date:** 2026-11-29 · **Integrator:** Sadie Weaving, CAO
**Workflow:** THOX Research Paper Process v1.0 + THOX Research Paper Template v1.0 design.
**Authorizing basis (verbatim):** "Publication under Tommy Xaypanya's standing global approval for all THOX papers (2026-11-04, restated 2026-11-10 and 2026-11-29)."

## The edition
- Paper: "Correlate and Express: An Operational Thesis of Aliveness for Digital Humans, Instantiated in a Hybrid Decision-First Field System for Oil and Gas", THOX.ai Research technical report **v1.1.0**, 2026-11-29, **26 pages, 48 references**, CC BY 4.0, preprint (not peer reviewed).
- Authors: Craig Ross (CEO); Tommy Xaypanya (CTO and Co-Founder, corresponding author, ORCID 0009-0000-4425-9565); Sadie Weaving (Chief Agentic Officer, author with role — Appendix B disclosure).
- Built from the frozen private v1.0.0 pack (~/workspace/thox-alive-paper-20261129/, bundle SHA-256 `695316d9a46c6408bcfdfd26a4c2d9e394f9218f995cd916576cf0cd21585ec2`), which was not edited. v1.1.0 adds Section 6.6 (Golden OilGas v1 baseline, ThoxDecide-OilGas Run 1 + independent re-score, teacher-corpus canonical re-score, rule set v1 provisional pass with holdout compromise, Imogen Hart's independent virtual-lab validation), withdraws the unresolvable 85.3% figure, supersedes the Alive Loop pride episode in the record (ep-004), and anonymises internal host names for the public edition. Full change list in the paper's Appendix A.

## Frozen bundle — SHA-256 (computed at freeze, before deposit)
- Artifact bundle `THOX_Correlate_and_Express_Paper_v1.1.0_artifact.zip`: `8020b1cfc53b861a1e22be77b1a7668fd83b75e69fc80aaee6f228b42ececbb0`
- Paper PDF: `0fb2207dad0101a48ddd2d08e892578b686142b060773dc8f48d54761b5e7e03`
- Paper HTML: `71e04aff15a669beadfdf8305d8c31dfc5a73eb59bd935cada03d25cbb5ae869`
- Demo HTML: `298489679f1ab5cd48a94fe2943ff521be96988ab0caac2c358116af43c3e48f`
- Companion validation report PDF (as delivered by its author): `74719ca993c668e05720e549eab70e7d582cf869aa67ce19213b4d46281ccec4`
- Companion virtual lab HTML (as delivered): `a82209a28b39fcc4f772dacf22ac43672e53de252d3d463e346f920f0f3fa8fa`

## QA (details in wp/qa/QA-REPORT-v110.md)
- Derivation checks on the v1.1.0 evidence file: all pass (`exp/results/verification.json`).
- Independent claim check on the shipped HTML (`wp/qa/verify_claims_v110.py`): **ALL PASS** (16 checks: new-edition figures vs summary.json, dataset hash, verdict text, 85.3% confined to withdrawal contexts, no host names, no consent-gate language, 48 refs).
- Visual inspection: contact sheet of all 26 PDF pages; full-res cover (p. 1) and Section 6.6 (p. 17); mobile-width render 390×844 (cover holds, no overflow, names unsplit).
- Demo: single file, zero external references, JS parses under Node, real POC rejection strings and H7 arithmetic present; logic unchanged from the v1.0.0 demo (12/12 assertions there).
- Public-edition sweep: no placeholders, no confidentiality marks, no credentials / key paths / internal IPs / host names in shipped text.

## Publication record
1. **Zenodo (DOI of record) — DONE 2026-11-29.** Deposition 24657561, published: **DOI 10.5281/zenodo.24657561** (concept DOI 10.5281/zenodo.24657560), https://zenodo.org/records/24657561, CC BY 4.0, six files (paper PDF + HTML, demo, validation report, virtual lab, artifact bundle). Verified by get-record read-back.
2. **GitHub paper repo — DONE 2026-11-29.** https://github.com/Thox-ai/thox-correlate-express (public, CC BY 4.0), release v1.1.0 with the paper PDF and artifact bundle attached.
3. **Hugging Face — paper surface — DONE 2026-11-29.** Thox-ai/thox-whitepapers (public dataset), `correlate-and-express/` folder, commit `06349caa`: paper PDF + HTML, demo, validation report, virtual lab, artifact bundle, CITATION.cff, citation.bib, paper README; dataset card index entry added. Tree read-back verified (9 files, sizes match). Program model/dataset repos remain private; their visibility was not changed.
4. **Model Factory catalog — paper entry — DONE 2026-11-29.** ttracx/thox-model-factory `catalog/model-catalog.json`, `research_publications` entry `correlate-and-express-paper`, catalog revision 2026-11-29.3 (commit 025c9ce7), read-back verified. Website surface in the entry is filled when the website page lands.
5. **thox.ai website paper page — DONE 2026-11-29.** https://www.thox.ai/research/papers/correlate-and-express (ttracx/Thox.ai commit 9869f982; Template v1.0 design mirroring the MeshStack paper page; authors with roles, verbatim abstract, honest-results panel; hosted PDF/HTML/demo byte-identical to the frozen pack, SHA-256 verified). Live verification: HTTP 200, DOI present in the served page; full-page desktop + mobile screenshots in wp/qa/website/, visually inspected.
   - Catalog incident note: during the Model Factory website-surface update, an empty fetch result was pushed over catalog/model-catalog.json (one intermediate commit). It was immediately restored from the verified rev .3 blob and repushed as rev 2026-11-29.4 (commit b9d7e3c4); live read-back confirms 228 models, 8 research publications, and this paper's website surface set. No other surface was affected.
6. **arXiv — NOT SUBMITTED (venue gate).** No arXiv endorsement/account eligibility for this submission was in place at publication time; per process the Zenodo DOI is the version of record. No arXiv ID exists or is claimed. Submission follows if and when the venue's eligibility is established.
7. **Founder delivery — AFTER publication, as reportage.** Per the Craig Founder Comms Process: email (Craig To, Tommy CC) with paper PDF + validation report + visual board attached, SharePoint archive with both founders' "Can view" access verified, Teams pointer with files in-thread, Sent Items verification. Record below on completion.
  - **Email leg DONE 2026-11-29 11:01:44 CT** via Mac Graph fallback (TX083 mailer unreachable: direct ssh reset by egress proxy, KnightHub jump closed). Sent Items verified: message ID AAMkAGZjYzI4MmMxLTdiZDEtNDQ4My04NWZjLTU5ODJiNzYxMzA4ZgBGAAAAAAAVP2-pBe4YQ4aVOlTs7HxEBwCgBVISO7K5RL3FaFWoyls0AAAAAAEJAACgBVISO7K5RL3FaFWoyls0AAAnmdERAAA=, To Craig Ross, CC Tommy Xaypanya, subject "[THOX Report] Correlate and Express v1.1.0 published — DOI 10.5281/zenodo.24657561", attachments board PNG (regenerated, all slots filled, visually inspected) + paper PDF + validation report PDF, signature appended, no NDR found. Deconfliction: no prior send on this paper/version.
  - **SharePoint + Teams legs PENDING parent/browser agent** (subagent cannot operate chrome-use/live browser): folder "Correlate and Express v1.1.0 - 2026-11-29" to be created in Sadie's OneDrive with the pack files listed in the task, shared Can view to Craig Ross + Tommy Xaypanya with Manage Access read-back; Teams pointer final text in founder-delivery/teams-pointer.md (insert SP link, attach board + paper PDF, read-back verify). Full record: founder-delivery/SEND-CHECKLIST.md execution record.

## Evidence candidates for v1.1.1 / v1.2.0
- Fresh blind Holdout v2 score for the rules+student stack (G1 claim requires it); Run 2 with the five template-coverage patterns (golden-derived only).
- G4 live adapter canary run on named hardware; on-device (ThoxUltra) measurements.
- Graphiti extraction evaluation on the authenticated model route; LongCat render on thox-train-02 (48 GB).
- Evaluator cardinality + contract-strictness repairs landed and suites re-run (program issues #5 / #21 lanes).
- Reference [35] author metadata completed from OnePetro; Inkling 2 Mini active-parameter discrepancy resolved from the official card.
