# causal-ikc-dml-theory-lean4

> **Nobel Pillar N01 Flagship (Metrics / Theory + Formal Verification)** | **Format:** Pure Code + Math + **Lean 4.37.1 + Mathlib4 (`v4.37.1`)** + KaTeX Theory Note | **Status:** **100% Complete (v1.0)**

Formalizes core economic-theory and econometrics guarantees in **Lean 4.37.1 + Mathlib4 (`v4.37.1`)** alongside **4-learner cross-fitted DML** (Chernozhukov et al. 2018) and the **Intertemporal Keynesian Cross (IKC)** (Auclert, Rognlie & Straub 2024, *JPE*).

## Formally Verified Theorems (Local `lake build`: `0` Errors, `0` `sorry`s!)
- **`lean/EconFoundations.lean`** (pure core Lean 4, `5/5` jobs green): `damped_step_identity`, `balanced_budget_unit_multiplier`, `tax_wedge_nonincreasing`, `synergy_nondecreasing` (4 theorems).
- **`lean/EconRealTheory.lean`** (**Mathlib4 `v4.37.1`**, `1,827/1,827` clean jobs green after removing unused `Positivity` and deprecated import; `0` errors, `0` `sorry`s):
  - **Empirical-Bayes (Kline–Rose–Walters 2022 / Morris 1983):** `eb_shrinkage_lower_bound`, `eb_shrinkage_upper_bound`, `eb_shrinkage_distance_to_prior`, `eb_weight_bounds`
  - **Banach Contraction on ℝ:** `damped_banach_step_bound`, `damped_factor_strictly_lt_one`, `banach_fixed_point_unique_real`
  - **Intertemporal Keynesian Cross (ARS 2024 *JPE*):** `ikc_deficit_multiplier_gt_unit`, `ikc_balanced_budget_unique_real`
  - **Neyman-Orthogonality Product Rate (DML):** `dml_product_rate_strictly_better`
- **CI:** `.github/workflows/lean.yml` uses **`leanprover/lean-action@v1`** (automatically fetches Mathlib4 prebuilt cache).

## Empirical / Numerical Highlights (`θ_true = 1.50, n = 2,500, p = 8`)
- `Naive OLS`: `2.6242` (`bias +1.1242`) → `DML HistGBT = 1.6572`, `Poly2-Ridge = 1.6924`, `Poly3-Ridge = 1.7016`, `DML MLP = 1.4090`.
- **20-trial regularization-bias check:** `Misspec. Poly2` (`mean bias +0.2046`, **`-81.8%`** vs OLS) and `Smooth RBF` (`mean bias +0.1144`, **`-89.8%`** vs OLS) both show **`0/20` nominal 95% CI coverage** — demonstrating finite-sample regularization bias directly!
- **IKC Solver:** Balanced-budget multiplier `1.000`, delayed-tax deficit `dY_t0 = 1.7241` (Banach residual `6.1e-11`).

## Theory Note & Figure
- **KaTeX Theory Note PDF:** [`docs/causal_dml_ikc_lean4_mathlib_KaTeX.pdf`](docs/causal_dml_ikc_lean4_mathlib_KaTeX.pdf)
- **Figure:** `figures/fig1_dml_4learner_and_bias.png`

## X20: N04 AI-Compute 2-Sector General Equilibrium Brief (`C1` Prototype)
- **KaTeX Research Brief PDF (visually QA'd):** [`docs/n04_ai_compute_ge_brief_KaTeX.pdf`](docs/n04_ai_compute_ge_brief_KaTeX.pdf)
- **Code & Receipt:** `code/n04_ai_compute_ge_prototype.py` → `results/n04_ai_compute_ge_prototype.json`
- **Figure:** `figures/fig2_n04_ai_compute_ge.png`
- **Key equilibrium result (Banach residual `9.3e-11`):** Under gross substitutes (`σ = 1.8`), expanding AI compute lowers labor share (`0.784 → 0.689`) while raising aggregate output (`1.275 → 1.452`).
