import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Tactic

/-!
# Two inequalities for real numbers `a_i ≥ 1`

For a finite set `T` of size `t` and `a_i ≥ 1`:

* `prod_mul_sum_inv_ge`: `(∏ a_i) (∑ 1 / a_i) ≥ t`;
* `prod_mul_sq_sum_inv_ge`: `(∏ a_i) (∑ 1 / a_i)² ≥ t²` if `t ≥ 2`.

They replace the inequality of arithmetic and geometric means in Section 7.
-/

namespace NarainLattice

variable {α : Type*}

theorem prod_mul_sum_inv_ge (T : Finset α) (a : α → ℝ) (ha : ∀ i ∈ T, 1 ≤ a i) :
    (T.card : ℝ) ≤ (∏ i ∈ T, a i) * ∑ i ∈ T, 1 / a i := by
  classical
  rw [Finset.mul_sum, Finset.card_eq_sum_ones, Nat.cast_sum]
  refine Finset.sum_le_sum fun i hi => ?_
  have hpos : 0 < a i := lt_of_lt_of_le one_pos (ha i hi)
  have hq : 1 ≤ ∏ k ∈ T.erase i, a k :=
    Finset.one_le_prod₀ fun k hk => ha k (Finset.mem_of_mem_erase hk)
  rw [← Finset.mul_prod_erase _ _ hi]
  have : a i * (∏ k ∈ T.erase i, a k) * (1 / a i) = ∏ k ∈ T.erase i, a k := by
    have := hpos.ne'
    field_simp
  rw [this]
  simpa using hq

/-- For two different indices the product divided by `a_i a_k` is at least `1`. -/
theorem one_le_prod_mul_inv_mul_inv (T : Finset α) (a : α → ℝ) (ha : ∀ i ∈ T, 1 ≤ a i)
    {i k : α} (hi : i ∈ T) (hk : k ∈ T) (hik : k ≠ i) :
    1 ≤ (∏ l ∈ T, a l) * (1 / a i * (1 / a k)) := by
  classical
  have hpi : 0 < a i := lt_of_lt_of_le one_pos (ha i hi)
  have hpk : 0 < a k := lt_of_lt_of_le one_pos (ha k hk)
  have hk' : k ∈ T.erase i := Finset.mem_erase.2 ⟨hik, hk⟩
  have hq : 1 ≤ ∏ l ∈ (T.erase i).erase k, a l :=
    Finset.one_le_prod₀ fun l hl =>
      ha l (Finset.mem_of_mem_erase (Finset.mem_of_mem_erase hl))
  rw [← Finset.mul_prod_erase _ _ hi, ← Finset.mul_prod_erase _ _ hk']
  have : a i * (a k * ∏ l ∈ (T.erase i).erase k, a l) * (1 / a i * (1 / a k)) =
      ∏ l ∈ (T.erase i).erase k, a l := by
    have := hpi.ne'
    have := hpk.ne'
    field_simp
  rw [this]
  exact hq

theorem prod_mul_sq_sum_inv_ge (T : Finset α) (a : α → ℝ) (ha : ∀ i ∈ T, 1 ≤ a i)
    (ht : 2 ≤ T.card) :
    (T.card : ℝ) ^ 2 ≤ (∏ i ∈ T, a i) * (∑ i ∈ T, 1 / a i) ^ 2 := by
  classical
  set P := ∏ i ∈ T, a i with hP
  set S := ∑ i ∈ T, 1 / a i with hS
  set S2 := ∑ i ∈ T, (1 / a i) ^ 2 with hS2
  have hP0 : 0 < P := Finset.prod_pos fun i hi => lt_of_lt_of_le one_pos (ha i hi)
  -- Cauchy–Schwarz
  have hcs : S ^ 2 ≤ T.card * S2 := sq_sum_le_card_mul_sum_sq
  -- the off-diagonal terms
  have hoff : S ^ 2 - S2 = ∑ i ∈ T, ∑ k ∈ T.erase i, 1 / a i * (1 / a k) := by
    have h1 : ∀ i ∈ T, ∑ k ∈ T.erase i, 1 / a i * (1 / a k) = 1 / a i * S - (1 / a i) ^ 2 := by
      intro i hi
      rw [← Finset.mul_sum, hS, ← Finset.add_sum_erase _ _ hi]
      ring
    rw [Finset.sum_congr rfl h1, Finset.sum_sub_distrib, ← Finset.sum_mul]
    ring
  have hge : (T.card : ℝ) * ((T.card : ℝ) - 1) ≤ P * (S ^ 2 - S2) := by
    rw [hoff, Finset.mul_sum]
    have hc : ∀ i ∈ T, (T.card : ℝ) - 1 ≤ P * ∑ k ∈ T.erase i, 1 / a i * (1 / a k) := by
      intro i hi
      have hci : ((T.erase i).card : ℝ) = (T.card : ℝ) - 1 := by
        rw [Finset.card_erase_of_mem hi, Nat.cast_sub (by omega)]
        simp
      rw [← hci, Finset.mul_sum, Finset.card_eq_sum_ones, Nat.cast_sum]
      refine Finset.sum_le_sum fun k hk => ?_
      simpa using one_le_prod_mul_inv_mul_inv T a ha hi (Finset.mem_of_mem_erase hk)
        (Finset.ne_of_mem_erase hk)
    calc (T.card : ℝ) * ((T.card : ℝ) - 1) = ∑ _i ∈ T, ((T.card : ℝ) - 1) := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ _ := Finset.sum_le_sum hc
  have ht' : (2 : ℝ) ≤ T.card := by exact_mod_cast ht
  -- `(t - 1) P S² ≥ t P (S² - S2) ≥ t² (t - 1)`
  have h3 : (T.card : ℝ) * (P * (S ^ 2 - S2)) ≤ ((T.card : ℝ) - 1) * (P * S ^ 2) := by
    have : 0 ≤ P * (T.card * S2 - S ^ 2) := mul_nonneg hP0.le (by linarith)
    nlinarith
  have h4 : (T.card : ℝ) * ((T.card : ℝ) * ((T.card : ℝ) - 1)) ≤
      ((T.card : ℝ) - 1) * (P * S ^ 2) :=
    le_trans (mul_le_mul_of_nonneg_left hge (by linarith)) h3
  have h5 : (0 : ℝ) < (T.card : ℝ) - 1 := by linarith
  have h6 : ((T.card : ℝ) - 1) * (T.card : ℝ) ^ 2 ≤ ((T.card : ℝ) - 1) * (P * S ^ 2) := by
    nlinarith
  exact le_of_mul_le_mul_left h6 h5

end NarainLattice
