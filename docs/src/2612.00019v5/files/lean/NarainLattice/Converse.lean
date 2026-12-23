import NarainLattice.Height

/-!
# The converse, and the lattice with `H² = 32`

`isPrimLagrangian_normalForm`, `indecomposable_normalForm`: the lattices in normal form are
indecomposable primitive Lagrangians (when `g` and `b · h` are coprime).
`isProductKernel_normalForm_iff`: for `n ≥ 3` such a lattice is a product kernel iff `g = 1` and all
`|h_j| = 1`.  `exists_thirtyTwo`: for `n = 3` the bound `32` is attained outside product kernels.
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
theorem omega_sectionVec {u v : ι → ℤ × ℤ} (huv : ∀ j, pr (u j) (v j) = 1) (g : ℤ)
    (h b y : ι → ℤ) :
    omega (sectionVec u v g h b) (fun j => y j • v j) = g * ∑ j, h j * y j := by
  rw [omega, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [sectionVec, pr_add_left, pr_smul_left, pr_smul_right, pr_self, huv]; ring

theorem isPrimLagrangian_normalForm [Nonempty ι] {u v : ι → ℤ × ℤ} {g : ℤ} {h b : ι → ℤ}
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0)
    (hgcd : Finset.univ.gcd h = 1) (hcop : IsCoprime g (∑ j, b j * h j)) :
    IsPrimLagrangian (normalForm u v g h b) := by
  obtain ⟨z, hz⟩ := Finset.gcd_eq_sum_mul Finset.univ h
  rw [hgcd] at hz
  refine ⟨?_, ?_, ?_⟩
  · intro x hx y hy
    obtain ⟨m, s, hs, rfl⟩ := mem_normalForm.1 hx
    obtain ⟨m', s', hs', rfl⟩ := mem_normalForm.1 hy
    have h0 : omega (fun j => s j • v j) (fun j => s' j • v j) = 0 := by
      simp [omega, pr_smul_left, pr_smul_right, -zsmul_eq_mul]
    rw [omega_add_left, omega_add_right, omega_add_right, omega_smul_left, omega_smul_right,
      omega_self, omega_smul_left, omega_sectionVec huv, hs', omega_smul_right, omega_comm _
      (sectionVec u v g h b), omega_sectionVec huv, hs, h0]
    ring
  · intro k x hk hx
    obtain ⟨m, y, hy, e⟩ := mem_normalForm.1 hx
    have hP : ∀ j, k * pr (x j) (v j) = m * (g * h j) := by
      intro j
      have := congrArg (fun x : ι → ℤ × ℤ => pr (x j) (v j)) e
      simp only [Pi.add_apply, Pi.smul_apply, sectionVec, pr_add_left, pr_smul_left, pr_self,
        huv] at this
      linear_combination this
    have hQ : ∀ j, k * pr (u j) (x j) = m * b j + y j := by
      intro j
      have := congrArg (fun x : ι → ℤ × ℤ => pr (u j) (x j)) e
      simp only [Pi.add_apply, Pi.smul_apply, sectionVec, pr_add_right, pr_smul_right, pr_self,
        huv] at this
      linear_combination this
    have h1 : k * ∑ j, z j * pr (x j) (v j) = m * g := by
      have : ∀ j, k * (z j * pr (x j) (v j)) = m * g * (h j * z j) := fun j => by
        linear_combination z j * hP j
      rw [Finset.mul_sum, Finset.sum_congr rfl fun j _ => this j, ← Finset.mul_sum, ← hz, mul_one]
    have h2 : k * ∑ j, h j * pr (u j) (x j) = m * ∑ j, b j * h j := by
      have : ∀ j, k * (h j * pr (u j) (x j)) = m * (b j * h j) + h j * y j := fun j => by
        linear_combination h j * hQ j
      rw [Finset.mul_sum, Finset.sum_congr rfl fun j _ => this j, Finset.sum_add_distrib, hy,
        ← Finset.mul_sum, add_zero]
    obtain ⟨s, t, hst⟩ := hcop
    obtain ⟨m', hm'⟩ : ∃ m', m = k * m' :=
      ⟨s * ∑ j, z j * pr (x j) (v j) + t * ∑ j, h j * pr (u j) (x j), by
        linear_combination (-s) * h1 - t * h2 - m * hst⟩
    have hy' : ∀ j, y j = k * (pr (u j) (x j) - m' * b j) := fun j => by
      linear_combination (-1 : ℤ) * hQ j - b j * hm'
    refine mem_normalForm.2 ⟨m', fun j => pr (u j) (x j) - m' * b j, ?_, ?_⟩
    · apply mul_left_cancel₀ hk
      rw [mul_zero, ← hy, Finset.mul_sum]
      exact Finset.sum_congr rfl fun j _ => by rw [hy' j]; ring
    · funext j
      have hp : pr (x j) (v j) = m' * (g * h j) := by
        apply mul_left_cancel₀ hk; rw [hP j, hm']; ring
      have := eq_of_marking (huv j) (x j)
      rw [hp] at this
      simp only [Pi.add_apply, Pi.smul_apply, sectionVec, smul_add, smul_smul, sub_smul]
      rw [mul_smul, mul_smul] at this
      nth_rewrite 1 [this]
      rw [mul_smul, mul_smul]
      abel
  · exact Module.finrank_eq_card_basis (nfBasis huv hh hg hz.symm)

omit [DecidableEq ι] in
theorem related_vec_mem [DecidableEq ι] {u v : ι → ℤ × ℤ} {g : ℤ} {h b : ι → ℤ} {j k : ι}
    (hjk : j ≠ k) :
    Pi.single j (h k • v j) + Pi.single k (-(h j) • v k) ∈ normalForm u v g h b := by
  refine mem_normalForm.2 ⟨0, Pi.single j (h k) + Pi.single k (-(h j)), ?_, ?_⟩
  · simp only [Pi.add_apply, mul_add, Finset.sum_add_distrib, Pi.single_apply, mul_ite, mul_zero,
      Finset.sum_ite_eq', Finset.mem_univ, if_true]
    ring
  · funext i
    rw [zero_smul, zero_add]
    simp only [Pi.add_apply]
    by_cases h1 : i = j
    · subst h1; simp [hjk]
    · by_cases h2 : i = k
      · subst h2; simp [h1]
      · simp [h1, h2]

theorem indecomposable_normalForm [Nonempty ι] {u v : ι → ℤ × ℤ} {g : ℤ} {h b : ι → ℤ}
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0)
    (hgcd : Finset.univ.gcd h = 1) (hcop : IsCoprime g (∑ j, b j * h j)) :
    Indecomposable (normalForm u v g h b) := by
  classical
  rintro A ⟨j, hj⟩ ⟨k, hk⟩ hs
  have hjk : j ≠ k := by rintro rfl; exact hk hj
  have hL := isPrimLagrangian_normalForm huv hh hg hgcd hcop
  have h1 := (splitAcross_iff _ _).1 hs _ (related_vec_mem (u := u) (v := v) (g := g) (b := b) hjk)
  have h2 : sectionVec u v g h b ∈ normalForm u v g h b :=
    mem_normalForm.2 ⟨1, 0, by simp, by funext i; simp⟩
  have h3 := hL.isotropic _ h2 _ h1
  have e : restrict A (Pi.single j (h k • v j) + Pi.single k (-(h j) • v k)) =
      Pi.single j (h k • v j) := by
    funext i
    by_cases h1 : i = j
    · subst h1; simp [restrict, hj, hjk]
    · by_cases h2 : i = k
      · subst h2
        have : i ∉ A := hk
        rw [Pi.single_eq_of_ne ‹¬i = j›]; simp [restrict, this]
      · simp [restrict, h1, h2]
  rw [e, omega_single_right, sectionVec, pr_add_left, pr_smul_left, pr_smul_right, huv,
    pr_smul_left, pr_smul_right, pr_self] at h3
  have : g * h j * h k = 0 := by linear_combination h3
  exact mul_ne_zero (mul_ne_zero hg (hh j)) (hh k) this

/-- For `n ≥ 3`: product kernels are exactly the normal forms with `g = 1`, `|h_j| = 1`. -/
theorem isProductKernel_normalForm_iff (hn : 2 < Fintype.card ι) {u v : ι → ℤ × ℤ} {g : ℤ}
    {h b : ι → ℤ} (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : 1 ≤ g)
    (hgcd : Finset.univ.gcd h = 1) :
    IsProductKernel (normalForm u v g h b) ↔ g = 1 ∧ ∀ j, h j ^ 2 = 1 := by
  constructor
  swap
  · rintro ⟨rfl, h1⟩; exact isProductKernel_normalForm huv h1
  rintro ⟨l, m, hlm, hK⟩
  -- the direction `m_j` is `± v_j`, and `h_j y_j + h_k y_k = 0`
  have key : ∀ j k, j ≠ k → ∃ y y' : ℤ, m j = y • v j ∧ -m k = y' • v k ∧
      h j * y + h k * y' = 0 := by
    intro j k hjk
    have hmem : Pi.single j (m j) + Pi.single k (-m k) ∈ normalForm u v g h b := by
      rw [hK, productKernel]
      refine Submodule.mem_sup_right ⟨Pi.single j 1 + Pi.single k (-1), ?_, ?_⟩
      · simp [Finset.sum_add_distrib]
      · funext i
        simp only [Pi.add_apply]
        by_cases h1 : i = j
        · subst h1; simp [hjk]
        · by_cases h2 : i = k
          · subst h2; simp [h1]
          · simp [h1, h2]
    obtain ⟨i, hi⟩ : ∃ i, i ∉ ({j, k} : Finset ι) := by
      by_contra! hc
      have := Finset.card_le_card (fun i _ => hc i : Finset.univ ⊆ ({j, k} : Finset ι))
      rw [Finset.card_univ] at this
      have := Finset.card_le_two (a := j) (b := k)
      omega
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
    obtain ⟨t, y, hy, e⟩ := mem_normalForm.1 hmem
    have hi1 := congrFun e i
    simp only [Pi.add_apply, Pi.smul_apply, Pi.single_eq_of_ne hi.1, Pi.single_eq_of_ne hi.2,
      add_zero, sectionVec] at hi1
    have ht : t = 0 := by
      have := congrArg (fun x => pr x (v i)) hi1
      simp only [pr_zero_left, pr_add_left, pr_smul_left, pr_self, huv] at this
      have : t * (g * h i) = 0 := by linear_combination -this
      exact (mul_eq_zero.1 this).resolve_right (mul_ne_zero (by omega) (hh i))
    subst ht
    rw [zero_smul, zero_add] at e
    have hy0 : ∀ i, i ≠ j → i ≠ k → y i = 0 := by
      intro i h1 h2
      have := congrArg (fun x : ι → ℤ × ℤ => pr (u i) (x i)) e
      simp only [Pi.add_apply, Pi.single_eq_of_ne h1, Pi.single_eq_of_ne h2, add_zero,
        pr_zero_right, pr_smul_right, huv, mul_one] at this
      exact this.symm
    refine ⟨y j, y k, ?_, ?_, ?_⟩
    · have := congrFun e j; simpa [Pi.single_eq_of_ne hjk, -zsmul_eq_mul] using this
    · have := congrFun e k
      simpa [Pi.single_eq_of_ne hjk.symm, -zsmul_eq_mul] using this
    · rw [← hy, ← Finset.sum_subset (Finset.subset_univ {j, k}), Finset.sum_pair hjk]
      intro i _ hi
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
      rw [hy0 i hi.1 hi.2, mul_zero]
  have hdvd : ∀ j k, h j ∣ h k := by
    intro j k
    by_cases hjk : j = k
    · rw [hjk]
    obtain ⟨y, y', -, h2, h3⟩ := key j k hjk
    have hu : y' * (-pr (l k) (v k)) = 1 := by
      have := hlm k
      rw [← neg_neg (m k), h2, ← neg_smul, pr_smul_right] at this
      linear_combination this
    exact ⟨y * pr (l k) (v k), by linear_combination (-(h k)) * hu - pr (l k) (v k) * h3⟩
  have hunit : ∀ j, h j ^ 2 = 1 := by
    intro j
    have : h j ∣ 1 := by rw [← hgcd]; exact Finset.dvd_gcd fun k _ => hdvd j k
    rcases Int.isUnit_iff.1 (isUnit_of_dvd_one this) with e | e <;> rw [e] <;> norm_num
  refine ⟨?_, hunit⟩
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
  obtain ⟨j, k, hjk⟩ := exists_pair_ne ι
  obtain ⟨y, -, h1, -, -⟩ := key j k hjk
  have hl : l ∈ normalForm u v g h b := by
    rw [hK, productKernel]; exact Submodule.mem_sup_left (Submodule.mem_span_singleton_self l)
  obtain ⟨t, y', -, e⟩ := mem_normalForm.1 hl
  have h4 := hlm j
  rw [h1, e] at h4
  simp only [Pi.add_apply, Pi.smul_apply, sectionVec, pr_add_left, pr_smul_left, pr_smul_right,
    pr_self, huv] at h4
  have : g ∣ 1 := ⟨t * h j * y, by linear_combination -h4⟩
  exact Int.eq_one_of_dvd_one (by omega) this

/-- **Corollary 13, sharpness.**  An indecomposable primitive Lagrangian on three tori which is not
a product kernel and has `H² = 32`. -/
theorem exists_thirtyTwo : ∃ L : Submodule ℤ (Fin 3 → ℤ × ℤ), IsPrimLagrangian L ∧
    Indecomposable L ∧ ¬ IsProductKernel L ∧
    ∀ β : Basis (Fin 3) ℤ L, heightSq (fun i => (β i : Fin 3 → ℤ × ℤ)) = 32 := by
  let u : Fin 3 → ℤ × ℤ := ![(1, 0), (1, 0), (1, 0)]
  let v : Fin 3 → ℤ × ℤ := ![(1, 1), (0, 1), (0, 1)]
  let h : Fin 3 → ℤ := ![2, 1, 1]
  let b : Fin 3 → ℤ := ![-1, 0, 0]
  let z : Fin 3 → ℤ := ![0, 1, 0]
  have huv : ∀ j, pr (u j) (v j) = 1 := by decide
  have hh : ∀ j, h j ≠ 0 := by decide
  have hz : ∑ j, h j * z j = 1 := by decide
  have hgcd : Finset.univ.gcd h = 1 := by decide
  have hcop : IsCoprime (1 : ℤ) (∑ j, b j * h j) := isCoprime_one_left
  have hP := isPrimLagrangian_normalForm huv hh one_ne_zero hgcd hcop
  refine ⟨normalForm u v 1 h b, hP, indecomposable_normalForm huv hh one_ne_zero hgcd hcop, ?_, ?_⟩
  · rw [isProductKernel_normalForm_iff (by simp) huv hh le_rfl hgcd]
    rintro ⟨-, h1⟩
    exact absurd (h1 0) (by decide)
  · intro β
    rw [heightSq_eq_of_basis β (nfBasis (b := b) huv hh one_ne_zero hz),
      heightSq_eq_gram_det _ fun i k => hP.isotropic _ (Submodule.coe_mem _) _ (Submodule.coe_mem _)]
    simp only [nfBasis_apply]
    have : (gram fun i => nfMap u v 1 h b z (Pi.single i 1)).det = 32 := by
      rw [det_fin_three]; decide
    rw [this]; norm_num

end NarainLattice
