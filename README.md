# Correlate and Express — THOX.ai Research v1.1.0 (public edition)

**Paper:** "Correlate and Express: An Operational Thesis of Aliveness for Digital Humans, Instantiated in a Hybrid Decision-First Field System for Oil and Gas"
**Authors:** Craig Ross (CEO), Tommy Xaypanya (CTO and Co-Founder, corresponding author; ORCID 0009-0000-4425-9565), Sadie Weaving (Chief Agentic Officer, author with role — see Appendix B of the paper)
**Publisher:** THOX.ai LLC · **Date:** 2026-11-29 · **License:** CC BY 4.0 · **Status:** Preprint, not peer reviewed

**DOI:** [10.5281/zenodo.24657561](https://doi.org/10.5281/zenodo.24657561) (concept DOI, all versions: [10.5281/zenodo.24657560](https://doi.org/10.5281/zenodo.24657560))
**Zenodo record:** https://zenodo.org/records/24657561 · **Paper page:** https://thox.ai/research/papers/correlate-and-express

## Contents
- `dist/` — the paper (PDF, 26 pages; single-file HTML, identical content) and the interactive Alive Loop demo (single file, no external requests).
- `companion/` — the independent validation report (PDF, 15 pp) and the executable virtual lab (offline HTML explorer), by Imogen Hart (THOX ChatGPT node), shipped unmodified as delivered; canonical repo copy: ttracx/thoxultra `research/correlate-express-validation/` (PR #2, merge a8bff07c).
- `exp/` — the derivation-check script and `exp/results/summary.json`, the single evidence source for every figure in the paper, with `verification.json` recording the recomputation checks (all pass).
- `wp/` — the paper build (`build.py` → HTML → WeasyPrint print variant → PDF), figures, the verified reference table, and the QA reports with rendered-page inspections.
- `CITATION.cff`, `citation.bib` — citation records (DOI added on Zenodo deposit).
- `HANDOFF.md` — the publication record: hashes, QA, the authorizing basis, and every publication surface.

## Rebuild and re-verify
```bash
python3 exp/alive_paper_experiments.py     # derivation checks -> verification.json
python3 wp/build.py                        # -> wp/paper.src.html + dist HTML (+ print variant)
# PDF: WeasyPrint 70 on wp/paper.print.html (print variant uses system fonts — see QA report)
```

## What v1.1.0 adds over the private v1.0.0 of the same day
Section 6.6: the Golden OilGas v1 baseline measurement (the deterministic classifier fails the oil and gas fail-closed gate), ThoxDecide-OilGas Run 1 with independent re-score (G1/G2 FAIL, not promoted), the teacher-corpus canonical re-score (parse 216/216; an earlier 0/216 figure was a scoring-layer artifact and is corrected in the open), the fail-closed rule set v1 provisional stack pass with its holdout compromise stated, and Imogen Hart's independent virtual-lab validation (verdict: component behavior established; the integrated thesis is only partially validated). One v1.0.0 figure (85.3% agreement over 43 calls) is withdrawn as unresolvable; the Alive Loop "pride" episode stands superseded by a correction episode under the protocol's own honesty rules.

## Honesty posture
Every figure is labelled MEASURED, CALCULATED, or SIMULATED and traces to `exp/results/summary.json`. Negative results are printed as results. The blind holdout dataset is not distributed.
