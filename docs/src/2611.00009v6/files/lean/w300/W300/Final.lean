import W300.Core
import W300.LogMass
import W300.Cover0
import W300.Cover1
import W300.Cover2
import W300.Cover3
import W300.Cover4
import W300.Cover5
import W300.Cover6
import W300.Cover7
import W300.Cover8

namespace Cert300
open Finset

theorem L_dvd : ∀ j ∈ Icc 1 299, j ∣ L := by decide +kernel

theorem cover_nat : ∀ z ∈ Ico 2 600, ∀ s ∈ range 6,
    1000000000 * L ≤ ∑ j ∈ Icc 1 (z/2), Ct (z/j) (s*j%6) * (L/j) := by
  intro z hz
  have h := mem_Ico.mp hz
  if h0 : z < 100 then exact cover_nat_0 z (mem_Ico.mpr ⟨by omega, h0⟩) else
  if h1 : z < 200 then exact cover_nat_1 z (mem_Ico.mpr ⟨by omega, h1⟩) else
  if h2 : z < 300 then exact cover_nat_2 z (mem_Ico.mpr ⟨by omega, h2⟩) else
  if h3 : z < 400 then exact cover_nat_3 z (mem_Ico.mpr ⟨by omega, h3⟩) else
  if h4 : z < 500 then exact cover_nat_4 z (mem_Ico.mpr ⟨by omega, h4⟩) else
  if h5 : z < 525 then exact cover_nat_5 z (mem_Ico.mpr ⟨by omega, h5⟩) else
  if h6 : z < 550 then exact cover_nat_6 z (mem_Ico.mpr ⟨by omega, h6⟩) else
  if h7 : z < 575 then exact cover_nat_7 z (mem_Ico.mpr ⟨by omega, h7⟩) else
  if h8 : z < 600 then exact cover_nat_8 z (mem_Ico.mpr ⟨by omega, h8⟩) else
  omega

theorem cover_real : ∀ z, 2 ≤ z → z < 2*300 → ∀ s < 6,
    1 ≤ ∑ j ∈ Icc 1 (z/2), ((Ct (z/j) (s*j%6) : ℝ) / 1000000000) / j := by
  intro z hz hzK s hs
  have hn := cover_nat z (mem_Ico.mpr ⟨hz, by simpa using hzK⟩) s (mem_range.mpr hs)
  have Lpos : (0:ℝ) < L := by norm_num [L]
  have e : ∑ j ∈ Icc 1 (z/2), ((Ct (z/j) (s*j%6) : ℝ) / 1000000000) / j =
      ((∑ j ∈ Icc 1 (z/2), Ct (z/j) (s*j%6) * (L/j) : ℕ) : ℝ) / (1000000000 * L) := by
    push_cast
    rw [sum_div]
    apply sum_congr rfl
    intro j hj
    have hj' := mem_Icc.mp hj
    have hzQ : z/2 ≤ 299 := by omega
    have hd := L_dvd j (mem_Icc.mpr ⟨hj'.1, by omega⟩)
    rw [Nat.cast_div hd (by exact_mod_cast (show j ≠ 0 by omega))]
    have : (j:ℝ) ≠ 0 := by exact_mod_cast (show j ≠ 0 by omega)
    field_simp
  rw [e, le_div_iff₀ (by positivity), one_mul]
  exact_mod_cast hn

theorem log_mass_real :
    ∑ z ∈ Ico 2 (2*300), (∑ s ∈ range 6, (Ct z s : ℝ) / 1000000000) * Real.log (((z:ℝ)+1)/z)
      ≤ ((6:ℕ):ℝ) := by
  have hq : (∑ z ∈ Ico 2 600, ∑ s ∈ range 6, (Ct z s : ℝ) * (u z : ℝ)) ≤ 6 * 1000000000 := by
    have := log_mass_q
    exact_mod_cast this
  have hI : Ico 2 (2*300) = Ico 2 600 := by norm_num
  rw [hI]
  calc ∑ z ∈ Ico 2 600, (∑ s ∈ range 6, (Ct z s : ℝ) / 1000000000) * Real.log (((z:ℝ)+1)/z)
      ≤ ∑ z ∈ Ico 2 600, (∑ s ∈ range 6, (Ct z s : ℝ) / 1000000000) * (u z : ℝ) := by
        apply sum_le_sum
        intro z hz
        apply mul_le_mul_of_nonneg_left (log_le_u (by have := (mem_Ico.mp hz).1; omega))
        exact sum_nonneg (fun s _ => by positivity)
    _ = (∑ z ∈ Ico 2 600, ∑ s ∈ range 6, (Ct z s : ℝ) * (u z : ℝ)) / 1000000000 := by
        rw [sum_div]
        apply sum_congr rfl
        intro z _
        rw [sum_mul, sum_div]
        apply sum_congr rfl
        intro s _
        ring
    _ ≤ ((6:ℕ):ℝ) := by
        rw [div_le_iff₀ (by norm_num)]; push_cast; linarith

/-- **Cutoff `K ≤ 300`, kernel-checked.** -/
theorem window_le_300 : ∀ K : ℕ, K ≤ 300 → ∀ η : ℝ, 0 < η → ∀ᶠ n : ℕ in Filter.atTop,
    ∀ A : Finset ℕ, A ⊆ Icc 1 n → (A : Set ℕ).Pairwise (fun a b => n < a.lcm b) →
      (∀ a ∈ A, n < K*a) → ∑ a ∈ A, (1:ℝ)/a ≤ 1 + η := by
  intro K hK η hη
  have h := WindowCertQ.window_of_certificate_Q (K := 300) (B := 6) (Q := 2) (by norm_num) (by norm_num)
    (fun z s => (Ct z s : ℝ) / 1000000000) (fun z s => by positivity) cover_real log_mass_real η hη
  filter_upwards [h] with n hn A hA sep cut
  exact hn A hA sep (fun a ha => lt_of_lt_of_le (cut a ha) (Nat.mul_le_mul_right a hK))

end Cert300

#print axioms Cert300.window_le_300
