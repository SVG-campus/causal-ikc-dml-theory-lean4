#!/usr/bin/env python3
"""Generate clean numerical figure for Repo 3 (causal-ikc-dml-theory-lean4):
4-Learner DML bias comparison + 20-trial coverage lesson + ARS (2024 JPE) IKC path."""
import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R3 = Path(r"C:\Users\svillalobosgonzalez1\.gemini\antigravity\scratch\princeton_flagship_repos\causal-ikc-dml-theory-lean4")
FIG_DIR = R3 / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

dml = json.loads((R3 / "results" / "dml_4learner_benchmark.json").read_text(encoding="utf-8"))
cov = json.loads((R3 / "results" / "dml_misspec_vs_rbf_coverage.json").read_text(encoding="utf-8"))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0), dpi=200)

# Panel A: 4-Learner DML vs Naive OLS (theta_true = 1.50)
sr = dml["single_run_4_learners"]
names = ["Naive OLS", "DML\nPoly3-Ridge", "DML\nPoly2-Ridge", "DML\nHistGBT", "DML\nMLP"]
keys = ["Naive_OLS", "DML_Poly3_Ridge", "DML_Poly2_Ridge", "DML_HistGBT", "DML_MLP"]
ests = [sr[k]["est"] for k in keys]
ses = [0.0 if sr[k]["se"] is None else 1.96 * sr[k]["se"] for k in keys]
cols = ["#c0392b", "#4c78a8", "#4c78a8", "#2e8b57", "#1f4e79"]
xpos = np.arange(len(names))
ax1.bar(xpos, ests, color=cols, alpha=0.88, width=0.58)
ax1.errorbar(xpos[1:], ests[1:], yerr=ses[1:], fmt="none", ecolor="#111", capsize=3.2, lw=1.2)
ax1.axhline(1.50, color="#111", ls="--", lw=1.5, label="True θ = 1.50")
ax1.set_xticks(xpos)
ax1.set_xticklabels(names, fontsize=8.0)
ax1.set_ylabel("Estimated Treatment Effect θ̂ (±95% CI)")
ax1.set_ylim(0, 3.0)
ax1.set_title("A. 4-Learner Cross-Fitted DML vs. Naive OLS", fontweight="bold", fontsize=9.8)
for x, e in zip(xpos, ests):
    if e < 1.50:
        ax1.text(x, e - 0.12, f"{e:.2f}", ha="center", va="top", fontsize=7.5, fontweight="bold", color="#ffffff")
    else:
        ax1.text(x, e + 0.09, f"{e:.2f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold")
ax1.legend(fontsize=8.0, loc="upper right", frameon=True)
ax1.grid(True, axis="y", alpha=0.25)

# Panel B: 20-trial Finite-Sample Regularization Bias Comparison (|mean bias| vs Naive OLS)
b_labels = ["Naive OLS\n(Baseline)", "Misspec. Poly2\n(p=8, 20 trials)", "Smooth RBF\n(Active 4, 20 trials)"]
b_vals = [abs(sr["Naive_OLS"]["bias"]), abs(cov["misspecified_poly2_p8"]["mean_bias"]), abs(cov["smooth_rbf_kernel_active4"]["mean_bias"])]
b_cols = ["#c0392b", "#d95f02", "#2e8b57"]
ax2.bar(np.arange(3), b_vals, color=b_cols, alpha=0.88, width=0.55)
ax2.set_xticks(np.arange(3))
ax2.set_xticklabels(b_labels, fontsize=8.2)
ax2.set_ylabel("|Mean Bias| (θ̂ − θ_true)")
ax2.set_ylim(0, 1.35)
ax2.set_title("B. Bias Cut vs. Persistent Regularization Bias", fontweight="bold", fontsize=9.8)
for i, v in enumerate(b_vals):
    pct = "" if i == 0 else f"\n(−{100*(1-v/b_vals[0]):.1f}%)"
    ax2.text(i, v + 0.03, f"{v:.3f}{pct}", ha="center", va="bottom", fontsize=7.8, fontweight="bold")
ax2.text(0.62, 0.94, "Note: Nominal 95% CI coverage = 0/20 for both\nregularized learners (finite-sample bias lesson!)",
         transform=ax2.transAxes, ha="center", va="top", fontsize=7.4,
         bbox=dict(boxstyle="round,pad=0.3", fc="#fff8eb", ec="#c97a00", lw=0.8))
ax2.grid(True, axis="y", alpha=0.25)

fig.tight_layout(pad=1.6)
fig.savefig(FIG_DIR / "fig1_dml_4learner_and_bias.png", dpi=200)
plt.close(fig)
print("SUCCESS: Repo 3 figure saved!")
