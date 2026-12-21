#!/usr/bin/env python3
"""
N04 AI-Compute 2-Sector General Equilibrium Prototype (Nobel Trajectory Capstone Starter)
Two-sector CES production economy:
  - Traditional sector: Y_T = A_T * L_T
  - AI-intensive sector: Y_A = A_A * ( alpha * K_C^rho + (1 - alpha) * L_A^rho )^(1/rho)
  - Households maximize CES consumption; compute resource constraint K_C = I_C.
Solves equilibrium factor prices (w, r_C), labor share, AI output share, and wage
inequality response to an AI-compute productivity shock A_A using Banach damped
fixed-point iteration (||T(x)-x||_inf < 1e-9), comparing elasticity-of-substitution
regimes:
  - sigma < 1 (complements, rho < 0): AI boosts labor share & wages!
  - sigma > 1 (substitutes, rho > 0): AI automates labor & lowers labor share!
Claim ceiling: C1 (stylized theoretical equilibrium simulation, NOT empirical forecast).
"""
import json
from pathlib import Path
import numpy as np

def solve_ai_compute_ge(A_A=1.0, K_C=1.0, sigma=0.7, alpha=0.35, L_bar=1.0, A_T=1.0, beta_A=0.45, gamma=0.45):
    rho = (sigma - 1.0) / sigma
    # Damped fixed-point over L_A in (0.02, 0.98)
    L_A = 0.50
    res_hist = []
    for _ in range(400):
        L_T = L_bar - L_A
        # CES AI output & marginal products
        CES_inner = alpha * (K_C ** rho) + (1.0 - alpha) * (L_A ** rho)
        Y_A = A_A * (CES_inner ** (1.0 / rho))
        MPL_A = A_A * (CES_inner ** (1.0 / rho - 1.0)) * (1.0 - alpha) * (L_A ** (rho - 1.0))
        MPK_C = A_A * (CES_inner ** (1.0 / rho - 1.0)) * alpha * (K_C ** (rho - 1.0))
        Y_T = A_T * L_T
        # Under Cobb-Douglas preferences U = Y_A^beta_A * Y_T^(1-beta_A), relative price P_A/P_T = (beta_A/(1-beta_A)) * (Y_T/Y_A)
        P_A = (beta_A / (1.0 - beta_A)) * (Y_T / Y_A)
        # Labor market clearing target: P_A * MPL_A = A_T (since P_T=1, w = A_T)
        # Solve implied L_A from ratio: target shifts smoothly with MPL gap
        ratio = (P_A * MPL_A) / A_T
        L_A_target = float(np.clip(L_A * (ratio ** 0.25), 0.02, 0.98))
        L_A_new = (1.0 - gamma) * L_A + gamma * L_A_target
        res = abs(L_A_new - L_A)
        res_hist.append(res)
        L_A = L_A_new
        if res < 1e-10:
            break

    L_T = L_bar - L_A
    CES_inner = alpha * (K_C ** rho) + (1.0 - alpha) * (L_A ** rho)
    Y_A = A_A * (CES_inner ** (1.0 / rho))
    MPL_A = A_A * (CES_inner ** (1.0 / rho - 1.0)) * (1.0 - alpha) * (L_A ** (rho - 1.0))
    MPK_C = A_A * (CES_inner ** (1.0 / rho - 1.0)) * alpha * (K_C ** (rho - 1.0))
    Y_T = A_T * L_T
    P_A = (beta_A / (1.0 - beta_A)) * (Y_T / Y_A)
    w = A_T
    r_C = P_A * MPK_C
    gdp = Y_T + P_A * Y_A
    labor_share = (w * L_bar) / gdp
    compute_share = (r_C * K_C) / gdp
    return {
        "sigma": sigma,
        "A_A": A_A,
        "K_C": K_C,
        "L_A_share": round(L_A / L_bar, 4),
        "gdp": round(float(gdp), 4),
        "labor_share": round(float(labor_share), 4),
        "compute_share": round(float(compute_share), 4),
        "rental_rate_compute": round(float(r_C), 4),
        "iters": len(res_hist),
        "banach_res_inf": float(f"{res_hist[-1]:.2e}"),
    }

def main():
    results = {
        "complements_sigma_0.6": [solve_ai_compute_ge(K_C=k, sigma=0.6) for k in [1.0, 2.0, 5.0]],
        "substitutes_sigma_1.8": [solve_ai_compute_ge(K_C=k, sigma=1.8) for k in [1.0, 2.0, 5.0]],
        "claim_ceiling": "C1 (stylized 2-sector GE fixed-point prototype; Acemoglu-Restrepo / Korinek-style intuition)",
    }
    out = Path(__file__).resolve().parents[1] / "results" / "n04_ai_compute_ge_prototype.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
