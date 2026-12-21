import Lake
open Lake DSL

package «econ_foundations» where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.37.1"

@[default_target]
lean_lib «EconFoundations» where
  srcDir := "lean"

@[default_target]
lean_lib «EconRealTheory» where
  srcDir := "lean"
