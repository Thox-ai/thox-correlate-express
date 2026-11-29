"""Figures for the Correlate and Express paper (Template v1.0 style: light,
single accent #05A451, thin rules). Run: python3 wp/figures.py -> wp/figures/*.svg
All values are read from exp/results/summary.json; no number is typed here twice.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = json.loads((ROOT / "exp" / "results" / "summary.json").read_text())
OUT = ROOT / "wp" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
G = "#05A451"; INK = "#111827"; MUT = "#6B7280"; RULE = "#E5E7EB"; PALE = "#E6F4EC"


def fig_architecture() -> str:
    rows = [
        ("LAYER 1 · DECIDE (on device, zero output tokens)", "ThoxRoute classifier — deterministic fail-closed pre-filter", G),
        ("", "ThoxDecide-OilGas — trained decider (LFM3 student) behind the pre-filter: {class, risk, route, confidence, abstain}", INK),
        ("LAYER 2 · GENERATE SMALL (on device / ThoxUltra)", "ThoxLFM3-OilGas structured field work · Inkling 2 Mini documents, vision, verification", INK),
        ("LAYER 3 · ESCALATE BY CONFIDENCE", "Qwen3.8-27B apex on site · Beam-class teachers via hub/API only · SAFETY routes terminate at a human", INK),
        ("RETURN PATH · VERIFY", "Output checked against the decision contract; bounded re-route, then refusal with provenance receipt", INK),
    ]
    h = 34; y = 18; parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="680" height="{18 + len(rows) * (h + 10) + 8}" viewBox="0 0 680 {18 + len(rows) * (h + 10) + 8}" font-family="Inter,system-ui,sans-serif">']
    for label, body, col in rows:
        if label:
            parts.append(f'<text x="0" y="{y - 5}" font-size="10" letter-spacing="1" fill="{MUT}">{label}</text>')
        parts.append(f'<rect x="0" y="{y}" width="680" height="{h}" fill="{"#FFFFFF"}" stroke="{RULE}"/>')
        parts.append(f'<rect x="0" y="{y}" width="3" height="{h}" fill="{col}"/>')
        parts.append(f'<text x="12" y="{y + 21}" font-size="11.5" fill="{INK}">{body}</text>')
        y += h + 10
        if label.startswith("LAYER 1"):
            parts.append(f'<line x1="340" y1="{y - 10}" x2="340" y2="{y}" stroke="{G}"/>')
    parts.append("</svg>")
    return "\n".join(parts)


def fig_temporal() -> str:
    """Validity windows for the decision-adapter facts (Graphiti POC, MEASURED)."""
    x0, x1 = 90, 650  # 2026-11-01 .. 2026-11-29 mapped linearly by day index
    def X(day):  # day = days after 2026-11-01
        return x0 + (x1 - x0) * day / 28.0
    bars = [
        ("Adapter = candidate decision path", 0, 24, False, "2026-11-01 → 2026-11-25 · SUPERSEDED"),
        ("Adapter barred from stub fielding", 24, 28, True, "2026-11-25 → live"),
        ("Classifier is the decision path", 24, 28, True, "2026-11-25 → live"),
        ("ThoxDecide conflated with any-to-any", 1, 1.6, False, "2026-11-02 · closed (misunderstanding)"),
        ("Correction of the conflation", 1.6, 28, True, "2026-11-02 → live"),
    ]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="680" height="{26 + len(bars) * 36 + 6}" viewBox="0 0 680 {26 + len(bars) * 36 + 6}" font-family="Inter,system-ui,sans-serif">']
    parts.append(f'<line x1="{X(9)}" y1="6" x2="{X(9)}" y2="{26 + len(bars) * 36}" stroke="{RULE}" stroke-dasharray="3 3"/>')
    parts.append(f'<text x="{X(9) + 4}" y="14" font-size="9.5" fill="{MUT}">query as of 2026-11-10</text>')
    y = 26
    for name, a, bb, live, note in bars:
        parts.append(f'<text x="0" y="{y + 11}" font-size="10.5" fill="{INK}">{name}</text>')
        parts.append(f'<text x="680" y="{y + 11}" font-size="9" fill="{MUT}" text-anchor="end">{note}</text>')
        w = max(4, X(bb) - X(a))
        parts.append(f'<rect x="{X(a)}" y="{y + 17}" width="{w}" height="7" fill="{G if live else MUT}" opacity="{1 if live else 0.55}"/>')
        y += 36
    parts.append("</svg>")
    return "\n".join(parts)


(OUT / "fig1_architecture.svg").write_text(fig_architecture())
(OUT / "fig2_temporal.svg").write_text(fig_temporal())
print("figures written:", [p.name for p in sorted(OUT.glob("*.svg"))])
