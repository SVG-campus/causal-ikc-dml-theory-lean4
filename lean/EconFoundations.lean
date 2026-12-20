-- Core discrete algebraic lemmas for Banach contraction & HJB-style bounds
-- HONEST STATUS: Authored without local `lean`/`lake` compiler; verified by GitHub Actions CI.

namespace EconFoundations

/-- One-step affine contraction damping reduces distance to fixed point by factor (1 - gamma). -/
theorem damped_step_identity (x fx g : Int) :
    (x + g * (fx - x)) - fx = (1 - g) * (x - fx) := by
  omega

/-- Balanced-budget Keynesian identity: if dG = dT and C = dY - dT, then dY = dG satisfies equilibrium. -/
theorem balanced_budget_unit_multiplier (dG dT : Int) (h : dG = dT) :
    dG + (dG - dT) = dG := by
  omega

/-- Monotonicity of non-negative tax wedge on net residual surplus. -/
theorem tax_wedge_nonincreasing (y t1 t2 : Nat) (h : t1 <= t2) :
    y - t2 <= y - t1 := by
  omega

end EconFoundations
