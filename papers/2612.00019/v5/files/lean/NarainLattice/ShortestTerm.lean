import NarainLattice.SymmetricCount
import NarainLattice.CauchyBinet
import NarainLattice.Height
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv

/-!
# Theorem 1, the bound: `H ≥ n` for indecomposable primitive Lagrangians
-/

open Module Matrix

namespace NarainLattice

/-- The first coordinate in the frame `(e, f)` or `(f, -e)`. -/
def fp (s : Bool) (a : ℤ × ℤ) : ℤ := if s then a.1 else a.2
/-- The second coordinate in the frame `(e, f)` or `(f, -e)`. -/
def fq (s : Bool) (a : ℤ × ℤ) : ℤ := if s then a.2 else -a.1

theorem pr_eq_frame (s : Bool) (a b : ℤ × ℤ) : pr a b = fp s a * fq s b - fq s a * fp s b := by
  cases s <;> simp [pr, fp, fq]; ring

theorem fp_add (s : Bool) (a b : ℤ × ℤ) : fp s (a + b) = fp s a + fp s b := by
  cases s <;> simp [fp]
theorem fq_add (s : Bool) (a b : ℤ × ℤ) : fq s (a + b) = fq s a + fq s b := by
  cases s <;> simp [fq]; ring
theorem fp_smul (s : Bool) (k : ℤ) (a : ℤ × ℤ) : fp s (k • a) = k * fp s a := by
  cases s <;> simp [fp]
theorem fq_smul (s : Bool) (k : ℤ) (a : ℤ × ℤ) : fq s (k • a) = k * fq s a := by
  cases s <;> simp [fq]
theorem frame_eq_zero (s : Bool) {a : ℤ × ℤ} (h1 : fp s a = 0) (h2 : fq s a = 0) : a = 0 := by
  cases s <;> simp [fp, fq] at h1 h2 <;> ext <;> simp [h1, h2]

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- There is a choice of frames for which `L` is a graph over the first coordinates. -/
theorem exists_frame {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) :
    ∃ σ : ι → Bool, ∀ x ∈ L, (∀ j, fp (σ j) (x j) = 0) → x = 0 := by
  classical
  let Ind : Finset ι → Prop := fun I => ∀ d : ι → ℤ, (∀ j ∉ I, d j = 0) →
    (∀ y ∈ L, ∑ j, d j * (y j).1 = 0) → d = 0
  have h0 : Ind ∅ := fun d hd _ => funext fun j => hd j (Finset.notMem_empty j)
  obtain ⟨I, hI, hmax⟩ := Finset.exists_max_image (Finset.univ.filter Ind) Finset.card
    ⟨∅, by simpa using h0⟩
  have hI : Ind I := (Finset.mem_filter.1 hI).2
  refine ⟨fun j => decide (j ∈ I), fun x hx hp => ?_⟩
  have hp1 : ∀ j ∈ I, (x j).1 = 0 := fun j hj => by simpa [fp, hj] using hp j
  have hp2 : ∀ j ∉ I, (x j).2 = 0 := fun j hj => by simpa [fp, hj] using hp j
  have hall : ∀ j, (x j).1 = 0 := by
    intro j
    by_cases hj : j ∈ I
    · exact hp1 j hj
    have hn : ¬ Ind (insert j I) := by
      intro h
      have := hmax _ (Finset.mem_filter.2 ⟨Finset.mem_univ _, h⟩)
      rw [Finset.card_insert_of_notMem hj] at this
      omega
    simp only [Ind] at hn
    push Not at hn
    obtain ⟨d, hd, hdL, hd0⟩ := hn
    have hdj : d j ≠ 0 := by
      intro h
      refine hd0 (hI d (fun i hi => ?_) hdL)
      by_cases hij : i = j
      · rw [hij]; exact h
      · exact hd i (by simp [hij, hi])
    have := hdL x hx
    rw [Finset.sum_eq_single j] at this
    · exact (mul_eq_zero.1 this).resolve_left hdj
    · intro i _ hij
      by_cases hi : i ∈ I
      · rw [hp1 i hi, mul_zero]
      · rw [hd i (by simp [hij, hi]), zero_mul]
    · simp
  have h2 : (fun j => (x j).2) = 0 := by
    refine hI _ hp2 fun y hy => ?_
    have := hL.isotropic x hx y hy
    rw [omega] at this
    simp only [pr, hall, zero_mul, zero_sub, Finset.sum_neg_distrib, neg_eq_zero] at this
    exact this
  funext j
  ext
  · exact hall j
  · exact congrFun h2 j

