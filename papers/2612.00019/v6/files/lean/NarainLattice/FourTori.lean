import NarainLattice.GraphOverPair

/-!
# Four boundary tori: `H² ≥ 25` outside product kernels

If some torus is related to all the others, `H² ≥ 48` by the normal form.  Otherwise there is an
unrelated pair `c, d`, and `L` is a graph over the other two tori (`GraphOverPair.lean`).
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- If `L` has no vector supported on the last two tori, it is split or has `H² ≥ 25`. -/
theorem twentyFive_le_of_unrelated {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (e : Fin 2 ⊕ Fin 2 ≃ ι)
    (hun : ∀ x ∈ L, (∀ s, x (e (Sum.inl s)) = 0) → x = 0) (β : Basis (Fin 2 ⊕ Fin 2) ℤ L) :
    25 ≤ Complex.normSq (of fun r s => toC ((β r : ι → ℤ × ℤ) (e s)) :
      Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ).det := by
  set Z : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ :=
    of fun r s => toC ((β r : ι → ℤ × ℤ) (e s)) with hZdef
  set M : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ :=
    projMat e fun r => (β r : ι → ℤ × ℤ) with hMdef
  -- the projection to the first two tori is injective
  have hM : M.det ≠ 0 := by
    intro h0
    obtain ⟨r, hr0, hr⟩ := Matrix.exists_vecMul_eq_zero_iff.2 h0
    have hx : ((∑ i, r i • β i : L) : ι → ℤ × ℤ) = 0 := by
      refine hun _ (Submodule.coe_mem _) fun s => ?_
      have h1 := congrFun hr (Sum.inl s)
      have h2 := congrFun hr (Sum.inr s)
      simp only [vecMul, dotProduct, hMdef, projMat, of_apply, Sum.elim_inl, Sum.elim_inr, Pi.zero_apply]
        at h1 h2
      rw [Submodule.coe_sum, Finset.sum_apply]
      ext
      · rw [Prod.fst_sum, ← h1.trans (Prod.fst_zero (M := ℤ) (N := ℤ)).symm]
        refine Finset.sum_congr rfl fun i _ => by simp
      · rw [Prod.snd_sum, ← h2.trans (Prod.snd_zero (M := ℤ) (N := ℤ)).symm]
        refine Finset.sum_congr rfl fun i _ => by simp
    have hx' : ∑ i, r i • β i = 0 := Subtype.ext hx
    exact hr0 (funext (Fintype.linearIndependent_iff.1 β.linearIndependent r hx'))
  set Mc : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ := M.map (Int.castRingHom ℂ) with hMc
  have hdet : Mc.det = (M.det : ℂ) := by
    rw [hMc, ← RingHom.mapMatrix_apply, ← RingHom.map_det]; simp
  have hMu : IsUnit Mc.det := by rw [hdet, isUnit_iff_ne_zero]; exact_mod_cast hM
  let N : Matrix (Fin 2 ⊕ Fin 2) (Fin 2) ℂ := of fun r s => toC ((β r : ι → ℤ × ℤ) (e (Sum.inr s)))
  let W : Matrix (Fin 2 ⊕ Fin 2) (Fin 2) ℂ := Mc⁻¹ * N
  let X : Matrix (Fin 2) (Fin 2) ℂ := of fun i j => W (Sum.inl i) j
  let Y : Matrix (Fin 2) (Fin 2) ℂ := of fun i j => W (Sum.inr i) j
  have hMW : Mc * W = N := by
    rw [← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hMu, Matrix.one_mul]
  have hZ : Z = Mc * graphMat X Y := by
    ext r s
    rcases s with s | s
    · rw [Matrix.mul_apply, Fintype.sum_sum_type]
      simp only [graphMat, fromBlocks_apply₁₁, fromBlocks_apply₂₁, Matrix.smul_apply,
        Matrix.one_apply, smul_eq_mul, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq',
        Finset.mem_univ, ite_true]
      simp only [hZdef, hMc, hMdef, projMat, of_apply, Matrix.map_apply, Sum.elim_inl, Sum.elim_inr]
      apply Complex.ext <;> simp [toC]
    · have := congrFun (congrFun hMW r) s
      rw [Matrix.mul_apply, Fintype.sum_sum_type] at this
      rw [Matrix.mul_apply, Fintype.sum_sum_type]
      exact this.symm
  have hcZ : (starRingEnd ℂ).mapMatrix (Z * Zᴴ) = Z * Zᴴ := by
    ext i k
    have h0 : (∑ s, (pr ((β i : ι → ℤ × ℤ) (e s)) ((β k : ι → ℤ × ℤ) (e s)) : ℂ)) = 0 := by
      have := hL.isotropic _ (Submodule.coe_mem (β i)) _ (Submodule.coe_mem (β k))
      rw [omega, ← Equiv.sum_comp e] at this
      exact_mod_cast this
    have h3 : (Z * Zᴴ) i k = ((∑ s, (((β i : ι → ℤ × ℤ) (e s)).1 * ((β k : ι → ℤ × ℤ) (e s)).1
        + ((β i : ι → ℤ × ℤ) (e s)).2 * ((β k : ι → ℤ × ℤ) (e s)).2) : ℤ) : ℂ) := by
      rw [Matrix.mul_apply]
      have : ∀ s, Z i s * Zᴴ s k = _ := fun s =>
        toC_mul_conj ((β i : ι → ℤ × ℤ) (e s)) ((β k : ι → ℤ × ℤ) (e s))
      simp only [this]
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, h0]; push_cast; ring
    change (starRingEnd ℂ) ((Z * Zᴴ) i k) = _
    rw [h3]; simp
  obtain ⟨hX, hY, hXY⟩ := graph_relations M X Y Z hMu hZ hcZ
  have hH : Complex.normSq Z.det =
      ((M.det ^ 2 : ℤ) : ℝ) * Complex.normSq (Y + Complex.I • X).det := by
    rw [hZ, det_mul, map_mul, det_graphMat, Complex.normSq_neg, hdet, Complex.normSq_intCast]
    push_cast; ring
  have h16 := sixteen_le_normSq_det_graph X Y hX hY hXY
  by_contra! hlt
  -- the index of the projection is one
  have hM1 : M.det ^ 2 = 1 := by
    rcases sq_eq_one_or_four_le hM with h | h
    · exact h
    exfalso
    have h3 : (4 : ℝ) ≤ ((M.det ^ 2 : ℤ) : ℝ) := by exact_mod_cast h
    rw [hH] at hlt
    have h4 := mul_le_mul h3 h16 (by norm_num) (by linarith)
    linarith
  have hMint : IsUnit M.det := IsUnit.of_mul_eq_one M.det (by rw [← hM1]; ring)
  -- the basis of `L` whose first components are the standard basis
  obtain ⟨η, hηL, hη1, hη2, hW'⟩ := exists_unit_rows e (fun r => (β r : ι → ℤ × ℤ))
    (fun r => Submodule.coe_mem (β r)) hMint
  have hW : ∀ r s, W r s = toC (η r (e (Sum.inr s))) := hW'
  have hcol := three_le_columns hL hi e η hηL hη1 hη2
  have hK := normSq_det_graph X Y hX hY hXY
  have hsum : ∑ i, ∑ j, (Complex.normSq (X i j) + Complex.normSq (Y i j)) =
      ((∑ i, (nrm (η (Sum.inl i) (e (Sum.inr 0))) + nrm (η (Sum.inl i) (e (Sum.inr 1))) +
      nrm (η (Sum.inr i) (e (Sum.inr 0))) + nrm (η (Sum.inr i) (e (Sum.inr 1)))) : ℤ) : ℝ) := by
    simp only [X, Y, of_apply, hW, normSq_toC, Fin.sum_univ_two, nrm]
    push_cast; ring
  have h6 : (6 : ℝ) ≤ ∑ i, ∑ j, (Complex.normSq (X i j) + Complex.normSq (Y i j)) := by
    rw [hsum, Fin.sum_univ_two]
    have := hcol 0; have := hcol 1
    exact_mod_cast (by omega)
  -- `24` is not a sum of two squares
  obtain ⟨a, b, hab⟩ := exists_normSq_det fun r s => (β r : ι → ℤ × ℤ) (e s)
  rw [← hZdef] at hab
  have h24 : (24 : ℝ) ≤ Complex.normSq Z.det := by
    rw [hH, hM1, hK]
    have := Complex.normSq_nonneg (Y - Complex.I • X).det
    push_cast; linarith
  rw [hab] at h24 hlt
  have h24' : 24 ≤ a ^ 2 + b ^ 2 := by exact_mod_cast h24
  have hlt' : a ^ 2 + b ^ 2 < 25 := by exact_mod_cast hlt
  exact sq_add_sq_ne (a := a) (b := b) (by omega)

/-- **Theorem 14, the bound.**  Four tori: an indecomposable primitive Lagrangian is a product
kernel or has `H² ≥ 25`. -/
theorem isProductKernel_or_twentyFive_le {L : Submodule ℤ (Fin 4 → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) :
    IsProductKernel L ∨ ∀ β : Basis (Fin 4) ℤ L, 25 ≤ heightSq fun i => (β i : Fin 4 → ℤ × ℤ) := by
  by_cases hrel : ∀ k, k ≠ 0 → Related L 0 k
  · refine (isProductKernel_or_le_heightSq hL hi 0 hrel).imp_right fun h β => ?_
    have := h β
    simp at this
    linarith
  right
  push Not at hrel
  obtain ⟨k, hk, hun⟩ := hrel
  obtain ⟨σ, h2, h3⟩ : ∃ σ : Equiv.Perm (Fin 4), σ 2 = 0 ∧ σ 3 = k := by
    clear hun; revert hk; revert k; decide
  let e : Fin 2 ⊕ Fin 2 ≃ Fin 4 := finSumFinEquiv.trans σ
  have e0 : e (Sum.inr 0) = 0 := h2
  have e1 : e (Sum.inr 1) = k := h3
  intro β
  have h := twentyFive_le_of_unrelated hL hi e (fun x hx h0 => by
    by_contra hx0
    refine hun ⟨x, hx, hx0, fun j hj1 hj2 => ?_⟩
    obtain ⟨j, rfl⟩ := e.surjective j
    rcases j with j | j
    · exact h0 j
    · fin_cases j
      · exact absurd e0 hj1
      · exact absurd e1 hj2) (β.reindex e.symm)
  refine h.trans (le_of_eq ?_)
  rw [heightSq, ← det_submatrix_equiv_self e]
  congr 2
  ext r s
  simp [cMat]

end NarainLattice
