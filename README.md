# causal-ikc-dml-theory-lean4

> **Princeton BCF/JRCPPF & MIT Econometrics Core** | **Format:** **Pure Math + Python Solvers + Lean 4 Source (NO dashboard needed)** | **Status:** **~70% Complete**

Three foundational building blocks for a theory-meets-empirical Econ PhD track:
1. **5-Fold Cross-Fitted Double/Debiased ML (Chernozhukov et al. 2018/2022, *Econometrica*)** — verified locally!
   - Shared nonlinear confounding (`θ_true = 1.50`, `n = 3,000`, `p = 10`):
   - Naive OLS: **`2.6298`** (bias `+1.1298`) → **DML (`HistGBT`): `1.7008`** (`SE 0.0457`, **`82.2%` bias reduction!**)
   - *Honest nitpick:* residual `z = 4.4` proves finite-sample tree nuisance bias still matters; compare spline/neural nuisance learners!
2. **Auclert–Rognlie–Straub (2024, *JPE*) Intertemporal Keynesian Cross (iMPC Solver)** — verified locally!
   - Balanced-budget multiplier: `1.0000`; delayed-tax deficit-financed `dY_t0 = 1.7241`; Banach fixed-point residual `6.1e-11`.
3. **Lean 4 Formalization (`lean/EconFoundations.lean`)** — **Honest status: NOT locally compiled** (`lean`/`lake`/`elan` not installed on authoring machine). Includes `lakefile.lean` + `.github/workflows/lean.yml` (`leanprover/lean4-action@v1`) so GitHub Actions formally checks every theorem on push!

## Pre-Registered Go / Pivot / Kill Gate
- **GO:** If you enjoy proving convergence lemmas & coding custom estimators more than cleaning messy surveys, lean toward `N01` (DML/Metrics) + `N04`/`N05` (AI-Compute GE / HANK).
- **PIVOT:** If Lean 4 feels slow/tedious compared to real data discoveries, focus 85% of your time on Repos 1 & 2!
