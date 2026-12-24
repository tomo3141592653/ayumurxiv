import NarainLattice.Converse
import NarainLattice.Ineq

/-!
# One torus related to all the others: `H ≥ n + 3` (Proposition `more` (a))

`hub_heightSq_ge`: for `n ≥ 4`, an indecomposable primitive Lagrangian in which one torus is
related to all the others is a product kernel or has `H² ≥ (n + 3)²`.

`exists_hub_equality`: the normal form with `u = e`, `v = f`, `g = 1`, `h = (2, 1, …, 1)`, `b = 0`
has `H² = (n + 3)²`, is indecomposable and is not a product kernel.
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The inequality behind `hub_heightSq_ge`.  `a_j = |v_j|²` is `1` or at least `2`,
`s_j = h_j²`. -/
theorem hub_ineq (a s : ι → ℝ) (G : ℝ) (ha : ∀ j, 1 ≤ a j) (hs : ∀ j, 1 ≤ s j)
    (hn : 4 ≤ Fintype.card ι) (hG : 1 ≤ G) (hint : ∀ j, a j = 1 ∨ 2 ≤ a j)
    (hns : 2 ≤ G ∨ ∃ o, 4 ≤ s o) :
    ((Fintype.card ι : ℝ) + 3) ^ 2 ≤ (∏ j, a j) * (G * ∑ j, s j / a j) ^ 2 := by
  have hpos : ∀ j, 0 < a j := fun j => lt_of_lt_of_le one_pos (ha j)
  have hn' : (4 : ℝ) ≤ Fintype.card ι := by exact_mod_cast hn
  have hterm : ∀ j, 1 / a j ≤ s j / a j := fun j => by
    have := hs j; have := hpos j; gcongr
  rcases hns with hG2 | ⟨o, ho⟩
  · have h1 := prod_mul_sq_sum_inv_ge Finset.univ a (fun j _ => ha j)
      (by rw [Finset.card_univ]; omega)
    rw [Finset.card_univ] at h1
    have hS0 : 0 ≤ ∑ j, 1 / a j := Finset.sum_nonneg fun j _ => by
      have := hpos j; positivity
    have hle : ∑ j, 1 / a j ≤ ∑ j, s j / a j := Finset.sum_le_sum fun j _ => hterm j
    have hP : 0 < ∏ j, a j := Finset.prod_pos fun j _ => hpos j
    have h2 : 2 * ∑ j, 1 / a j ≤ G * ∑ j, s j / a j := by nlinarith
    have h3 : (2 * ∑ j, 1 / a j) ^ 2 ≤ (G * ∑ j, s j / a j) ^ 2 :=
      pow_le_pow_left₀ (by positivity) h2 2
    calc ((Fintype.card ι : ℝ) + 3) ^ 2 ≤ 4 * (Fintype.card ι : ℝ) ^ 2 := by nlinarith
      _ ≤ 4 * ((∏ j, a j) * (∑ j, 1 / a j) ^ 2) := by linarith
      _ = (∏ j, a j) * (2 * ∑ j, 1 / a j) ^ 2 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left h3 hP.le
  · set T := Finset.univ.erase o with hT
    set Q := ∏ j ∈ T, a j with hQ
    set σ := ∑ j ∈ T, 1 / a j with hσ
    have e1 : ∏ j, a j = a o * Q := (Finset.mul_prod_erase _ _ (Finset.mem_univ o)).symm
    have e2 : ∑ j, s j / a j = s o / a o + ∑ j ∈ T, s j / a j :=
      (Finset.add_sum_erase _ _ (Finset.mem_univ o)).symm
    have hcT : T.card = Fintype.card ι - 1 := by
      rw [hT, Finset.card_erase_of_mem (Finset.mem_univ o), Finset.card_univ]
    have hc : (T.card : ℝ) = (Fintype.card ι : ℝ) - 1 := by
      rw [hcT, Nat.cast_sub (by omega)]; simp
    have hY := prod_mul_sum_inv_ge T a (fun j _ => ha j)
    have hX := prod_mul_sq_sum_inv_ge T a (fun j _ => ha j) (by omega)
    rw [hc] at hY hX
    have hQ1 : 1 ≤ Q := Finset.one_le_prod₀ fun j _ => ha j
    have hσ0 : 0 ≤ σ := Finset.sum_nonneg fun j _ => by
      have := hpos j; positivity
    have hle : σ ≤ ∑ j ∈ T, s j / a j := Finset.sum_le_sum fun j _ => hterm j
    have hao := hpos o
    have h4 : 4 / a o ≤ s o / a o := by gcongr
    have h40 : 0 ≤ 4 / a o + σ := by positivity
    have hlow : 4 / a o + σ ≤ G * ∑ j, s j / a j := by
      rw [e2]
      have hX0 : 0 ≤ s o / a o + ∑ j ∈ T, s j / a j := by linarith
      nlinarith [mul_nonneg (sub_nonneg.2 hG) hX0]
    have hsq : (4 / a o + σ) ^ 2 ≤ (G * ∑ j, s j / a j) ^ 2 := pow_le_pow_left₀ h40 hlow 2
    have hexp : a o * Q * (4 / a o + σ) ^ 2 =
        Q * (16 / a o) + 8 * (Q * σ) + a o * (Q * σ ^ 2) := by
      have := hao.ne'
      field_simp
      ring
    have h160 : 0 ≤ 16 / a o := by positivity
    have hm : ((Fintype.card ι : ℝ) - 1) ^ 2 + 16 ≤
        16 / a o + a o * ((Fintype.card ι : ℝ) - 1) ^ 2 := by
      rcases hint o with h1 | h2
      · rw [h1, div_one, one_mul]; linarith
      · have h16 : 24 - 8 * a o ≤ 16 / a o := by
          rw [le_div_iff₀ hao]
          nlinarith [mul_nonneg (sub_nonneg.2 (ha o)) (sub_nonneg.2 h2)]
        have h9 : (8 : ℝ) ≤ ((Fintype.card ι : ℝ) - 1) ^ 2 := by nlinarith
        nlinarith [mul_nonneg (sub_nonneg.2 (ha o)) (sub_nonneg.2 h9)]
    have hP : 0 ≤ a o * Q := by positivity
    calc ((Fintype.card ι : ℝ) + 3) ^ 2
        = ((Fintype.card ι : ℝ) - 1) ^ 2 + 16 + 8 * ((Fintype.card ι : ℝ) - 1) := by ring
      _ ≤ 16 / a o + 8 * ((Fintype.card ι : ℝ) - 1) + a o * ((Fintype.card ι : ℝ) - 1) ^ 2 := by
          linarith
      _ ≤ Q * (16 / a o) + 8 * (Q * σ) + a o * (Q * σ ^ 2) := by
          have i1 : 16 / a o ≤ Q * (16 / a o) := le_mul_of_one_le_left h160 hQ1
          have i2 : a o * ((Fintype.card ι : ℝ) - 1) ^ 2 ≤ a o * (Q * σ ^ 2) :=
            mul_le_mul_of_nonneg_left hX hao.le
          linarith
      _ = a o * Q * (4 / a o + σ) ^ 2 := hexp.symm
      _ ≤ a o * Q * (G * ∑ j, s j / a j) ^ 2 := mul_le_mul_of_nonneg_left hsq hP
      _ = _ := by rw [e1]

