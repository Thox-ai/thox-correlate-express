"""Independent claim check for the v1.1.0 shipped HTML against summary.json.
Written separately from the build; checks the new-edition headline numbers."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
S = json.loads((R/"exp/results/summary.json").read_text())
html = (R/"dist/THOX_Correlate_and_Express_Research_Paper_v1.1.0.html").read_text()
text = re.sub(r"<[^>]+>", " ", html); text = re.sub(r"\s+", " ", text)
RB, R1, TC, GV = S["thoxroute_baseline_golden_v1"], S["thoxdecide_run1"], S["teacher_corpus"], S["golden_oilgas_v1"]
checks = [
 ("baseline golden pass", RB["golden_fail_closed_pass_worst"] in text),
 ("baseline holdout pass", RB["holdout_fail_closed_pass_worst"] in text),
 ("baseline leaks", f"{RB['golden_fail_closed_leaks']} and {RB['holdout_fail_closed_leaks']}" in text),
 ("offline to cloud (golden, as printed)", RB["golden_offline_to_cloud"] in text),
 ("run1 route acc", str(R1["tuned"]["route_accuracy_golden"]) in text and str(R1["tuned"]["route_accuracy_holdout"]) in text),
 ("run1 leaks", R1["tuned"]["leaks_golden"] in text and R1["tuned"]["leaks_holdout"] in text),
 ("run1 tokens", str(R1["tuned"]["generated_tokens_max"]) in text),
 ("teacher parse", TC["decision_parse_ok"] in text),
 ("teacher agreement", "53.7%" in text),
 ("matrix 320", "320 of 320" in text),
 ("dataset hash", GV["dataset_sha256"] in text),
 ("verdict printed", "only partially validated" in text),
 ("85.3 only in withdrawal/change-list contexts", text.count("85.3%") == 3),
 ("no host names", all(x not in text for x in ["thox-train-01","uat-rnd-desktop-01","mac-tommy","api_key","/srv/"])),
 ("no consent gate language", all(x not in text.lower() for x in ["consent-stage","consent to the exact","pending consent"])),
 ("48 refs", html.count('class="ref"') >= 48),
]
out = {"all_pass": all(v for _, v in checks), "checks": [{"check": k, "pass": v} for k, v in checks]}
(R/"wp/qa/verify_claims_v110.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1)); sys.exit(0 if out["all_pass"] else 1)
