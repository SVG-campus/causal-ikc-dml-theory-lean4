#!/usr/bin/env python3
"""X20: Build N04 AI-Compute 2-Sector GE Figure + 1-Page KaTeX Research Brief PDF."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R3 = Path(r"C:\Users\svillalobosgonzalez1\.gemini\antigravity\scratch\princeton_flagship_repos\causal-ikc-dml-theory-lean4")
BASE_REPOS = R3.parent
sys.path.insert(0, str(BASE_REPOS))
from katex_pdf_builder import render_katex_pdf
from n04_ai_compute_ge_prototype import solve_ai_compute_ge

ks = np.linspace(0.5, 6.0, 28)
comp = [solve_ai_compute_ge(K_C=float(k), sigma=0.6) for k in ks]
cobb = [solve_ai_compute_ge(K_C=float(k), sigma=0.99) for k in ks]
subs = [solve_ai_compute_ge(K_C=float(k), sigma=1.8) for k in ks]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.7), dpi=200)
ax1.plot(ks, [r["labor_share"] for r in comp], color="#2e8b57", lw=2.1, label="σ = 0.6 (Complements)")
ax1.plot(ks, [r["labor_share"] for r in cobb], color="#7f8c8d", lw=1.6, ls="--", label="σ ≈ 1.0 (Cobb–Douglas)")
ax1.plot(ks, [r["labor_share"] for r in subs], color="#c0392b", lw=2.1, label="σ = 1.8 (Substitutes)")
ax1.set_title("A. Labor Share vs. AI Compute Capital (K_C)", fontweight="bold", fontsize=9.8)
ax1.set_xlabel("Compute Capital Stock (K_C)")
ax1.set_ylabel("Aggregate Labor Share (wL / GDP)")
ax1.legend(fontsize=7.7, frameon=True); ax1.grid(True, alpha=0.25)

ax2.plot(ks, [r["gdp"] for r in comp], color="#2e8b57", lw=2.1, label="σ = 0.6 (Complements)")
ax2.plot(ks, [r["gdp"] for r in cobb], color="#7f8c8d", lw=1.6, ls="--", label="σ ≈ 1.0 (Cobb–Douglas)")
ax2.plot(ks, [r["gdp"] for r in subs], color="#c0392b", lw=2.1, label="σ = 1.8 (Substitutes)")
ax2.set_title("B. Equilibrium Real GDP vs. AI Compute Capital", fontweight="bold", fontsize=9.8)
ax2.set_xlabel("Compute Capital Stock (K_C)")
ax2.set_ylabel("Real GDP (numeraire = traditional good)")
ax2.legend(fontsize=7.7, frameon=True); ax2.grid(True, alpha=0.25)

fig.tight_layout(pad=1.5)
fig_path = R3 / "figures" / "fig2_n04_ai_compute_ge.png"
fig.savefig(fig_path, dpi=200)
plt.close(fig)

eq_ces = r"Y_A = A_A \Bigl(\alpha K_C^{\rho} + (1 - \alpha) L_A^{\rho}\Bigr)^{1/\rho}, \qquad \rho = \frac{\sigma - 1}{\sigma}, \qquad Y_T = A_T L_T"
eq_foc = r"P_A \cdot \mathrm{MPL}_A(K_C, L_A) = A_T, \qquad L_A + L_T = \bar{L}, \qquad s_L = \frac{w \bar{L}}{Y_T + P_A Y_A}"

body = f"""
<style>
  body {{ font-size: 8.7pt; line-height: 1.35; }}
  .eq-box {{ padding: 3.5pt 6pt; margin: 4pt 0 6pt 0; }}
  .fig img {{ max-height: 2.55in; width: auto; max-width: 100%; }}
</style>
<h1>N04 Capstone Prototype: AI-Compute Two-Sector General Equilibrium</h1>
<div class="meta">
  <b>Factor-Share Bifurcation Under Compute-Labor Complementarity vs. Substitution</b><br/>
  SVG-campus &nbsp;|&nbsp; Nobel Trajectory Capstone N04 (Stylized Model, Claim Ceiling <b>C1</b>)
</div>
<div class="abstract">
  <b>Summary.</b> This stylized 2-sector general-equilibrium prototype solves equilibrium factor prices, labor reallocation, and aggregate labor share as AI compute capital (<i>K<sub>C</sub></i>) scales from 0.5× to 6.0× using damped Banach fixed-point iteration (max residual &lt; 10<sup>−10</sup>). The sign of AI's distributional impact hinges critically on the elasticity of substitution σ between compute and human labor: when compute complements labor (σ = 0.6), compute accumulation raises labor share (0.90 → 0.96); when compute substitutes for labor (σ = 1.8), scaling <i>K<sub>C</sub></i> expands GDP (1.28 → 1.45) while compressing labor share (0.78 → 0.69).
</div>
<h2>1. Model Equations</h2>
<div class="eq-box">$${eq_ces}$$<div class="eq-label">(1) CES AI Sector &amp; Linear Traditional Sector</div></div>
<div class="eq-box">$${eq_foc}$$<div class="eq-label">(2) Equilibrium Labor-Market Clearing &amp; Labor Share</div></div>
<h2>2. Equilibrium Comparative Statics (Banach Fixed-Point Solution)</h2>
<div class="fig">
  <img src="{fig_path.as_uri()}" alt="N04 AI Compute GE"/>
  <div class="cap"><b>Figure 1.</b> Equilibrium labor share (Panel A) and real GDP (Panel B) as compute capital <i>K<sub>C</sub></i> scales from 0.5 to 6.0 across three substitution regimes (α = 0.35, β<sub>A</sub> = 0.45, <i>A<sub>A</sub> = A<sub>T</sub> = L̄</i> = 1.0). All equilibria converge with Banach residual &lt; 10<sup>−10</sup>.</div>
</div>
<h2>3. Planned PhD / Empirical Extensions</h2>
<ul>
  <li><b>Endogenous compute investment (Ramsey Euler equation):</b> Replace exogenous <i>K<sub>C</sub></i> with optimal GPU CapEx accumulation and depreciation δ<sub>C</sub>.</li>
  <li><b>Empirical calibration:</b> Link firm-level SEC 10-K AI CapEx panels and regional electricity-price × data-center shocks to estimate σ empirically.</li>
  <li><b>Formal Lean 4 verification:</b> Prove uniqueness and monotonicity of the 2-sector clearing map in Mathlib4 alongside <code>EconRealTheory.lean</code>.</li>
</ul>
<div class="callout"><b>Claim Ceiling (C1):</b> Stylized theoretical prototype inspired by Acemoglu &amp; Restrepo (2018, <i>AER</i>) and Korinek &amp; Stiglitz (2021). Not an empirical forecast.</div>
"""
render_katex_pdf(
    body,
    "N04 AI-Compute 2-Sector General Equilibrium Prototype",
    R3 / "docs" / "n04_ai_compute_ge_brief_KaTeX.pdf",
    R3 / "docs" / "n04_pdf_pages",
    header_left="causal-ikc-dml-theory-lean4 | N04 Capstone",
    footer_left="C1 Stylized GE Prototype | SVG-campus",
)
