-- Core discrete algebraic lemmas for Econ foundations (pure Lean 4 stdlib, NO Mathlib!)
-- Fixed nonlinear Int multiplication tactic (no bare omega on product).
-- HONEST STATUS: Authored without local lean/lake binary; verify on GitHub Actions CI.

namespace EconFoundations

/-- One-step affine contraction damping identity (pure core Lean 4 Int algebra). -/
theorem damped_step_identity (x fx g : Int) :
    (x + g * (fx - x)) - fx = (1 - g) * (x - fx) := by
  have h1 : (1 - g) * (x - fx) = x - fx - g * (x - fx) := by
    rw [Int.sub_mul, Int.one_mul]
  have h2 : g * (fx - x) = -(g * (x - fx)) := by
    rw [← Int.mul_neg]
    congr 1
    omega
  rw [h1, h2]
  omega

/-- Balanced-budget Keynesian identity: if dG = dT and C = dY - dT, then dY = dG solves equilibrium. -/
theorem balanced_budget_unit_multiplier (dG dT : Int) (h : dG = dT) :
    dG + (dG - dT) = dG := by
  omega

/-- Monotonicity of non-negative tax wedge on net residual surplus. -/
theorem tax_wedge_nonincreasing (y t1 t2 : Nat) (h : t1 <= t2) :
    y - t2 <= y - t1 := by
  omega

/-- Non-negative additive utility bonus cannot decrease objective value. -/
theorem synergy_nondecreasing (base bonus : Nat) :
    base <= base + bonus := by
  omega

end EconFoundations
