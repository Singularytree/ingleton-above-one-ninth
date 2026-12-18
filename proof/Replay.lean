import Lean
import Lean.Replay
open Lean
/-- Replay this project's declarations in a fresh imported environment. -/
def main : IO Unit := do
  initSearchPath (← findSysroot)
  let (md, _) ← readModuleData "IngletonStrong.olean"
  let base ← importModules md.imports {} 0
  let mut cs : Std.HashMap Name ConstantInfo := {}
  for c in md.constants do
    if c.isAxiom then throw (IO.userError s!"unexpected axiom {c.name}")
    cs := cs.insert c.name c
  let top := `Advance.finite_strong
  if (base.find? top).isSome then throw (IO.userError "theorem already in base")
  let checked ← Environment.replay cs base
  if (checked.find? top).isNone then throw (IO.userError "theorem missing")
  IO.println s!"PASS kernel replay of {top} (module contains {cs.size} declarations)"
