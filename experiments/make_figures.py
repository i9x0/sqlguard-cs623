"""Figures for the paper (PDF, vector) from results/*.json."""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "paper", "figures")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
                     "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7, "figure.dpi": 150,
                     "axes.spines.top": False, "axes.spines.right": False})
C_OURS, C_BASE, C_ML = "#1f4e79", "#9e9e9e", "#c55a11"

det = json.load(open(os.path.join(ROOT, "results", "detection.json")))
rg = json.load(open(os.path.join(ROOT, "results", "runtime_guard.json")))

# ---------------- Fig: OWASP Benchmark TPR / FPR per tool
B = dict(det["B"])
cq_path = os.path.join(ROOT, "results", "codeql_eval.json")
if os.path.exists(cq_path):
    cq = json.load(open(cq_path))["B"]
    B["codeql"] = cq["codeql"]
    B["codeql_taint_only"] = cq["codeql_taint_only"]
order = [("grep_review", "Keyword review"), ("codeql", "CodeQL (all SQLi rules)"), ("semgrep", "Semgrep (OSS)"),
         ("codeql_taint_only", "CodeQL (taint query)"), ("ml_lr", "ML: TF-IDF LR"),
         ("ml_codebert", "ML: CodeBERT"), ("static", "SQLGuard static"), ("hybrid_lr", "Hybrid (LR)"),
         ("hybrid_codebert", "Hybrid (CodeBERT)"), ("hybrid_lr_adapted (5-fold CV)", "Hybrid LR, adapted*"),
         ("hybrid_codebert_adapted (5-fold CV)", "Hybrid CodeBERT, adapted*")]
order = [(k, n) for k, n in order if k in B]
fig, ax = plt.subplots(figsize=(3.45, 2.85))
y = range(len(order))
ax.barh([i + 0.2 for i in y], [B[k]["recall"] for k, _ in order], height=0.38, color=C_OURS, label="TPR (recall)")
ax.barh([i - 0.2 for i in y], [B[k]["fpr"] for k, _ in order], height=0.38, color=C_ML, label="FPR")
for i, (k, _) in enumerate(order):
    ax.text(1.01, i, f"{B[k]['benchmark_score']:+.3f}", va="center", fontsize=6.5)
ax.set_yticks(list(y))
ax.set_yticklabels([n for _, n in order])
ax.set_xlim(0, 1.14)
ax.set_xlabel("rate (right: score = TPR $-$ FPR)")
ax.legend(loc="upper center", bbox_to_anchor=(0.45, 1.12), ncol=2, frameon=False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "benchmark_tpr_fpr.pdf"))
plt.close(fig)

# ---------------- Fig: weight sweep
sw = det["B_weight_sweep"]
ws = sorted({float(k.split("|")[1]) for k in sw})
fig, ax = plt.subplots(figsize=(3.45, 1.9))
ax.plot(ws, [sw[f"lr|{w}"]["score"] for w in ws], "o-", color=C_OURS, ms=3, label="static + TF-IDF LR")
ax.plot(ws, [sw[f"cb|{w}"]["score"] for w in ws], "s--", color=C_ML, ms=3, label="static + CodeBERT")
ax.axvline(0.5, color=C_BASE, lw=0.8, ls=":")
ax.set_xlabel(r"static weight $w$ in $h = w\,s + (1-w)\,m$")
ax.set_ylabel("Benchmark score")
ax.set_ylim(0, 0.9)
ax.legend(frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "weight_sweep.pdf"))
plt.close(fig)

# ---------------- Fig: runtime guard heatmap (blocked fraction per configuration x query family)
import numpy as np  # noqa: E402
cfgs = [("allowlist_only", "Skeleton allow-list"), ("heuristics_only", "Heuristics"),
        ("ml_only (raw-text view, ablation)", "ML, raw text"), ("ml_only", "ML, masked view"),
        ("full_guard (allowlist+heuristics+ml)", "Full guard")]
fams = ["benign", "benign_new_shape", "benign_escaped_payload", "tautology", "union", "stacked", "comment",
        "time_blind", "boolean_blind", "error_based", "obfuscated"]
names = ["benign", "new\nshape", "escaped\npayload", "tauto-\nlogy", "union", "stacked", "comment", "time\nblind",
         "bool.\nblind", "error\nbased*", "obfus-\ncated*"]
M = np.array([[rg["configs"][k]["by_family"][f].get("detection_rate", rg["configs"][k]["by_family"][f].get("block_rate"))
               for f in fams] for k, _ in cfgs])
fig, ax = plt.subplots(figsize=(7.0, 1.75))
good = M.copy()
good[:, :3] = 1 - good[:, :3]          # colour = "correct" fraction (benign: not blocked)
ax.imshow(good, cmap="RdYlGn", vmin=0, vmax=1, aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        v = M[i, j]
        ax.text(j, i, "1" if v >= 0.995 else f"{v:.2f}".lstrip("0"), ha="center", va="center", fontsize=7)
ax.set_xticks(range(len(fams)))
ax.set_xticklabels(names, fontsize=7)
ax.set_yticks(range(len(cfgs)))
ax.set_yticklabels([n for _, n in cfgs], fontsize=7)
ax.axvline(2.5, color="black", lw=0.8)
ax.tick_params(length=0)
for sp in ax.spines.values():
    sp.set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "guard_families.pdf"))
plt.close(fig)
print("figures written to", OUT)
