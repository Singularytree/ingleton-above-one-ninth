import Numbers
namespace Advance
open Finset
set_option maxHeartbeats 0
set_option maxRecDepth 8192
def rowCert (d : F) := (∑ i, (ww d i).x) = (md d).x ∧
  ∀ i, test (ww d i) (md d) (qx i) (qx (i-d)) (rx (i+(i-d))) total cap = true
instance (d : F) : Decidable (rowCert d) := by unfold rowCert; infer_instance
theorem sums : 0 < total.x ∧ 0 < cap.x ∧ (∑ d, (md d).x) = total.x ∧
    (∑ i, (qx i).x) ≤ cap.x ∧ (∑ i, (rx i).x) ≤ cap.x := by decide +kernel
theorem row0 : rowCert 0 := by decide +kernel
theorem row13 : rowCert 13 := by decide +kernel
end Advance
