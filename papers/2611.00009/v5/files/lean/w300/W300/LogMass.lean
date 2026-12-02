import W300.Table

namespace Cert300
open Finset

/-- A rational upper bound for `log ((z+1)/z)`: 20 terms of `-log (1 - x)`, `x = 1/(z+1)`,
plus the geometric tail. -/
def u (z : ℕ) : ℚ :=
  ∑ i ∈ range 20, (1/((z:ℚ)+1))^(i+1)/(i+1) + (1/((z:ℚ)+1))^21/(1 - 1/((z:ℚ)+1))

theorem log_le_u {z : ℕ} (hz : 1 ≤ z) : Real.log (((z:ℝ)+1)/z) ≤ (u z : ℝ) := by
  have tR : (1:ℝ) ≤ z := by exact_mod_cast hz
  set x : ℝ := 1/((z:ℝ)+1) with hx
  have x0 : 0 < x := by positivity
  have x1 : x < 1 := by rw [hx, div_lt_one (by positivity)]; linarith
  have hax : |x| = x := abs_of_pos x0
  have h := Real.abs_log_sub_add_sum_range_le (show |x| < 1 by rw [hax]; exact x1) 20
  rw [hax] at h
  have e1 : 1 - x = (z:ℝ)/((z:ℝ)+1) := by rw [hx]; field_simp; ring
  have e2 : Real.log (1 - x) = - Real.log (((z:ℝ)+1)/z) := by
    rw [e1, ← Real.log_inv, inv_div]
  rw [e2] at h
  have h' := (abs_le.mp h).1
  have hu : (u z : ℝ) = ∑ i ∈ range 20, x^(i+1)/(i+1) + x^21/(1 - x) := by
    simp only [u, hx]; push_cast; ring
  rw [hu]
  linarith

set_option maxRecDepth 1000000 in
theorem log_mass_q : ∑ z ∈ Ico 2 600, ∑ s ∈ range 6, (Ct z s : ℚ) * u z ≤ 6 * 1000000000 := by
  decide +kernel

end Cert300
