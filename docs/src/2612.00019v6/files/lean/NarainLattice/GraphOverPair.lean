import NarainLattice.Converse
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.NumberTheory.Zsqrtd.GaussianInt

/-!
# Lagrangians which are graphs over two of four tori

Writing the graph as
`(e, f) ↦ e X + f Y` with `X, Y` complex `2 × 2` matrices, isotropy gives the identity

  `|det (Y + iX)|² = 4 (‖X‖² + ‖Y‖²) + |det (Y - iX)|²`   (`normSq_det_graph`),

which replaces the eigenvalue inequality `(2 + σ₁)(2 + σ₂) ≥ 4 (σ₁ + σ₂)` of the paper.
-/

open Module Matrix

namespace NarainLattice

/-! ### The identity for `2 × 2` complex matrices -/

theorem normSq_det_graph (X Y : Matrix (Fin 2) (Fin 2) ℂ)
    (hX : ∀ i j, ((X * Xᴴ) i j).im = 0) (hY : ∀ i j, ((Y * Yᴴ) i j).im = 0)
    (hXY : ∀ i j, ((X * Yᴴ) i j).im = if i = j then -1 else 0) :
    Complex.normSq (Y + Complex.I • X).det =
      4 * ∑ i, ∑ j, (Complex.normSq (X i j) + Complex.normSq (Y i j)) +
        Complex.normSq (Y - Complex.I • X).det := by
  set G := Y + Complex.I • X with hG
  set B := Y - Complex.I • X with hB
  have hYX : ∀ i j, (Y * Xᴴ) i j = star ((X * Yᴴ) j i) := by
    intro i j
    rw [← conjTranspose_apply, conjTranspose_mul, conjTranspose_conjTranspose]
  have eG : ∀ i j, (G * Gᴴ) i j = (Y * Yᴴ) i j + (X * Xᴴ) i j +
      Complex.I * ((X * Yᴴ) i j - (Y * Xᴴ) i j) := by
    intro i j
    have : G * Gᴴ = Y * Yᴴ + X * Xᴴ + Complex.I • (X * Yᴴ - Y * Xᴴ) := by
      rw [hG, conjTranspose_add, conjTranspose_smul, Matrix.add_mul, Matrix.mul_add,
        Matrix.mul_add, Matrix.mul_smul, Matrix.smul_mul, Matrix.smul_mul, Matrix.mul_smul,
        smul_smul]
      simp [smul_sub]
      abel
    rw [this]; simp
  have eB : ∀ i j, (B * Bᴴ) i j = (Y * Yᴴ) i j + (X * Xᴴ) i j -
      Complex.I * ((X * Yᴴ) i j - (Y * Xᴴ) i j) := by
    intro i j
    have : B * Bᴴ = Y * Yᴴ + X * Xᴴ - Complex.I • (X * Yᴴ - Y * Xᴴ) := by
      rw [hB, conjTranspose_sub, conjTranspose_smul, Matrix.sub_mul, Matrix.mul_sub,
        Matrix.mul_sub, Matrix.mul_smul, Matrix.smul_mul, Matrix.smul_mul, Matrix.mul_smul,
        smul_smul]
      simp [smul_sub]
      abel
    rw [this]; simp
  -- `conj (G Gᴴ) = 4 + B Bᴴ`
  have key : ∀ i j, star ((G * Gᴴ) i j) = (if i = j then 4 else 0) + (B * Bᴴ) i j := by
    intro i j
    have h1 := hX i j; have h2 := hY i j; have h3 := hXY i j; have h4 := hXY j i
    rw [eG, eB, hYX]
    by_cases hij : i = j
    · subst hij
      simp only [if_true] at h3 h4 ⊢
      apply Complex.ext
      · simp; linarith
      · simp; linarith
    · simp only [hij, Ne.symm hij, if_false] at h3 h4 ⊢
      apply Complex.ext
      · simp; linarith
      · simp; linarith
  have tr : ((B * Bᴴ) 0 0 + (B * Bᴴ) 1 1).re =
      ∑ i, ∑ j, (Complex.normSq (X i j) + Complex.normSq (Y i j)) - 4 := by
    have hd : ∀ M : Matrix (Fin 2) (Fin 2) ℂ, ∀ i, ((M * Mᴴ) i i).re =
        ∑ j, Complex.normSq (M i j) := by
      intro M i
      rw [Matrix.mul_apply, Complex.re_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [conjTranspose_apply]
      have : M i j * star (M i j) = (Complex.normSq (M i j) : ℂ) := Complex.mul_conj _
      rw [this, Complex.ofReal_re]
    have h3 := hXY 0 0; have h4 := hXY 1 1
    simp only [if_true] at h3 h4
    rw [eB, eB, hYX, hYX, Fin.sum_univ_two, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← hd X, ← hd X, ← hd Y, ← hd Y]
    simp; linarith
  have detn : ∀ M : Matrix (Fin 2) (Fin 2) ℂ, (Complex.normSq M.det : ℂ) =
      (M * Mᴴ) 0 0 * (M * Mᴴ) 1 1 - (M * Mᴴ) 0 1 * (M * Mᴴ) 1 0 := by
    intro M
    rw [← det_fin_two, det_mul, det_conjTranspose]
    exact (Complex.mul_conj _).symm
  have e1 := congrArg star (detn G)
  rw [star_sub, star_mul', star_mul', key, key, key, key] at e1
  simp only [if_true, Fin.isValue, zero_ne_one, one_ne_zero, if_false, zero_add] at e1
  have e2 : star (Complex.normSq G.det : ℂ) = (Complex.normSq G.det : ℂ) := Complex.conj_ofReal _
  have e3 : (Complex.normSq G.det : ℂ) = 16 + 4 * ((B * Bᴴ) 0 0 + (B * Bᴴ) 1 1) +
      (Complex.normSq B.det : ℂ) := by
    rw [detn B, ← e2, e1]; ring
  have e4 := congrArg Complex.re e3
  rw [Complex.add_re, Complex.add_re, show (4 : ℂ) = ((4 : ℝ) : ℂ) by norm_num,
    Complex.re_ofReal_mul, tr, Complex.ofReal_re, Complex.ofReal_re] at e4
  rw [e4]; norm_num; ring

/-- `|det (Y + iX)|² ≥ 16`. -/
theorem sixteen_le_normSq_det_graph (X Y : Matrix (Fin 2) (Fin 2) ℂ)
    (hX : ∀ i j, ((X * Xᴴ) i j).im = 0) (hY : ∀ i j, ((Y * Yᴴ) i j).im = 0)
    (hXY : ∀ i j, ((X * Yᴴ) i j).im = if i = j then -1 else 0) :
    16 ≤ Complex.normSq (Y + Complex.I • X).det := by
  rw [normSq_det_graph X Y hX hY hXY]
  have h : 4 ≤ ∑ i, ∑ j, (Complex.normSq (X i j) + Complex.normSq (Y i j)) := by
    have hi : ∀ i, 2 ≤ ∑ j, (Complex.normSq (X i j) + Complex.normSq (Y i j)) := by
      intro i
      have h1 := hXY i i
      rw [Matrix.mul_apply, Complex.im_sum, if_pos rfl] at h1
      have : ∀ j, -2 * (X i j * Yᴴ j i).im ≤ Complex.normSq (X i j) + Complex.normSq (Y i j) := by
        intro j
        rw [conjTranspose_apply, Complex.normSq_apply, Complex.normSq_apply]
        simp
        nlinarith [sq_nonneg ((X i j).im + (Y i j).re), sq_nonneg ((X i j).re - (Y i j).im)]
      have := Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => this j
      rw [← Finset.mul_sum, h1] at this
      linarith
    rw [Fin.sum_univ_two]
    linarith [hi 0, hi 1]
  linarith [Complex.normSq_nonneg (Y - Complex.I • X).det]

/-! ### Splitting off a pair of tori -/

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- If `L` contains `ε, φ` supported on two tori `s, t` with components `e, f` on `s`, then `L` is
split across `{s, t}`. -/
theorem splitAcross_pair {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) {s t : ι}
    (hst : s ≠ t) {ε φ : ι → ℤ × ℤ} (hε : ε ∈ L) (hφ : φ ∈ L) (hεs : ε s = (1, 0))
    (hφs : φ s = (0, 1)) (hε0 : ∀ j, j ≠ s → j ≠ t → ε j = 0)
    (hφ0 : ∀ j, j ≠ s → j ≠ t → φ j = 0) : SplitAcross L {s, t} := by
  classical
  have two : ∀ x y : ι → ℤ × ℤ, (∀ j, j ≠ s → j ≠ t → y j = 0) →
      omega x y = pr (x s) (y s) + pr (x t) (y t) := by
    intro x y hy
    rw [omega, ← Finset.sum_subset (Finset.subset_univ {s, t}), Finset.sum_pair hst]
    intro i _ hi
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hi
    rw [hy i hi.1 hi.2, pr_zero_right]
  have h1 : pr (ε t) (φ t) = -1 := by
    have := hL.isotropic _ hε _ hφ
    rw [two _ _ hφ0, hεs, hφs] at this
    simp [pr] at this ⊢; linarith
  rw [splitAcross_iff]
  intro x hx
  set y := x - (x s).1 • ε - (x s).2 • φ with hy
  have hyL : y ∈ L := L.sub_mem (L.sub_mem hx (L.smul_mem _ hε)) (L.smul_mem _ hφ)
  have hys : y s = 0 := by
    ext <;> simp [hy, hεs, hφs]
  have hyt : y t = 0 := by
    have a1 := hL.isotropic _ hyL _ hε
    have a2 := hL.isotropic _ hyL _ hφ
    rw [two _ _ hε0, hys, pr_zero_left, zero_add] at a1
    rw [two _ _ hφ0, hys, pr_zero_left, zero_add] at a2
    simp only [pr] at a1 a2 h1
    ext
    · simp; linear_combination (φ t).1 * a1 - (ε t).1 * a2 + (y t).1 * h1
    · simp; linear_combination (φ t).2 * a1 - (ε t).2 * a2 + (y t).2 * h1
  have : restrict {s, t} x = (x s).1 • ε + (x s).2 • φ := by
    have hx' : x = y + ((x s).1 • ε + (x s).2 • φ) := by rw [hy]; abel
    funext j
    by_cases hj : j = s ∨ j = t
    · have hj' : j ∈ ({s, t} : Set ι) := by simpa using hj
      have hyj : y j = 0 := by rcases hj with rfl | rfl <;> assumption
      have := congrFun hx' j
      rw [Pi.add_apply, hyj, zero_add] at this
      simpa [restrict, hj'] using this
    · have hj' : j ∉ ({s, t} : Set ι) := by simpa using hj
      push Not at hj
      simp [restrict, hj', hε0 j hj.1 hj.2, hφ0 j hj.1 hj.2]
  have h := L.add_mem (L.smul_mem (x s).1 hε) (L.smul_mem (x s).2 hφ)
  rw [← this] at h
  convert h

/-! ### Lattices with an unrelated pair -/

theorem toC_sum {κ : Type*} (s : Finset κ) (f : κ → ℤ × ℤ) :
    toC (∑ k ∈ s, f k) = ∑ k ∈ s, toC (f k) :=
  map_sum (AddMonoidHom.mk' toC toC_add) f s

/-- The determinant of an integral family is a Gaussian integer. -/
theorem exists_normSq_det {κ : Type*} [Fintype κ] [DecidableEq κ] (f : κ → κ → ℤ × ℤ) :
    ∃ a b : ℤ, Complex.normSq (of fun r s => toC (f r s) : Matrix κ κ ℂ).det =
      ((a ^ 2 + b ^ 2 : ℤ) : ℝ) := by
  have : (of fun r s => toC (f r s) : Matrix κ κ ℂ) =
      (of fun r s => (⟨(f r s).2, (f r s).1⟩ : GaussianInt)).map GaussianInt.toComplex := by
    ext r s
    simp only [of_apply, Matrix.map_apply, GaussianInt.toComplex_def₂, toC]
  rw [this, ← RingHom.mapMatrix_apply, ← RingHom.map_det]
  generalize (det (of fun r s => (⟨(f r s).2, (f r s).1⟩ : GaussianInt))) = d
  refine ⟨d.re, d.im, ?_⟩
  rw [GaussianInt.toComplex_def₂, Complex.normSq_mk]
  push_cast; ring

theorem eq_zero_of_norm {a : ℤ × ℤ} (h : a.1 ^ 2 + a.2 ^ 2 = 0) : a = 0 := by
  ext
  · simp; nlinarith [sq_nonneg a.1, sq_nonneg a.2]
  · simp; nlinarith [sq_nonneg a.1, sq_nonneg a.2]

/-- The squared length. -/
def nrm (a : ℤ × ℤ) : ℤ := a.1 ^ 2 + a.2 ^ 2

/-- The matrix `[[i, X], [1, Y]]` of a graph. -/
noncomputable def graphMat (X Y : Matrix (Fin 2) (Fin 2) ℂ) :
    Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ := fromBlocks (Complex.I • 1) X 1 Y

theorem det_graphMat (X Y : Matrix (Fin 2) (Fin 2) ℂ) :
    (graphMat X Y).det = -(Y + Complex.I • X).det := by
  let _ : Invertible (Complex.I • (1 : Matrix (Fin 2) (Fin 2) ℂ)) :=
    ⟨(-Complex.I) • 1, by simp [smul_smul], by simp [smul_smul]⟩
  have hinv : ⅟(Complex.I • (1 : Matrix (Fin 2) (Fin 2) ℂ)) = (-Complex.I) • 1 := rfl
  rw [graphMat, det_fromBlocks₁₁, hinv, det_smul]
  simp [sub_neg_eq_add]

/-- Isotropy (`Z Zᴴ` is real) in terms of the blocks of the graph. -/
theorem graph_relations (M : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ) (X Y : Matrix (Fin 2) (Fin 2) ℂ)
    (Z : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ)
    (hMu : IsUnit (M.map (Int.castRingHom ℂ)).det)
    (hZ : Z = M.map (Int.castRingHom ℂ) * graphMat X Y)
    (h2 : (starRingEnd ℂ).mapMatrix (Z * Zᴴ) = Z * Zᴴ) :
    (∀ i j, ((X * Xᴴ) i j).im = 0) ∧ (∀ i j, ((Y * Yᴴ) i j).im = 0) ∧
      (∀ i j, ((X * Yᴴ) i j).im = if i = j then -1 else 0) := by
  set Mc : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ := M.map (Int.castRingHom ℂ) with hMc
  -- `Z₀ Z₀ᴴ` is real
  have hreal : ∀ i j, ((graphMat X Y * (graphMat X Y)ᴴ) i j).im = 0 := by
    set T := graphMat X Y * (graphMat X Y)ᴴ with hT
    let c := (starRingEnd ℂ).mapMatrix (m := Fin 2 ⊕ Fin 2)
    have hMT : Mcᴴ = Mcᵀ := by ext i j; simp [hMc]
    have hcM : c Mc = Mc := by ext i j; simp [c, hMc]
    have hcMT : c Mcᵀ = Mcᵀ := by ext i j; simp [c, hMc]
    have h1 : Mc * T * Mcᵀ = Z * Zᴴ := by
      rw [hZ, conjTranspose_mul, hMT, hT]; simp only [Matrix.mul_assoc]
    have h3 : Mc * c T * Mcᵀ = Mc * T * Mcᵀ := by
      have := congrArg c h1
      rw [map_mul, map_mul, hcM, hcMT, h2, ← h1] at this
      exact this
    have hMtu : IsUnit Mcᵀ.det := by rwa [det_transpose]
    have h4 : c T = T := by
      have := congrArg (fun A => Mc⁻¹ * A * Mcᵀ⁻¹) h3
      simp only [Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hMtu, Matrix.mul_one] at this
      simpa only [← Matrix.mul_assoc, Matrix.nonsing_inv_mul _ hMu, Matrix.one_mul] using this
    intro i j
    exact Complex.conj_eq_iff_im.1 (congrFun (congrFun h4 i) j)
  have hTb : graphMat X Y * (graphMat X Y)ᴴ =
      fromBlocks (1 + X * Xᴴ) (Complex.I • 1 + X * Yᴴ) (-Complex.I • 1 + Y * Xᴴ) (1 + Y * Yᴴ) := by
    rw [graphMat, fromBlocks_conjTranspose, fromBlocks_multiply]
    simp [smul_smul]
  rw [hTb] at hreal
  have hX : ∀ i j, ((X * Xᴴ) i j).im = 0 := by
    intro i j
    have := hreal (Sum.inl i) (Sum.inl j)
    rw [fromBlocks_apply₁₁, Matrix.add_apply, Complex.add_im, Matrix.one_apply] at this
    split_ifs at this <;> simpa using this
  have hY : ∀ i j, ((Y * Yᴴ) i j).im = 0 := by
    intro i j
    have := hreal (Sum.inr i) (Sum.inr j)
    rw [fromBlocks_apply₂₂, Matrix.add_apply, Complex.add_im, Matrix.one_apply] at this
    split_ifs at this <;> simpa using this
  have hXY : ∀ i j, ((X * Yᴴ) i j).im = if i = j then -1 else 0 := by
    intro i j
    have := hreal (Sum.inl i) (Sum.inr j)
    rw [fromBlocks_apply₁₂, Matrix.add_apply, Complex.add_im, Matrix.smul_apply,
      Matrix.one_apply] at this
    split_ifs at this ⊢ <;> simp at this <;> linarith
  exact ⟨hX, hY, hXY⟩

/-- For a graph over two tori which is not split, the images of `e_i` and `f_i` have squared
lengths adding up to at least `3`. -/
theorem three_le_columns {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (e : Fin 2 ⊕ Fin 2 ≃ ι) (η : Fin 2 ⊕ Fin 2 → ι → ℤ × ℤ)
    (hηL : ∀ r, η r ∈ L)
    (hη1 : ∀ r s, (η r (e (Sum.inl s))).1 = (1 : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ) r (Sum.inl s))
    (hη2 : ∀ r s, (η r (e (Sum.inl s))).2 = (1 : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ) r (Sum.inr s))
    (i : Fin 2) :
    3 ≤ nrm (η (Sum.inl i) (e (Sum.inr 0))) + nrm (η (Sum.inl i) (e (Sum.inr 1))) +
      nrm (η (Sum.inr i) (e (Sum.inr 0))) + nrm (η (Sum.inr i) (e (Sum.inr 1))) := by
  set q : Fin 2 ⊕ Fin 2 → Fin 2 → ℤ := fun r s => nrm (η r (e (Sum.inr s))) with hq
  have hq0 : ∀ r s, 0 ≤ q r s := fun r s => by simp only [q, nrm]; positivity
  -- the pairing of the images of `e_i` and `f_i`
  have hpair : ∀ i, pr (η (Sum.inl i) (e (Sum.inr 0))) (η (Sum.inr i) (e (Sum.inr 0))) +
      pr (η (Sum.inl i) (e (Sum.inr 1))) (η (Sum.inr i) (e (Sum.inr 1))) = -1 := by
    intro i
    have := hL.isotropic _ (hηL (Sum.inl i)) _ (hηL (Sum.inr i))
    rw [omega, ← Equiv.sum_comp e, Fintype.sum_sum_type, Fin.sum_univ_two, Fin.sum_univ_two] at this
    have h1 : pr (η (Sum.inl i) (e (Sum.inl 0))) (η (Sum.inr i) (e (Sum.inl 0))) +
        pr (η (Sum.inl i) (e (Sum.inl 1))) (η (Sum.inr i) (e (Sum.inl 1))) = 1 := by
      simp only [pr, hη1, hη2]
      clear this; revert i; decide
    linarith
  have hsplit : ∀ i j, q (Sum.inl i) j = 0 → q (Sum.inr i) j = 0 → False := by
    intro i j h1 h2
    have h1' := eq_zero_of_norm h1
    have h2' := eq_zero_of_norm h2
    obtain ⟨j', hj'⟩ : ∃ j' : Fin 2, ∀ k, k ≠ j' → k = j :=
      (by decide : ∀ j : Fin 2, ∃ j' : Fin 2, ∀ k, k ≠ j' → k = j) j
    obtain ⟨i', hi'⟩ : ∃ i' : Fin 2, i' ≠ i := exists_ne i
    refine hi {e (Sum.inl i), e (Sum.inr j')} ⟨_, Or.inl rfl⟩ ⟨e (Sum.inl i'), ?_⟩
      (splitAcross_pair hL (by simp) (hηL (Sum.inl i)) (hηL (Sum.inr i)) ?_ ?_ ?_ ?_)
    · simp [hi']
    · ext
      · rw [hη1]; simp
      · rw [hη2]; simp
    · ext
      · rw [hη1]; simp
      · rw [hη2]; simp
    · intro k hk1 hk2
      obtain ⟨k, rfl⟩ := e.surjective k
      rcases k with k | k
      · have : i ≠ k := by rintro rfl; exact hk1 rfl
        ext
        · rw [hη1]; simp [this]
        · rw [hη2]; simp
      · rw [hj' k (by rintro rfl; exact hk2 rfl)]; exact h1'
    · intro k hk1 hk2
      obtain ⟨k, rfl⟩ := e.surjective k
      rcases k with k | k
      · have : i ≠ k := by rintro rfl; exact hk1 rfl
        ext
        · rw [hη1]; simp
        · rw [hη2]; simp [this]
      · rw [hj' k (by rintro rfl; exact hk2 rfl)]; exact h2'
  have hcol : ∀ i, 3 ≤ q (Sum.inl i) 0 + q (Sum.inl i) 1 + q (Sum.inr i) 0 + q (Sum.inr i) 1 := by
    intro i
    by_contra! hc
    have a0 := hq0 (Sum.inl i) 0; have a1 := hq0 (Sum.inl i) 1
    have b0 := hq0 (Sum.inr i) 0; have b1 := hq0 (Sum.inr i) 1
    have z : ∀ r s, q r s = 0 → η r (e (Sum.inr s)) = 0 := fun r s h => eq_zero_of_norm h
    have hp := hpair i
    have c0 : q (Sum.inl i) 0 = 0 ∨ q (Sum.inr i) 0 = 0 ∨
        (q (Sum.inl i) 1 = 0 ∧ q (Sum.inr i) 1 = 0) := by omega
    have c1 : q (Sum.inl i) 1 = 0 ∨ q (Sum.inr i) 1 = 0 ∨
        (q (Sum.inl i) 0 = 0 ∧ q (Sum.inr i) 0 = 0) := by omega
    rcases c0 with c0 | c0 | c0
    · rcases c1 with c1 | c1 | c1
      · rw [z _ _ c0, z _ _ c1] at hp; simp at hp
      · rw [z _ _ c0, z _ _ c1] at hp; simp at hp
      · exact hsplit i 0 c1.1 c1.2
    · rcases c1 with c1 | c1 | c1
      · rw [z _ _ c0, z _ _ c1] at hp; simp at hp
      · rw [z _ _ c0, z _ _ c1] at hp; simp at hp
      · exact hsplit i 0 c1.1 c1.2
    · exact hsplit i 1 c0.1 c0.2
  exact hcol i

/-- The coordinates on the first two tori. -/
def projMat (e : Fin 2 ⊕ Fin 2 ≃ ι) (β : Fin 2 ⊕ Fin 2 → ι → ℤ × ℤ) :
    Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ :=
  of fun r => Sum.elim (fun s => (β r (e (Sum.inl s))).1) (fun s => (β r (e (Sum.inl s))).2)

omit [Fintype ι] [DecidableEq ι] in
/-- If the projection to the first two tori is unimodular, `L` contains vectors whose components
there are the standard basis. -/
theorem exists_unit_rows {L : Submodule ℤ (ι → ℤ × ℤ)} (e : Fin 2 ⊕ Fin 2 ≃ ι)
    (β : Fin 2 ⊕ Fin 2 → ι → ℤ × ℤ) (hβ : ∀ r, β r ∈ L) (hM : IsUnit (projMat e β).det) :
    ∃ η : Fin 2 ⊕ Fin 2 → ι → ℤ × ℤ, (∀ r, η r ∈ L) ∧
      (∀ r s, (η r (e (Sum.inl s))).1 = (1 : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ) r (Sum.inl s)) ∧
      (∀ r s, (η r (e (Sum.inl s))).2 = (1 : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℤ) r (Sum.inr s)) ∧
      ∀ r s, (((projMat e β).map (Int.castRingHom ℂ))⁻¹ *
        (of fun r s => toC (β r (e (Sum.inr s))) : Matrix (Fin 2 ⊕ Fin 2) (Fin 2) ℂ)) r s =
          toC (η r (e (Sum.inr s))) := by
  set M := projMat e β with hMdef
  have hη : ∀ r j, (∑ i, M⁻¹ r i • β i) j = ∑ i, M⁻¹ r i • β i j := by
    intro r j; simp only [Finset.sum_apply, Pi.smul_apply]
  refine ⟨fun r => ∑ i, M⁻¹ r i • β i, fun r => L.sum_mem fun i _ => L.smul_mem _ (hβ i),
    ?_, ?_, ?_⟩
  · intro r s
    beta_reduce
    rw [← Matrix.nonsing_inv_mul M hM, Matrix.mul_apply, hη, Prod.fst_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [Prod.smul_fst]; rfl
  · intro r s
    beta_reduce
    rw [← Matrix.nonsing_inv_mul M hM, Matrix.mul_apply, hη, Prod.snd_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [Prod.smul_snd]; rfl
  · intro r s
    have hinv : (M.map (Int.castRingHom ℂ))⁻¹ = (M⁻¹).map (Int.castRingHom ℂ) := by
      apply Matrix.inv_eq_left_inv
      rw [← Matrix.map_mul, Matrix.nonsing_inv_mul M hM]; simp
    beta_reduce
    rw [hinv, Matrix.mul_apply, hη, toC_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [toC_smul]; rfl

theorem sq_eq_one_or_four_le {m : ℤ} (h : m ≠ 0) : m ^ 2 = 1 ∨ 4 ≤ m ^ 2 := by
  by_cases h2 : 2 ≤ |m|
  · right; rw [← sq_abs]; nlinarith
  · left
    have : 0 < |m| := abs_pos.2 h
    rw [← sq_abs, show |m| = 1 by omega]; norm_num

/-- `24` is not a sum of two squares. -/
theorem sq_add_sq_ne {a b : ℤ} (h : a ^ 2 + b ^ 2 = 24) : False := by
  have a1 : -5 < a := by nlinarith [sq_nonneg b]
  have a2 : a < 5 := by nlinarith [sq_nonneg b]
  have b1 : -5 < b := by nlinarith [sq_nonneg a]
  have b2 : b < 5 := by nlinarith [sq_nonneg a]
  interval_cases a <;> interval_cases b <;> omega

end NarainLattice