/-- An indecomposable `L` is, in suitable frames, the graph of a connected symmetric rational
matrix `B`, and `H²` is at least the number of nonzero maximal minors of `(I B)`. -/
theorem exists_graph {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (β : Basis ι ℤ L) :
    ∃ (σ : ι → Bool) (B : Matrix ι ι ℚ), B.IsSymm ∧
      (∀ A : Finset ι, (∀ i ∈ A, ∀ j, B i j ≠ 0 → j ∈ A) → A = ∅ ∨ A = Finset.univ) ∧
      (∀ x ∈ L, ∀ k, (fq (σ k) (x k) : ℚ) = ∑ j, (fp (σ j) (x j) : ℚ) * B j k) ∧
      (∃ N : ℤ, N ≠ 0 ∧ ∀ k, ∃ x ∈ L, ∀ j, fp (σ j) (x j) = if j = k then N else 0) ∧
      ((basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card : ℝ) ≤
        heightSq fun i => (β i : ι → ℤ × ℤ) := by
  classical
  obtain ⟨σ, hσ⟩ := exists_frame hL
  let P : Matrix ι ι ℤ := of fun i j => fp (σ j) ((β i : ι → ℤ × ℤ) j)
  let Q : Matrix ι ι ℤ := of fun i j => fq (σ j) ((β i : ι → ℤ × ℤ) j)
  let R : Matrix ι (ι ⊕ ι) ℤ := fromCols P Q
  -- the Gram matrix
  have hgram : R * Rᵀ = gram fun i => (β i : ι → ℤ × ℤ) := by
    ext i k
    rw [Matrix.mul_apply, Fintype.sum_sum_type, ← Finset.sum_add_distrib]
    simp only [gram, of_apply]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [R, P, Q, transpose_apply, fromCols_apply_inl, fromCols_apply_inr, of_apply]
    cases σ j <;> simp [fp, fq]; ring
  have hfp : ∀ (r : ι → ℤ) (j : ι), fp (σ j) (((∑ i, r i • β i : L) : ι → ℤ × ℤ) j) =
      ∑ i, r i * P i j := by
    intro r j
    rw [Submodule.coe_sum, Finset.sum_apply]
    have : ∀ s : Finset ι, fp (σ j) (∑ i ∈ s, ((r i • β i : L) : ι → ℤ × ℤ) j) =
        ∑ i ∈ s, r i * fp (σ j) ((β i : ι → ℤ × ℤ) j) := by
      intro s
      induction s using Finset.induction_on with
      | empty => cases σ j <;> simp [fp]
      | insert a s ha ih =>
        rw [Finset.sum_insert ha, Finset.sum_insert ha, fp_add, ih, ← fp_smul]; rfl
    exact this _
  -- `P` is invertible over `ℚ`
  have hP : P.det ≠ 0 := by
    intro h0
    obtain ⟨r, hr0, hr⟩ := Matrix.exists_vecMul_eq_zero_iff.2 h0
    have hx : ((∑ i, r i • β i : L) : ι → ℤ × ℤ) = 0 := by
      refine hσ _ (Submodule.coe_mem _) fun j => ?_
      rw [hfp]; exact congrFun hr j
    have hx' : ∑ i, r i • β i = 0 := Subtype.ext hx
    exact hr0 (funext (Fintype.linearIndependent_iff.1 β.linearIndependent r hx'))
  let c := Int.castRingHom ℚ
  set Pq : Matrix ι ι ℚ := P.map c with hPq
  set Qq : Matrix ι ι ℚ := Q.map c with hQq
  have hPu : IsUnit Pq.det := by
    rw [hPq, ← RingHom.mapMatrix_apply, ← RingHom.map_det, isUnit_iff_ne_zero]
    simpa [c] using hP
  set B : Matrix ι ι ℚ := Pq⁻¹ * Qq with hBdef
  have hPB : Pq * B = Qq := by
    rw [hBdef, ← Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hPu, Matrix.one_mul]
  -- isotropy: `B` is symmetric
  have hPQ : P * Qᵀ = Q * Pᵀ := by
    ext i k
    have := hL.isotropic _ (Submodule.coe_mem (β i)) _ (Submodule.coe_mem (β k))
    rw [omega, Finset.sum_congr rfl fun j _ => pr_eq_frame (σ j) _ _, Finset.sum_sub_distrib,
      sub_eq_zero] at this
    exact this
  have hB : B.IsSymm := by
    have h1 : Pq * Qqᵀ = Qq * Pqᵀ := by
      have : P.map c * Qᵀ.map c = Q.map c * Pᵀ.map c := by
        rw [← Matrix.map_mul, hPQ, Matrix.map_mul]
      exact this
    have h2 : Pq * (Bᵀ * Pqᵀ) = Pq * (B * Pqᵀ) := by
      rw [← transpose_mul, hPB, h1, ← Matrix.mul_assoc, hPB]
    have hPtu : IsUnit Pqᵀ.det := by rwa [det_transpose]
    have h3 := congrArg (fun M => Pq⁻¹ * M * Pqᵀ⁻¹) h2
    simp only [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hPu, Matrix.one_mul] at h3
    have h4 : Bᵀ = B := by
      simpa only [Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hPtu, Matrix.mul_one] using h3
    exact h4
  -- `L` is the graph of `B`
  have hgraph : ∀ x ∈ L, ∀ k, (fq (σ k) (x k) : ℚ) = ∑ j, (fp (σ j) (x j) : ℚ) * B j k := by
    intro x hx k
    let f₁ : L →+ ℚ :=
      { toFun := fun x => (fq (σ k) ((x : ι → ℤ × ℤ) k) : ℚ)
        map_zero' := by cases σ k <;> simp [fq]
        map_add' := fun x y => by simp [fq_add] }
    let f₂ : L →+ ℚ :=
      { toFun := fun x => ∑ j, (fp (σ j) ((x : ι → ℤ × ℤ) j) : ℚ) * B j k
        map_zero' := Finset.sum_eq_zero fun j _ => by cases σ j <;> simp [fp]
        map_add' := fun x y => by simp [fp_add, add_mul, Finset.sum_add_distrib] }
    have : f₁.toIntLinearMap = f₂.toIntLinearMap := by
      refine β.ext fun i => ?_
      have := congrFun (congrFun hPB i) k
      rw [Matrix.mul_apply] at this
      exact this.symm
    exact congrArg (fun f : L →ₗ[ℤ] ℚ => f ⟨x, hx⟩) this
  -- indecomposability: the graph of `B` is connected
  have hconn : ∀ A : Finset ι, (∀ i ∈ A, ∀ j, B i j ≠ 0 → j ∈ A) → A = ∅ ∨ A = Finset.univ := by
    intro A hA
    by_contra! hc
    obtain ⟨hc1, hc2⟩ := hc
    obtain ⟨k, hk⟩ : ∃ k, k ∉ A := by
      by_contra! h; exact hc2 (Finset.eq_univ_iff_forall.2 h)
    refine hi (A : Set ι) (by simpa using hc1)
      ⟨k, by simpa using hk⟩ ((splitAcross_iff _ _).2 fun x hx => (hL.mem_iff _).2 fun y hy => ?_)
    have h1 : ∀ inst : DecidablePred (· ∈ (A : Set ι)), omega (@restrict ι (A : Set ι) inst x) y =
        ∑ j, if j ∈ A then pr (x j) (y j) else 0 := by
      intro inst
      rw [omega]
      refine Finset.sum_congr rfl fun j _ => ?_
      by_cases hj : j ∈ A <;> simp [restrict, hj]
    rw [h1]
    have h2 : ((∑ j, if j ∈ A then pr (x j) (y j) else 0 : ℤ) : ℚ) =
        ∑ j, ∑ k, (if j ∈ A then (fp (σ j) (x j) : ℚ) * (fp (σ k) (y k) * B k j) else 0) -
        ∑ j, ∑ k, (if j ∈ A then (fp (σ k) (x k) : ℚ) * B k j * fp (σ j) (y j) else 0) := by
      rw [← Finset.sum_sub_distrib]
      push_cast
      refine Finset.sum_congr rfl fun j _ => ?_
      by_cases hj : j ∈ A
      · simp only [hj, ite_true]
        rw [← Finset.mul_sum, ← Finset.sum_mul, ← hgraph x hx, ← hgraph y hy, pr_eq_frame (σ j)]
        push_cast; ring
      · simp [hj]
    have h3 : ∑ j, ∑ k, (if j ∈ A then (fp (σ k) (x k) : ℚ) * B k j * fp (σ j) (y j) else 0) =
        ∑ j, ∑ k, (if j ∈ A then (fp (σ j) (x j) : ℚ) * (fp (σ k) (y k) * B k j) else 0) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => ?_
      have hs : B k j = B j k := hB.apply j k
      by_cases hz : B j k = 0
      · simp [hs, hz]
      · have : k ∈ A ↔ j ∈ A := ⟨fun h => hA k h j (by rwa [hs]), fun h => hA j h k hz⟩
        simp only [this, hs]
        split_ifs <;> ring
    rw [h3, sub_self] at h2
    exact_mod_cast h2
  refine ⟨σ, B, hB, hconn, hgraph, ⟨P.det, hP, fun k => ⟨_, Submodule.coe_mem
    (∑ i, P.adjugate k i • β i), fun j => ?_⟩⟩, ?_⟩
  · rw [hfp, ← Matrix.mul_apply, Matrix.adjugate_mul, Matrix.smul_apply, Matrix.one_apply]
    simp [eq_comm]
  -- count the nonzero minors
  have hCB := card_le_det_mul_transpose R
    (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ) (by
      intro S hS
      obtain ⟨⟨hSc, hSi⟩, -⟩ := mem_basesIn.1 hS
      have e : ι ≃ S := Fintype.equivOfCardEq (by simp [hSc])
      refine ⟨fun i => e i, Subtype.val_injective.comp e.injective, ?_, ?_⟩
      · ext s
        simp only [Finset.mem_image, Finset.mem_univ, true_and]
        exact ⟨fun ⟨i, hi⟩ => hi ▸ (e i).2, fun hs => ⟨e.symm ⟨s, hs⟩, by simp⟩⟩
      · let W : Matrix ι ι ℚ := of fun i k => colVec B (e k) i
        have hW : IsUnit W.det := by
          rw [← Matrix.isUnit_iff_isUnit_det, ← linearIndependent_col_iff_isUnit]
          exact LinearIndependent.comp hSi e e.injective
        have hRW : (R.submatrix id fun i => (e i : ι ⊕ ι)).map c = Pq * W := by
          ext i k
          rw [Matrix.mul_apply]
          simp only [Matrix.map_apply, submatrix_apply, id, W, of_apply]
          rcases (e k : ι ⊕ ι) with j | j
          · simp [R, colVec, hPq, Pi.single_apply]
          · have := congrFun (congrFun hPB i) j
            rw [Matrix.mul_apply] at this
            exact this.symm
        intro h0
        have h1 := congrArg Matrix.det hRW
        rw [← RingHom.mapMatrix_apply, ← RingHom.map_det, h0, map_zero, det_mul] at h1
        exact (hPu.mul hW).ne_zero h1.symm)
  rw [hgram] at hCB
  rw [heightSq_eq_gram_det _ fun i k =>
    hL.isotropic _ (Submodule.coe_mem _) _ (Submodule.coe_mem _)]
  exact_mod_cast hCB

/-- **Theorem 1, the bound**: `H² ≥ n²`. -/
theorem card_sq_le_heightSq [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (β : Basis ι ℤ L) :
    (Fintype.card ι : ℝ) ^ 2 ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
  obtain ⟨σ, B, hB, hconn, -, -, h⟩ := exists_graph hL hi β
  exact le_trans (by exact_mod_cast sq_le_card_bases hB hconn) h

end NarainLattice