/-- **Proposition `more` (a), the bound.**  For `n ≥ 4`, an indecomposable primitive Lagrangian in
which one torus is related to all the others is a product kernel or has `H² ≥ (n + 3)²`. -/
theorem hub_heightSq_ge {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι) (o : ι)
    (hrel : ∀ k, k ≠ o → Related L o k) :
    IsProductKernel L ∨ ∀ β : Basis ι ℤ L,
      ((Fintype.card ι : ℝ) + 3) ^ 2 ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨u, v, g, h, b, huv, hh, hg, hgcd, rfl⟩ := exists_normalForm hL hi o hrel
  by_cases hc : g = 1 ∧ ∀ j, h j ^ 2 = 1
  · obtain ⟨rfl, hc⟩ := hc
    exact Or.inl (isProductKernel_normalForm huv hc)
  right
  intro β
  have hv : ∀ j, v j ≠ 0 := by
    intro j h0; have := huv j; rw [h0, pr_zero_right] at this; exact zero_ne_one this
  have hpos : ∀ j, 1 ≤ h j ^ 2 := fun j => by
    have := hh j; have : 0 < h j ^ 2 := by positivity
    omega
  refine le_trans (hub_ineq (fun j => Complex.normSq (toC (v j))) (fun j => (h j : ℝ) ^ 2) g
    (fun j => one_le_normSq_toC (hv j)) ?_ hn (by exact_mod_cast hg) ?_ ?_)
    (heightSq_ge huv hh (by omega) hgcd β)
  · intro j
    exact_mod_cast hpos j
  · intro j
    have h1 := one_le_normSq_toC (hv j)
    rw [normSq_toC] at h1 ⊢
    have h1' : (1 : ℤ) ≤ (v j).1 ^ 2 + (v j).2 ^ 2 := by exact_mod_cast h1
    rcases le_or_gt 2 ((v j).1 ^ 2 + (v j).2 ^ 2) with e | e
    · right; exact_mod_cast e
    · left
      have : (v j).1 ^ 2 + (v j).2 ^ 2 = 1 := le_antisymm (by linarith) h1'
      exact_mod_cast this
  · by_cases hg2 : 2 ≤ g
    · left; exact_mod_cast hg2
    · right
      have hg1 : g = 1 := by omega
      by_contra hno
      push Not at hno
      apply hc
      refine ⟨hg1, fun j => ?_⟩
      have h2 : h j ^ 2 < 4 := by exact_mod_cast hno j
      have l1 : -2 < h j := by nlinarith
      have l2 : h j < 2 := by nlinarith
      have h3 := hh j
      have : h j = -1 ∨ h j = 1 := by omega
      rcases this with e | e <;> rw [e] <;> norm_num

