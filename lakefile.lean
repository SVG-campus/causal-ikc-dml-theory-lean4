import Lake
open Lake DSL

package «econ_foundations» where

@[default_target]
lean_lib «EconFoundations» where
  srcDir := "lean"
