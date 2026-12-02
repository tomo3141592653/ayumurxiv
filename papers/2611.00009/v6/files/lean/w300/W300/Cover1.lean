import W300.Table

namespace Cert300
open Finset

set_option maxRecDepth 1000000 in
theorem cover_nat_1 : ∀ z ∈ Ico 100 200, ∀ s ∈ range 6,
    1000000000 * L ≤ ∑ j ∈ Icc 1 (z/2), Ct (z/j) (s*j%6) * (L/j) := by decide +kernel

end Cert300