/-- **Proposition `more` (a), equality.**  The normal form with `u = e`, `v = f`, `g = 1`,
`h = (2, 1, …, 1)`, `b = 0` is an indecomposable primitive Lagrangian in which one torus is related
to all the others, it is not a product kernel, and `H² = (n + 3)²`. -/
theorem exists_hub_equality (hn : 3 ≤ Fintype.card ι) :
    ∃ L : Submodule ℤ (ι → ℤ × ℤ), IsPrimLagrangian L ∧ Indecomposable L ∧
      (∃ o, ∀ k, k ≠ o → Related L o k) ∧ ¬ IsProductKernel L ∧
      ∀ β : Basis ι ℤ L, heightSq (fun i => (β i : ι → ℤ × ℤ)) = ((Fintype.card ι : ℝ) + 3) ^ 2 := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨o, k, hko⟩ : ∃ o k : ι, k ≠ o := by
    obtain ⟨o, k, h⟩ := exists_pair_ne ι
    exact ⟨o, k, h.symm⟩
  let u : ι → ℤ × ℤ := fun _ => (1, 0)
  let v : ι → ℤ × ℤ := fun _ => (0, 1)
  let h : ι → ℤ := fun j => if j = o then 2 else 1
  let b : ι → ℤ := fun _ => 0
  have huv : ∀ j, pr (u j) (v j) = 1 := fun j => by simp [u, v, pr]
  have hh : ∀ j, h j ≠ 0 := fun j => by by_cases e : j = o <;> simp [h, e]
  have hgcd : Finset.univ.gcd h = 1 := by
    have h1 : Finset.univ.gcd h ∣ h k := Finset.gcd_dvd (Finset.mem_univ k)
    have h2 : h k = 1 := by simp [h, hko]
    rw [h2] at h1
    exact Int.eq_one_of_dvd_one (Int.nonneg_of_normalize_eq_self Finset.normalize_gcd) h1
  have hcop : IsCoprime (1 : ℤ) (∑ j, b j * h j) := isCoprime_one_left
  have hz : ∑ j, h j * (Pi.single k 1 : ι → ℤ) j = 1 := by
    simp [Pi.single_apply, h, hko]
  refine ⟨normalForm u v 1 h b, isPrimLagrangian_normalForm huv hh one_ne_zero hgcd hcop,
    indecomposable_normalForm huv hh one_ne_zero hgcd hcop, ⟨o, fun k' hk' => ?_⟩, ?_, ?_⟩
  · refine ⟨_, related_vec_mem (u := u) (v := v) (g := 1) (h := h) (b := b) (Ne.symm hk'), ?_, ?_⟩
    · intro h0
      have := congrFun h0 k'
      simp [hk', h, v] at this
    · intro i h1 h2
      simp [h1, h2]
  · rw [isProductKernel_normalForm_iff (by omega) huv hh le_rfl hgcd]
    rintro ⟨-, h1⟩
    have := h1 o
    simp [h] at this
  · intro β
    have hv : ∀ j, v j ≠ 0 := fun j => by simp [v]
    rw [heightSq_eq_of_basis β (nfBasis (b := b) huv hh one_ne_zero hz)]
    simp only [nfBasis_apply]
    rw [heightSq, det_nfBasis hv hz]
    have e1 : ∀ j, toC (v j) = 1 := fun j => by apply Complex.ext <;> simp [toC, v]
    have e2 : ∀ j, toC (u j) = Complex.I := fun j => by apply Complex.ext <;> simp [toC, u]
    have e3 : ∑ j, (h j : ℂ) ^ 2 = (Fintype.card ι : ℂ) + 3 := by
      have : ∀ j, (h j : ℂ) ^ 2 = 1 + if j = o then 3 else 0 := fun j => by
        (by_cases e : j = o <;> simp [h, e]); norm_num
      simp [this, Finset.sum_add_distrib]
    have e4 : ∑ j, ((b j : ℂ) * (h j : ℂ)) = 0 := by simp [b]
    simp only [e1, e2, div_one, Finset.prod_const_one, one_mul, ← Finset.sum_mul, e3, e4,
      zero_add, Int.cast_one]
    rw [map_mul, Complex.normSq_I, mul_one,
      show ((Fintype.card ι : ℂ) + 3) = (((Fintype.card ι : ℝ) + 3 : ℝ) : ℂ) by push_cast; rfl,
      Complex.normSq_ofReal]
    ring

end NarainLattice
