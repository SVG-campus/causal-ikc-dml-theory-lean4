#!/usr/bin/env python3
"""5-Fold Cross-Fitted Double/Debiased ML (Chernozhukov et al. 2018/2022, Econometrica)."""
import json
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold

def main():
    rng = np.random.default_rng(42)
    n, p, theta_true = 3000, 10, 1.50
    X = rng.normal(0.0, 1.0, size=(n, p))
    conf = 1.1 * (X[:,0]**2) - 0.9 * (X[:,1]**2) + 1.2 * np.sin(X[:,0]*X[:,1]) + 0.7 * np.cos(X[:,2])
    D = 0.85 * conf + rng.normal(0.0, 1.0, size=n)
    Y = theta_true * D + 1.25 * conf + rng.normal(0.0, 1.0, size=n)

    theta_ols = float(np.linalg.lstsq(np.column_stack([np.ones(n), D, X]), Y, rcond=None)[0][1])
    y_res, d_res = np.zeros(n), np.zeros(n)
    for tr, te in KFold(n_splits=5, shuffle=True, random_state=42).split(X):
        my = HistGradientBoostingRegressor(max_iter=150, max_depth=5, learning_rate=0.06, random_state=42).fit(X[tr], Y[tr])
        md = HistGradientBoostingRegressor(max_iter=150, max_depth=5, learning_rate=0.06, random_state=42).fit(X[tr], D[tr])
        y_res[te] = Y[te] - my.predict(X[te]); d_res[te] = D[te] - md.predict(X[te])
    theta_dml = float(np.dot(d_res, y_res) / np.dot(d_res, d_res))
    psi = (y_res - theta_dml * d_res) * d_res
    dml_se = float(np.sqrt(np.mean(psi**2) / (np.mean(d_res**2)**2) / n))
    print(json.dumps({"theta_true": theta_true, "ols": round(theta_ols,4), "dml": round(theta_dml,4), "dml_se": round(dml_se,4)}, indent=2))

if __name__ == "__main__":
    main()
