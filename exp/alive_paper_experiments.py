"""Correlate and Express — claim-derivation checks over exp/results/summary.json.

Every derived number printed in the paper is recomputed here from the single
evidence source and compared with the value recorded beside it. Run:
    python3 exp/alive_paper_experiments.py
Writes exp/results/verification.json. Exit 0 only if every check passes.
This script derives and cross-checks; it does not re-run the underlying POCs
(their captured outputs are the evidence, cited in summary.json by source).
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
S = json.loads((ROOT / "exp" / "results" / "summary.json").read_text())

checks = []


def check(name, computed, recorded, tol=0.0):
    ok = abs(computed - recorded) <= tol if isinstance(computed, (int, float)) else computed == recorded
    checks.append({"check": name, "computed": computed, "recorded": recorded, "pass": bool(ok)})


sm = S["lfm3_smoke"]
check("smoke loss drop (first-last)", round(sm["loss_first"] - sm["loss_last"], 3), 0.568, tol=0.001)
check("smoke GPU headroom margin MiB (free-peak)", sm["gpu_free_mib_before_after"] - sm["peak_gpu_mib"], 1657)
check("smoke classes x rows consistency", sm["dataset_classes"] * 4, sm["dataset_rows"])

g = S["graphiti_poc"]
check("graphiti facts partition (valid+superseded=facts)",
      g["facts_currently_valid"] + g["facts_superseded_closed_window"], g["facts"])

al = S["alive_loop"]
check("alive loop episodes valid == run", al["episodes_schema_valid"], al["episodes_run"])
check("H7 cap arithmetic (0.7 x 0.7 x 0.7)", round(0.7 * 0.7 * 0.7, 3), 0.343, tol=0.004)

b = S["bases"]["beam"]
check("Beam NVFP4 shortfall vs 32 GB tier", round(b["nvfp4_min_gpu_gb"] / 32, 1), 11.0, tol=0.1)
check("Beam NVFP4 shortfall vs 64 GB tier", round(b["nvfp4_min_gpu_gb"] / 64, 1), 5.5, tol=0.1)

pr = S["prior_thox_results"]
check("autoroute no-route share", round(pr["thoxmind_autoroute_prototype"]["honest_no_routes"] /
      pr["thoxmind_autoroute_prototype"]["live_decide_calls"], 3), 0.070, tol=0.001)
check("adapter leak share", round(pr["decision_adapter_stub"]["fail_closed_leaked"] /
      pr["decision_adapter_stub"]["fail_closed_total"], 2), 0.60, tol=0.001)

out = {"all_pass": all(c["pass"] for c in checks), "checks": checks}
(ROOT / "exp" / "results" / "verification.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
raise SystemExit(0 if out["all_pass"] else 1)
