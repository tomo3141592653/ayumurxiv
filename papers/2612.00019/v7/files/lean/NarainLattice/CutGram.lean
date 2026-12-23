import NarainLattice.Classes
import NarainLattice.Covol
import NarainLattice.Lemma4
import Mathlib.LinearAlgebra.Dimension.OrzechProperty
import Mathlib.LinearAlgebra.Matrix.Adjugate

/-!
# The cut formula (Lemma T)

Let `a` be a set of tori, `b = aᶜ`, `N_a = L ∩ V_a`, `N_b = L ∩ V_b`, and suppose that both are
*tight*: `rank N_a = |a| - 1`, `rank N_b = |b| - 1`.  Then `L = N_a ⊕ N_b ⊕ ℤ w₁ ⊕ ℤ w₂`
(`exists_cut_pair`).

Instead of the projections to the planes `Π_a`, `Π_b` of the paper we use complex determinants.
`cutDet L a x` is the determinant of the `|a| × |a|` complex matrix whose rows are a basis of `N_a`
and the part of `x` on `a` (in the coordinates `b + i a` of `Height.lean`).  It is additive in `x`,
depends only on the part of `x` on `a`, and vanishes on `N_a`.

* `covolSq_eq_normSq_cutDet` : **the cut formula**
  `H(L)² = |A_a(w₁) A_b(w₂) - A_a(w₂) A_b(w₁)|²`, `A_a = cutDet L a`, `A_b = cutDet L aᶜ`.
* `cutDet_mul_conj_im` : `Im (A_a(x) conj A_a(y)) = covol(N_a)² ⟨x, y⟩_a` for `x, y ∈ L`, where
  `⟨x, y⟩_a = ∑_{i ∈ a} ⟨x_i, y_i⟩` (so that `det P_a = δ²` in the notation of the paper).
* `normSq_cutDet` : `|A_a(x)|² = covol(N_a ⊕ ℤ π_a(x))²`.
* `cutDet_class` : if `N_a = {∑ y_i v_i : h · y = 0}` (Lemma P), then
  `A_a(x) = ε (∏_{i ∈ a} v̂_i) ∑_{i ∈ a} h_i x̂_i / v̂_i`, `ε = ±1`, where `x̂ = toC x`.
* `cut_pair_indep` : `w₁, w₂` are independent modulo `N_a ⊕ N_b`.
* `finrank_add_one_of_related` : a set of pairwise related tori (at least two, not all) is tight.
-/

open Module Matrix

namespace NarainLattice

/-! ### A block-diagonal matrix with one row replaced in each block -/

section Block

variable {K : Type*} [CommRing K] {m n : Type*} [Fintype m] [DecidableEq m] [Fintype n]
  [DecidableEq n]

theorem det_block_updateRow (A : Matrix m m K) (B : Matrix n n K) (i : m) (j : n)
    (pa qa : m → K) (pb qb : n → K) :
    det (updateRow (updateRow (fromBlocks A 0 0 B) (Sum.inl i) (Sum.elim pa pb)) (Sum.inr j)
        (Sum.elim qa qb)) =
      det (updateRow A i pa) * det (updateRow B j qb) -
        det (updateRow A i qa) * det (updateRow B j pb) := by
  have hne : (Sum.inl i : m ⊕ n) ≠ Sum.inr j := Sum.inl_ne_inr
  let D : (m ⊕ n → K) → (m ⊕ n → K) → K := fun p q =>
    det (updateRow (updateRow (fromBlocks A 0 0 B) (Sum.inl i) p) (Sum.inr j) q)
  have hD : ∀ p q, D p q =
      det (updateRow (updateRow (fromBlocks A 0 0 B) (Sum.inl i) p) (Sum.inr j) q) :=
    fun _ _ => rfl
  have hq : ∀ p q q', D p (q + q') = D p q + D p q' := fun p q q' => by
    rw [hD, hD, hD, det_updateRow_add]
  have hp : ∀ p p' q, D (p + p') q = D p q + D p' q := by
    intro p p' q
    rw [hD, hD, hD, updateRow_comm _ hne (p + p') q, updateRow_comm _ hne p q,
      updateRow_comm _ hne p' q, det_updateRow_add]
  have hself : ∀ p, D p p = 0 := by
    intro p
    rw [hD]
    refine det_zero_of_row_eq hne ?_
    rw [updateRow_ne hne]
    simp
  have hanti : ∀ p q, D p q = - D q p := by
    intro p q
    have := hself (p + q)
    rw [hp, hq, hq, hself, hself] at this
    linear_combination this
  have key1 : ∀ pa' qa' qb', D (Sum.elim pa' 0) (Sum.elim qa' qb') =
      det (updateRow A i pa') * det (updateRow B j qb') := by
    intro pa' qa' qb'
    have : updateRow (updateRow (fromBlocks A 0 0 B) (Sum.inl i) (Sum.elim pa' 0)) (Sum.inr j)
        (Sum.elim qa' qb') =
        fromBlocks (updateRow A i pa') 0 (updateRow 0 j qa') (updateRow B j qb') := by
      ext (r | r) (c | c) <;> simp [updateRow_apply]
    rw [hD, this, det_fromBlocks_zero₁₂]
  have key2 : ∀ pa' pb' qb', D (Sum.elim pa' pb') (Sum.elim 0 qb') =
      det (updateRow A i pa') * det (updateRow B j qb') := by
    intro pa' pb' qb'
    have : updateRow (updateRow (fromBlocks A 0 0 B) (Sum.inl i) (Sum.elim pa' pb')) (Sum.inr j)
        (Sum.elim 0 qb') =
        fromBlocks (updateRow A i pa') (updateRow 0 i pb') 0 (updateRow B j qb') := by
      ext (r | r) (c | c) <;> simp [updateRow_apply]
    rw [hD, this, det_fromBlocks_zero₂₁]
  have hsplit : (Sum.elim pa pb : m ⊕ n → K) =
      Sum.elim pa (0 : n → K) + Sum.elim (0 : m → K) pb := by
    funext r
    rcases r with r | r <;> simp
  rw [← hD, hsplit, hp, key1, hanti (Sum.elim (0 : m → K) pb), key2]
  ring

end Block

theorem toC_ne_zero {x : ℤ × ℤ} (hx : x ≠ 0) : toC x ≠ 0 := by
  intro h
  have := one_le_normSq_toC hx
  rw [h, map_zero] at this
  linarith

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### The determinant `cutDetOf` for a given basis -/

section CutDetOf

variable {ρ : Type*} [Fintype ρ] [DecidableEq ρ] {a : Finset ι}

omit [Fintype ι] [DecidableEq ι] [DecidableEq ρ] in
theorem sum_comp_equiv_mem {M : Type*} [AddCommMonoid M] (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    (f : ι → M) : ∑ c, f (e c) = ∑ i ∈ a, f i := by
  rw [← Finset.sum_coe_sort a f]
  exact Equiv.sum_comp e fun i => f i

omit [Fintype ι] [DecidableEq ι] [DecidableEq ρ] in
theorem prod_comp_equiv_mem {M : Type*} [CommMonoid M] (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    (f : ι → M) : ∏ c, f (e c) = ∏ i ∈ a, f i := by
  rw [← Finset.prod_coe_sort a f]
  exact Equiv.prod_comp e fun i => f i

/-- The complex matrix with rows `n r` and one more row `x`, in the columns of the tori of `a`. -/
noncomputable def cutMat (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) (x : ι → ℤ × ℤ) :
    Matrix (ρ ⊕ Unit) (ρ ⊕ Unit) ℂ :=
  of fun r c => toC (Sum.elim n (fun _ => x) r (e c))

/-- The determinant of `cutMat`. -/
noncomputable def cutDetOf (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) (x : ι → ℤ × ℤ) :
    ℂ :=
  (cutMat n e x).det

omit [Fintype ι] [DecidableEq ι] [Fintype ρ] in
theorem cutMat_eq_updateRow (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    (x : ι → ℤ × ℤ) :
    cutMat n e x = updateRow (cutMat n e 0) (Sum.inr ()) fun c => toC (x (e c)) := by
  ext r c
  rcases r with r | ⟨⟩
  · simp [cutMat, updateRow_apply]
  · simp [cutMat, updateRow_apply]

omit [Fintype ι] [DecidableEq ι] in
theorem cutDetOf_add (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) (x y : ι → ℤ × ℤ) :
    cutDetOf n e (x + y) = cutDetOf n e x + cutDetOf n e y := by
  rw [cutDetOf, cutDetOf, cutDetOf, cutMat_eq_updateRow n e (x + y), cutMat_eq_updateRow n e x,
    cutMat_eq_updateRow n e y, ← det_updateRow_add]
  congr 1
  congr 1
  funext c
  simp [toC_add]

omit [Fintype ι] [DecidableEq ι] in
theorem cutDetOf_smul (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) (k : ℤ)
    (x : ι → ℤ × ℤ) : cutDetOf n e (k • x) = k * cutDetOf n e x := by
  rw [cutDetOf, cutDetOf, cutMat_eq_updateRow n e (k • x), cutMat_eq_updateRow n e x,
    ← det_updateRow_smul]
  congr 1
  congr 1
  funext c
  simp only [Pi.smul_apply, toC_smul, smul_eq_mul]

omit [Fintype ι] [DecidableEq ι] in
/-- `cutDetOf` depends only on the part of `x` on `a`. -/
theorem cutDetOf_congr (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) {x y : ι → ℤ × ℤ}
    (h : ∀ i ∈ a, x i = y i) : cutDetOf n e x = cutDetOf n e y := by
  rw [cutDetOf, cutDetOf]
  congr 1
  ext r c
  rcases r with r | ⟨⟩
  · simp [cutMat]
  · simp [cutMat, h _ (e c).2]

omit [Fintype ι] [DecidableEq ι] in
theorem cutDetOf_eq_zero_of_forall (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    {x : ι → ℤ × ℤ} (h : ∀ i ∈ a, x i = 0) : cutDetOf n e x = 0 := by
  refine det_eq_zero_of_row_eq_zero (Sum.inr ()) fun c => ?_
  simp [cutMat, h _ (e c).2, toC_zero]

omit [Fintype ι] [DecidableEq ι] in
theorem cutDetOf_self (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) (r : ρ) :
    cutDetOf n e (n r) = 0 := by
  refine det_zero_of_row_eq (Sum.inl_ne_inr (a := r) (b := ())) ?_
  funext c
  simp [cutMat]

omit [Fintype ι] [DecidableEq ι] in
theorem cutDetOf_eq_zero_of_mem_span (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    {x : ι → ℤ × ℤ} (hx : x ∈ Submodule.span ℤ (Set.range n)) : cutDetOf n e x = 0 := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨r, rfl⟩ := hx
    exact cutDetOf_self n e r
  | zero => exact cutDetOf_eq_zero_of_forall n e fun i _ => rfl
  | add x y _ _ hx hy => rw [cutDetOf_add, hx, hy, add_zero]
  | smul k x _ hx => rw [cutDetOf_smul, hx, mul_zero]

/-! ### The Hermitian products of the rows -/

omit [Fintype ι] [DecidableEq ι] [DecidableEq ρ] in
theorem cutMat_mul_conjTranspose (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    (x y : ι → ℤ × ℤ) (r s : ρ ⊕ Unit) :
    (cutMat n e x * (cutMat n e y)ᴴ) r s =
      ((∑ i ∈ a, ((Sum.elim n (fun _ => x) r i).1 * (Sum.elim n (fun _ => y) s i).1 +
        (Sum.elim n (fun _ => x) r i).2 * (Sum.elim n (fun _ => y) s i).2) : ℤ) : ℂ) +
      ((∑ i ∈ a, pr (Sum.elim n (fun _ => x) r i) (Sum.elim n (fun _ => y) s i) : ℤ) : ℂ) *
        Complex.I := by
  rw [Matrix.mul_apply]
  refine (sum_comp_equiv_mem e fun i => toC (Sum.elim n (fun _ => x) r i) *
    (starRingEnd ℂ) (toC (Sum.elim n (fun _ => y) s i))).trans ?_
  simp only [toC_mul_conj]
  push_cast
  rw [Finset.sum_add_distrib, Finset.sum_mul]

/-- The Gram matrix (over the tori of `a`) of the rows `n r`, `x` against the rows `n r`, `y`. -/
def cutGram (a : Finset ι) (n : ρ → ι → ℤ × ℤ) (x y : ι → ℤ × ℤ) : Matrix (ρ ⊕ Unit) (ρ ⊕ Unit) ℤ :=
  of fun r s => ∑ i ∈ a, ((Sum.elim n (fun _ => x) r i).1 * (Sum.elim n (fun _ => y) s i).1 +
    (Sum.elim n (fun _ => x) r i).2 * (Sum.elim n (fun _ => y) s i).2)

/-- The Gram matrix (over the tori of `a`) of the rows `n r`. -/
def cutGram₀ (a : Finset ι) (n : ρ → ι → ℤ × ℤ) : Matrix ρ ρ ℤ :=
  of fun r s => ∑ i ∈ a, ((n r i).1 * (n s i).1 + (n r i).2 * (n s i).2)

omit [Fintype ι] [DecidableEq ι] in
/-- `A(x) conj A(y) = det G(x, y) + i ⟨x, y⟩_a det G₀`, if the rows `n r` are isotropic and
orthogonal to `x` and `y` for the pairing. -/
theorem cutDetOf_mul_conj (n : ρ → ι → ℤ × ℤ) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) (x y : ι → ℤ × ℤ)
    (hiso : ∀ r s, ∑ i ∈ a, pr (n r i) (n s i) = 0) (hx : ∀ r, ∑ i ∈ a, pr (n r i) (x i) = 0)
    (hy : ∀ r, ∑ i ∈ a, pr (n r i) (y i) = 0) :
    cutDetOf n e x * (starRingEnd ℂ) (cutDetOf n e y) =
      ((cutGram a n x y).det : ℂ) +
        (((∑ i ∈ a, pr (x i) (y i)) * (cutGram₀ a n).det : ℤ) : ℂ) * Complex.I := by
  set G' : Matrix (ρ ⊕ Unit) (ρ ⊕ Unit) ℂ := (cutGram a n x y).map fun z : ℤ => (z : ℂ) with hG'
  set ω : ℤ := ∑ i ∈ a, pr (x i) (y i) with hω
  have hx' : ∀ s, ∑ i ∈ a, pr (x i) (n s i) = 0 := by
    intro s
    rw [← neg_eq_zero, ← Finset.sum_neg_distrib, ← hx s]
    exact Finset.sum_congr rfl fun i _ => (pr_comm _ _).symm
  have hprod : cutMat n e x * (cutMat n e y)ᴴ =
      updateRow G' (Sum.inr ()) (G' (Sum.inr ()) +
        ((ω : ℂ) * Complex.I) • (Pi.single (Sum.inr ()) 1 : ρ ⊕ Unit → ℂ)) := by
    ext r s
    rw [cutMat_mul_conjTranspose]
    rcases r with r | ⟨⟩ <;> rcases s with s | ⟨⟩
    · simp [updateRow_apply, hG', cutGram, hiso r s]
    · simp [updateRow_apply, hG', cutGram, hy r]
    · simp [updateRow_apply, hG', cutGram, hx' s]
    · simp [updateRow_apply, hG', cutGram, hω]
  have hcorner : det (updateRow G' (Sum.inr ()) (Pi.single (Sum.inr ()) 1 : ρ ⊕ Unit → ℂ)) =
      ((cutGram₀ a n).det : ℂ) := by
    have : updateRow G' (Sum.inr ()) (Pi.single (Sum.inr ()) 1 : ρ ⊕ Unit → ℂ) =
        fromBlocks ((cutGram₀ a n).map fun z : ℤ => (z : ℂ))
          (of fun r _ => G' (Sum.inl r) (Sum.inr ())) 0 (1 : Matrix Unit Unit ℂ) := by
      ext r s
      rcases r with r | ⟨⟩ <;> rcases s with s | ⟨⟩
      · simp [updateRow_apply, hG', cutGram, cutGram₀]
      · simp [updateRow_apply]
      · simp [updateRow_apply]
      · simp [updateRow_apply]
    rw [this, det_fromBlocks_zero₂₁, det_one, mul_one, ← Int.cast_det]
  have hdet : cutDetOf n e x * (starRingEnd ℂ) (cutDetOf n e y) =
      det (cutMat n e x * (cutMat n e y)ᴴ) := by
    rw [det_mul, det_conjTranspose]
    rfl
  rw [hdet, hprod, det_updateRow_add, updateRow_eq_self, det_updateRow_smul, hcorner, hG',
    ← Int.cast_det]
  push_cast
  ring

end CutDetOf

/-! ### The cut formula for given bases -/

section Cut

variable {ρa ρb : Type*} [Fintype ρa] [DecidableEq ρa] [Fintype ρb] [DecidableEq ρb]
  {a : Finset ι}

/-- The rows of the two blocks, put side by side, are indexed by all the tori. -/
def cutEquiv (eA : ρa ⊕ Unit ≃ {i // i ∈ a}) (eB : ρb ⊕ Unit ≃ {i // i ∈ aᶜ}) :
    (ρa ⊕ Unit) ⊕ (ρb ⊕ Unit) ≃ ι where
  toFun := Sum.elim (fun c => (eA c : ι)) fun c => (eB c : ι)
  invFun i := if h : i ∈ a then Sum.inl (eA.symm ⟨i, h⟩)
    else Sum.inr (eB.symm ⟨i, Finset.mem_compl.2 h⟩)
  left_inv := by
    rintro (c | c)
    · simp [(eA c).2]
    · have : (eB c : ι) ∉ a := Finset.mem_compl.1 (eB c).2
      simp [this]
  right_inv := by
    intro i
    by_cases h : i ∈ a <;> simp [h]

omit [Fintype ρa] [DecidableEq ρa] [Fintype ρb] [DecidableEq ρb] in
@[simp] theorem cutEquiv_inl (eA : ρa ⊕ Unit ≃ {i // i ∈ a}) (eB : ρb ⊕ Unit ≃ {i // i ∈ aᶜ})
    (c : ρa ⊕ Unit) : cutEquiv eA eB (Sum.inl c) = eA c := rfl

omit [Fintype ρa] [DecidableEq ρa] [Fintype ρb] [DecidableEq ρb] in
@[simp] theorem cutEquiv_inr (eA : ρa ⊕ Unit ≃ {i // i ∈ a}) (eB : ρb ⊕ Unit ≃ {i // i ∈ aᶜ})
    (c : ρb ⊕ Unit) : cutEquiv eA eB (Sum.inr c) = eB c := rfl

/-- The determinant of the matrix with rows `N_a`, `w₁`, `N_b`, `w₂`. -/
theorem det_cut (nA : ρa → ι → ℤ × ℤ) (nB : ρb → ι → ℤ × ℤ) (hA : ∀ r, ∀ i ∉ a, nA r i = 0)
    (hB : ∀ r, ∀ i ∈ a, nB r i = 0) (eA : ρa ⊕ Unit ≃ {i // i ∈ a})
    (eB : ρb ⊕ Unit ≃ {i // i ∈ aᶜ}) (w₁ w₂ : ι → ℤ × ℤ) :
    det (of fun (r c : (ρa ⊕ Unit) ⊕ (ρb ⊕ Unit)) =>
        toC (Sum.elim (Sum.elim nA fun _ => w₁) (Sum.elim nB fun _ => w₂) r
          (cutEquiv eA eB c))) =
      cutDetOf nA eA w₁ * cutDetOf nB eB w₂ - cutDetOf nA eA w₂ * cutDetOf nB eB w₁ := by
  have hA' : ∀ r c, nA r (eB c) = 0 := fun r c => hA r _ (Finset.mem_compl.1 (eB c).2)
  have hB' : ∀ r c, nB r (eA c) = 0 := fun r c => hB r _ (eA c).2
  have hmat : (of fun (r c : (ρa ⊕ Unit) ⊕ (ρb ⊕ Unit)) =>
        toC (Sum.elim (Sum.elim nA fun _ => w₁) (Sum.elim nB fun _ => w₂) r
          (cutEquiv eA eB c))) =
      updateRow (updateRow (fromBlocks (cutMat nA eA 0) 0 0 (cutMat nB eB 0))
        (Sum.inl (Sum.inr ())) (Sum.elim (fun c => toC (w₁ (eA c))) fun c => toC (w₁ (eB c))))
        (Sum.inr (Sum.inr ())) (Sum.elim (fun c => toC (w₂ (eA c))) fun c => toC (w₂ (eB c))) := by
    ext r c
    rcases r with (r | ⟨⟩) | (r | ⟨⟩) <;> rcases c with c | c <;>
      simp [cutMat, updateRow_apply, hA', hB', toC_zero]
  rw [hmat, det_block_updateRow, cutDetOf, cutDetOf, cutDetOf, cutDetOf,
    cutMat_eq_updateRow nA eA w₁, cutMat_eq_updateRow nB eB w₂, cutMat_eq_updateRow nA eA w₂,
    cutMat_eq_updateRow nB eB w₁]

/-- **The cut formula**, for given bases of `N_a` and `N_b`. -/
theorem covolSq_eq_normSq_cutDetOf {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (bA : Basis ρa ℤ ↥(L ⊓ supportedOn (a : Set ι)))
    (bB : Basis ρb ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)))
    (eA : ρa ⊕ Unit ≃ {i // i ∈ a}) (eB : ρb ⊕ Unit ≃ {i // i ∈ aᶜ}) {w₁ w₂ : ι → ℤ × ℤ}
    (hw₁ : w₁ ∈ L) (hw₂ : w₂ ∈ L)
    (hspan : L ≤ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ⊔
      Submodule.span ℤ {w₁, w₂}) :
    (covolSq L : ℝ) = Complex.normSq
      (cutDetOf (fun r => (bA r : ι → ℤ × ℤ)) eA w₁ * cutDetOf (fun r => (bB r : ι → ℤ × ℤ)) eB w₂ -
        cutDetOf (fun r => (bA r : ι → ℤ × ℤ)) eA w₂ *
          cutDetOf (fun r => (bB r : ι → ℤ × ℤ)) eB w₁) := by
  have hAL : ∀ r, (bA r : ι → ℤ × ℤ) ∈ L := fun r => (Submodule.mem_inf.1 (bA r).2).1
  have hBL : ∀ r, (bB r : ι → ℤ × ℤ) ∈ L := fun r => (Submodule.mem_inf.1 (bB r).2).1
  let F : (ρa ⊕ Unit) ⊕ (ρb ⊕ Unit) → L :=
    Sum.elim (Sum.elim (fun r => ⟨(bA r : ι → ℤ × ℤ), hAL r⟩) fun _ => ⟨w₁, hw₁⟩)
      (Sum.elim (fun r => ⟨(bB r : ι → ℤ × ℤ), hBL r⟩) fun _ => ⟨w₂, hw₂⟩)
  have hFc : ∀ r, (F r : ι → ℤ × ℤ) =
      Sum.elim (Sum.elim (fun r => (bA r : ι → ℤ × ℤ)) fun _ => w₁)
        (Sum.elim (fun r => (bB r : ι → ℤ × ℤ)) fun _ => w₂) r := by
    rintro ((r | r) | (r | r)) <;> rfl
  have hS : ∀ l ∈ L, l ∈ Submodule.span ℤ (Set.range fun r => (F r : ι → ℤ × ℤ)) := by
    intro l hl
    have hAle : L ⊓ supportedOn (a : Set ι) ≤
        Submodule.span ℤ (Set.range fun r => (F r : ι → ℤ × ℤ)) := by
      intro x hx
      have h1 : (⟨x, hx⟩ : ↥(L ⊓ supportedOn (a : Set ι))) ∈ Submodule.span ℤ (Set.range bA) := by
        rw [bA.span_eq]; trivial
      have h2 := Submodule.mem_map_of_mem (f := (L ⊓ supportedOn (a : Set ι)).subtype) h1
      rw [Submodule.map_span] at h2
      refine Submodule.span_le.2 ?_ h2
      rintro _ ⟨_, ⟨r, rfl⟩, rfl⟩
      exact Submodule.subset_span ⟨Sum.inl (Sum.inl r), rfl⟩
    have hBle : L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ≤
        Submodule.span ℤ (Set.range fun r => (F r : ι → ℤ × ℤ)) := by
      intro x hx
      have h1 : (⟨x, hx⟩ : ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι))) ∈
          Submodule.span ℤ (Set.range bB) := by
        rw [bB.span_eq]; trivial
      have h2 := Submodule.mem_map_of_mem
        (f := (L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)).subtype) h1
      rw [Submodule.map_span] at h2
      refine Submodule.span_le.2 ?_ h2
      rintro _ ⟨_, ⟨r, rfl⟩, rfl⟩
      exact Submodule.subset_span ⟨Sum.inr (Sum.inl r), rfl⟩
    have hWle : Submodule.span ℤ {w₁, w₂} ≤
        Submodule.span ℤ (Set.range fun r => (F r : ι → ℤ × ℤ)) := by
      rw [Submodule.span_le]
      intro x hx
      rcases hx with hx | hx
      · rw [hx]; exact Submodule.subset_span ⟨Sum.inl (Sum.inr ()), rfl⟩
      · rw [Set.mem_singleton_iff.1 hx]; exact Submodule.subset_span ⟨Sum.inr (Sum.inr ()), rfl⟩
    exact sup_le (sup_le hAle hBle) hWle (hspan hl)
  have hspanL : ⊤ ≤ Submodule.span ℤ (Set.range F) := by
    rintro ⟨l, hl⟩ -
    have h1 := hS l hl
    have h2 : (fun r => (F r : ι → ℤ × ℤ)) = L.subtype ∘ F := rfl
    rw [h2, Set.range_comp, ← Submodule.map_span] at h1
    obtain ⟨l', hl', hl''⟩ := h1
    have : l' = ⟨l, hl⟩ := Subtype.ext hl''
    rwa [this] at hl'
  have hcard : Fintype.card ((ρa ⊕ Unit) ⊕ (ρb ⊕ Unit)) = finrank ℤ L := by
    rw [hL.finrank_eq]; exact Fintype.card_congr (cutEquiv eA eB)
  obtain ⟨β, hβ⟩ : ∃ β : Basis ((ρa ⊕ Unit) ⊕ (ρb ⊕ Unit)) ℤ L, ⇑β = F :=
    ⟨_, coe_basisOfTopLeSpanOfCardEqFinrank F hspanL hcard⟩
  have h1 := heightSq_eq_covolSq hL (β.reindex (cutEquiv eA eB))
  have hdc := det_cut (fun r => (bA r : ι → ℤ × ℤ)) (fun r => (bB r : ι → ℤ × ℤ))
    (fun r i hi => (Submodule.mem_inf.1 (bA r).2).2 i (by simpa using hi))
    (fun r i hi => (Submodule.mem_inf.1 (bB r).2).2 i (by simpa using hi)) eA eB w₁ w₂
  rw [← h1, heightSq, ← hdc, ← det_submatrix_equiv_self (cutEquiv eA eB)]
  congr 2
  ext r c
  simp only [submatrix_apply, cMat, of_apply, Basis.reindex_apply, Equiv.symm_apply_apply, hβ, hFc]

end Cut

/-! ### The pair `w₁, w₂` -/

/-- A saturated sublattice of corank two has a complement spanned by two vectors. -/
theorem exists_pair_of_saturated (L K : Submodule ℤ (ι → ℤ × ℤ)) (hKL : K ≤ L)
    (hsat : ∀ (r : ℤ) (m : ι → ℤ × ℤ), r ≠ 0 → m ∈ L → r • m ∈ K → m ∈ K)
    (hrk : finrank ℤ K + 2 = finrank ℤ L) :
    ∃ w₁ ∈ L, ∃ w₂ ∈ L, L ≤ K ⊔ Submodule.span ℤ {w₁, w₂} := by
  let K' : Submodule ℤ L := K.comap L.subtype
  have htf : Module.IsTorsionFree ℤ (↥L ⧸ K') := Module.IsTorsionFree.of_smul_eq_zero (by
    intro r q h
    obtain ⟨m, rfl⟩ := Submodule.Quotient.mk_surjective K' q
    by_cases hr : r = 0
    · exact Or.inl hr
    · right
      rw [← Submodule.Quotient.mk_smul, Submodule.Quotient.mk_eq_zero] at h
      rw [Submodule.Quotient.mk_eq_zero]
      exact hsat r m.1 hr m.2 h)
  have hfr : finrank ℤ (↥L ⧸ K') = 2 := by
    have h1 := Submodule.finrank_quotient_add_finrank K'
    have h2 : finrank ℤ K' = finrank ℤ K := (Submodule.comapSubtypeEquivOfLe hKL).finrank_eq
    omega
  let bQ := Module.finBasisOfFinrankEq ℤ (↥L ⧸ K') hfr
  obtain ⟨w₁, hw₁⟩ := Submodule.Quotient.mk_surjective K' (bQ 0)
  obtain ⟨w₂, hw₂⟩ := Submodule.Quotient.mk_surjective K' (bQ 1)
  refine ⟨w₁.1, w₁.2, w₂.1, w₂.2, fun l hl => ?_⟩
  have h3 := bQ.sum_repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩)
  rw [Fin.sum_univ_two] at h3
  have h4 : Submodule.Quotient.mk (p := K')
      (bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 0 • w₁ +
        bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 1 • w₂) =
      Submodule.Quotient.mk ⟨l, hl⟩ := by
    rw [Submodule.Quotient.mk_add, Submodule.Quotient.mk_smul, Submodule.Quotient.mk_smul, hw₁,
      hw₂]
    exact h3
  have h5 := (Submodule.Quotient.eq K').1 h4
  have h6 : bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 0 • w₁.1 +
      bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 1 • w₂.1 - l ∈ K := h5
  have h7 : l = -(bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 0 • w₁.1 +
      bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 1 • w₂.1 - l) +
      (bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 0 • w₁.1 +
      bQ.repr (Submodule.Quotient.mk (p := K') ⟨l, hl⟩) 1 • w₂.1) := by abel
  rw [h7]
  refine Submodule.add_mem_sup (K.neg_mem h6) ?_
  exact Submodule.add_mem _ (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
    (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))

theorem inf_supportedOn_inf_compl (L : Submodule ℤ (ι → ℤ × ℤ)) (a : Finset ι) :
    (L ⊓ supportedOn (a : Set ι)) ⊓ (L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) = ⊥ := by
  rw [eq_bot_iff]
  rintro x ⟨hx, hy⟩
  have h1 := (Submodule.mem_inf.1 hx).2
  have h2 := (Submodule.mem_inf.1 hy).2
  rw [Submodule.mem_bot]
  funext i
  by_cases hia : i ∈ a
  · exact h2 i (by simpa using hia)
  · exact h1 i (by simpa using hia)

/-- `N_a ⊕ N_b` is saturated in `L`. -/
theorem sup_saturated {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) (a : Finset ι)
    (r : ℤ) (m : ι → ℤ × ℤ) (hr : r ≠ 0)
    (hrm : r • m ∈ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) :
    m ∈ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
  obtain ⟨xa, hxa, xb, hxb, hsum⟩ := Submodule.mem_sup.1 hrm
  have hxa' := Submodule.mem_inf.1 hxa
  have hxb' := Submodule.mem_inf.1 hxb
  have e1 : r • (fun i => if i ∈ a then m i else 0) = xa := by
    funext i
    have h0 := congrFun hsum i
    by_cases hia : i ∈ a
    · have hb0 : xb i = 0 := hxb'.2 i (by simpa using hia)
      rw [Pi.add_apply, hb0, add_zero] at h0
      rw [h0]
      simp only [Pi.smul_apply, if_pos hia]
    · have ha0 : xa i = 0 := hxa'.2 i (by simpa using hia)
      simp only [Pi.smul_apply, if_neg hia, smul_zero, ha0]
  have e2 : r • (fun i => if i ∈ a then 0 else m i) = xb := by
    funext i
    have h0 := congrFun hsum i
    by_cases hia : i ∈ a
    · have hb0 : xb i = 0 := hxb'.2 i (by simpa using hia)
      simp only [Pi.smul_apply, if_pos hia, smul_zero, hb0]
    · have ha0 : xa i = 0 := hxa'.2 i (by simpa using hia)
      rw [Pi.add_apply, ha0, zero_add] at h0
      rw [h0]
      simp only [Pi.smul_apply, if_neg hia]
  have h1 : (fun i => if i ∈ a then m i else 0) ∈ L ⊓ supportedOn (a : Set ι) := by
    refine Submodule.mem_inf.2 ⟨hL.saturated r _ hr (e1 ▸ hxa'.1), fun i hi => ?_⟩
    have : i ∉ a := by simpa using hi
    simp only [if_neg this]
  have h2 : (fun i => if i ∈ a then 0 else m i) ∈
      L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
    refine Submodule.mem_inf.2 ⟨hL.saturated r _ hr (e2 ▸ hxb'.1), fun i hi => ?_⟩
    have : i ∈ a := by simpa using hi
    simp only [if_pos this]
  have h3 : m = (fun i => if i ∈ a then m i else 0) + fun i => if i ∈ a then 0 else m i := by
    funext i
    by_cases hia : i ∈ a <;> simp [hia]
  rw [h3]
  exact Submodule.add_mem_sup h1 h2

/-- **The pair `w₁, w₂`**: if `a` and `aᶜ` are tight, `L = N_a ⊕ N_b ⊕ ℤ w₁ ⊕ ℤ w₂`. -/
theorem exists_cut_pair {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) (a : Finset ι)
    (hta : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    (htb : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card) :
    ∃ w₁ ∈ L, ∃ w₂ ∈ L, L ≤ L ⊓ supportedOn (a : Set ι) ⊔
      L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ⊔ Submodule.span ℤ {w₁, w₂} := by
  refine exists_pair_of_saturated L
    (L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι))
    (sup_le inf_le_left inf_le_left)
    (fun r m hr _ hrm => sup_saturated hL a r m hr hrm) ?_
  have h1 := finrank_sup_of_disjoint (L ⊓ supportedOn (a : Set ι))
    (L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) (inf_supportedOn_inf_compl L a)
  have h2 := Finset.card_add_card_compl a
  have h3 := hL.finrank_eq
  omega

/-! ### The determinant `cutDet` -/

open Classical in
/-- `A_a(x)`: the determinant of the complex matrix whose rows are a basis of `N_a = L ∩ V_a` and
the part of `x` on `a` (zero unless `a` is tight). -/
noncomputable def cutDet (L : Submodule ℤ (ι → ℤ × ℤ)) (a : Finset ι) (x : ι → ℤ × ℤ) : ℂ :=
  if h : Nonempty (Free.ChooseBasisIndex ℤ ↥(L ⊓ supportedOn (a : Set ι)) ⊕ Unit ≃ {i // i ∈ a})
  then cutDetOf (fun r => ((Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)) r :
    ↥(L ⊓ supportedOn (a : Set ι))) : ι → ℤ × ℤ)) h.some x
  else 0

open Classical in
theorem cutDet_spec (L : Submodule ℤ (ι → ℤ × ℤ)) (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) :
    ∃ e : Free.ChooseBasisIndex ℤ ↥(L ⊓ supportedOn (a : Set ι)) ⊕ Unit ≃ {i // i ∈ a},
      cutDet L a = cutDetOf (fun r => ((Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)) r :
        ↥(L ⊓ supportedOn (a : Set ι))) : ι → ℤ × ℤ)) e := by
  have hc : Fintype.card (Free.ChooseBasisIndex ℤ ↥(L ⊓ supportedOn (a : Set ι)) ⊕ Unit) =
      Fintype.card {i // i ∈ a} := by
    rw [Fintype.card_sum, ← Module.finrank_eq_card_chooseBasisIndex, Fintype.card_unit,
      Fintype.card_coe, ht]
  have hne : Nonempty (Free.ChooseBasisIndex ℤ ↥(L ⊓ supportedOn (a : Set ι)) ⊕ Unit ≃
      {i // i ∈ a}) := ⟨Fintype.equivOfCardEq hc⟩
  refine ⟨hne.some, ?_⟩
  funext x
  simp only [cutDet, dif_pos hne]

theorem cutDet_add {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) (x y : ι → ℤ × ℤ) :
    cutDet L a (x + y) = cutDet L a x + cutDet L a y := by
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  rw [he]; exact cutDetOf_add _ _ _ _

theorem cutDet_smul {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) (k : ℤ) (x : ι → ℤ × ℤ) :
    cutDet L a (k • x) = k * cutDet L a x := by
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  rw [he]; exact cutDetOf_smul _ _ _ _

/-- `A_a(x)` depends only on the part of `x` on `a`. -/
theorem cutDet_congr {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) {x y : ι → ℤ × ℤ}
    (h : ∀ i ∈ a, x i = y i) : cutDet L a x = cutDet L a y := by
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  rw [he]; exact cutDetOf_congr _ _ h

theorem cutDet_eq_zero_of_forall {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) {x : ι → ℤ × ℤ}
    (h : ∀ i ∈ a, x i = 0) : cutDet L a x = 0 := by
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  rw [he]; exact cutDetOf_eq_zero_of_forall _ _ h

omit [Fintype ι] [DecidableEq ι] in
theorem mem_span_range_basis {M : Submodule ℤ (ι → ℤ × ℤ)} {ρ : Type*} (b : Basis ρ ℤ M)
    {x : ι → ℤ × ℤ} (hx : x ∈ M) :
    x ∈ Submodule.span ℤ (Set.range fun r => (b r : ι → ℤ × ℤ)) := by
  have h1 : (⟨x, hx⟩ : M) ∈ Submodule.span ℤ (Set.range b) := by
    rw [b.span_eq]; trivial
  have h2 := Submodule.mem_map_of_mem (f := M.subtype) h1
  rw [Submodule.map_span, ← Set.range_comp] at h2
  exact h2

/-- `A_a` vanishes on `N_a`. -/
theorem cutDet_eq_zero_of_mem {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) {x : ι → ℤ × ℤ}
    (hx : x ∈ L ⊓ supportedOn (a : Set ι)) : cutDet L a x = 0 := by
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  rw [he]
  exact cutDetOf_eq_zero_of_mem_span _ _ (mem_span_range_basis _ hx)

/-- `A_a` vanishes on `N_a ⊕ N_b`. -/
theorem cutDet_eq_zero_of_mem_sup {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) {x : ι → ℤ × ℤ}
    (hx : x ∈ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) :
    cutDet L a x = 0 := by
  obtain ⟨xa, hxa, xb, hxb, rfl⟩ := Submodule.mem_sup.1 hx
  rw [cutDet_add ht, cutDet_eq_zero_of_mem ht hxa, zero_add]
  exact cutDet_eq_zero_of_forall ht fun i hi =>
    (Submodule.mem_inf.1 hxb).2 i (by simpa using hi)

/-- The same with the roles of `a` and `aᶜ` exchanged. -/
theorem cutDet_compl_eq_zero_of_mem_sup {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    (ht : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card)
    {x : ι → ℤ × ℤ}
    (hx : x ∈ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) :
    cutDet L aᶜ x = 0 := by
  obtain ⟨xa, hxa, xb, hxb, rfl⟩ := Submodule.mem_sup.1 hx
  rw [cutDet_add ht, cutDet_eq_zero_of_mem ht hxb, add_zero]
  exact cutDet_eq_zero_of_forall ht fun i hi =>
    (Submodule.mem_inf.1 hxa).2 i (by simpa using hi)

/-- **The cut formula.**  If `a` and `aᶜ` are tight and `L = N_a ⊕ N_b ⊕ ℤ w₁ ⊕ ℤ w₂`, then
`H(L)² = |A_a(w₁) A_b(w₂) - A_a(w₂) A_b(w₁)|²`. -/
theorem covolSq_eq_normSq_cutDet {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    {a : Finset ι} (hta : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    (htb : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card)
    {w₁ w₂ : ι → ℤ × ℤ} (hw₁ : w₁ ∈ L) (hw₂ : w₂ ∈ L)
    (hspan : L ≤ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ⊔
      Submodule.span ℤ {w₁, w₂}) :
    (covolSq L : ℝ) = Complex.normSq
      (cutDet L a w₁ * cutDet L aᶜ w₂ - cutDet L a w₂ * cutDet L aᶜ w₁) := by
  obtain ⟨eA, heA⟩ := cutDet_spec L a hta
  obtain ⟨eB, heB⟩ := cutDet_spec L aᶜ htb
  rw [heA, heB]
  exact covolSq_eq_normSq_cutDetOf hL _ _ eA eB hw₁ hw₂ hspan

/-- `w₁, w₂` are independent modulo `N_a ⊕ N_b`. -/
theorem cut_pair_indep {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    {a : Finset ι} (hta : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    (htb : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card)
    {w₁ w₂ : ι → ℤ × ℤ} (hw₁ : w₁ ∈ L) (hw₂ : w₂ ∈ L)
    (hspan : L ≤ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ⊔
      Submodule.span ℤ {w₁, w₂}) (c₁ c₂ : ℤ)
    (h : c₁ • w₁ + c₂ • w₂ ∈
      L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) :
    c₁ = 0 ∧ c₂ = 0 := by
  have hf := covolSq_eq_normSq_cutDet hL hta htb hw₁ hw₂ hspan
  have hpos : (0 : ℝ) < covolSq L := by exact_mod_cast covolSq_pos L
  have hD : cutDet L a w₁ * cutDet L aᶜ w₂ - cutDet L a w₂ * cutDet L aᶜ w₁ ≠ 0 := by
    intro h0
    rw [h0, map_zero] at hf
    linarith
  have hA := cutDet_eq_zero_of_mem_sup hta h
  have hB := cutDet_compl_eq_zero_of_mem_sup htb h
  rw [cutDet_add hta, cutDet_smul hta, cutDet_smul hta] at hA
  rw [cutDet_add htb, cutDet_smul htb, cutDet_smul htb] at hB
  have e1 : (c₁ : ℂ) * (cutDet L a w₁ * cutDet L aᶜ w₂ - cutDet L a w₂ * cutDet L aᶜ w₁) = 0 := by
    linear_combination cutDet L aᶜ w₂ * hA - cutDet L a w₂ * hB
  have e2 : (c₂ : ℂ) * (cutDet L a w₁ * cutDet L aᶜ w₂ - cutDet L a w₂ * cutDet L aᶜ w₁) = 0 := by
    linear_combination cutDet L a w₁ * hB - cutDet L aᶜ w₁ * hA
  constructor
  · exact_mod_cast (mul_eq_zero.1 e1).resolve_right hD
  · exact_mod_cast (mul_eq_zero.1 e2).resolve_right hD

/-! ### The imaginary part and the norm -/

omit [DecidableEq ι] in
theorem sum_pr_eq_omega_of_supportedOn {a : Finset ι} {x : ι → ℤ × ℤ}
    (hx : x ∈ supportedOn (a : Set ι)) (y : ι → ℤ × ℤ) :
    ∑ i ∈ a, pr (x i) (y i) = omega x y := by
  rw [omega]
  refine Finset.sum_subset (Finset.subset_univ a) fun i _ hi => ?_
  rw [hx i (by simpa using hi), pr_zero_left]

omit [DecidableEq ι] in
theorem cutGram₀_eq_gramG {a : Finset ι} {ρ : Type*} (n : ρ → ι → ℤ × ℤ)
    (hn : ∀ r, n r ∈ supportedOn (a : Set ι)) : cutGram₀ a n = gramG n := by
  ext r s
  simp only [cutGram₀, gramG, of_apply]
  refine Finset.sum_subset (Finset.subset_univ a) fun i _ hi => ?_
  rw [hn r i (by simpa using hi)]
  simp

/-- **`Im (A_a(x) conj A_a(y)) = covol(N_a)² ⟨x, y⟩_a`** for `x, y ∈ L`. -/
theorem cutDet_mul_conj_im {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    {a : Finset ι} (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    {x y : ι → ℤ × ℤ} (hx : x ∈ L) (hy : y ∈ L) :
    (cutDet L a x * (starRingEnd ℂ) (cutDet L a y)).im =
      (covolSq (L ⊓ supportedOn (a : Set ι)) : ℝ) * (∑ i ∈ a, pr (x i) (y i) : ℤ) := by
  classical
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  have hmem : ∀ r, ((Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)) r :
      ↥(L ⊓ supportedOn (a : Set ι))) : ι → ℤ × ℤ) ∈ L ⊓ supportedOn (a : Set ι) :=
    fun r => (Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)) r).2
  have hpair : ∀ r, ∀ z ∈ L, ∑ i ∈ a,
      pr (((Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)) r :
        ↥(L ⊓ supportedOn (a : Set ι))) : ι → ℤ × ℤ) i) (z i) = 0 := by
    intro r z hz
    rw [sum_pr_eq_omega_of_supportedOn (Submodule.mem_inf.1 (hmem r)).2]
    exact hL.isotropic _ (Submodule.mem_inf.1 (hmem r)).1 _ hz
  have h1 := cutDetOf_mul_conj _ e x y
    (fun r s => hpair r _ (Submodule.mem_inf.1 (hmem s)).1) (fun r => hpair r x hx)
    (fun r => hpair r y hy)
  rw [he, h1, cutGram₀_eq_gramG _ fun r => (Submodule.mem_inf.1 (hmem r)).2,
    ← covolSq_eq (Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)))]
  simp [mul_comm]

/-- `|A_a(x)|²` is the Gram determinant (over the tori of `a`) of a basis of `N_a` and `x`. -/
theorem normSq_cutDetOf {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    {a : Finset ι} {ρ : Type*} [Fintype ρ] [DecidableEq ρ]
    (b : Basis ρ ℤ ↥(L ⊓ supportedOn (a : Set ι))) (e : ρ ⊕ Unit ≃ {i // i ∈ a})
    {x : ι → ℤ × ℤ} (hx : x ∈ L) :
    Complex.normSq (cutDetOf (fun r => (b r : ι → ℤ × ℤ)) e x) =
      ((cutGram a (fun r => (b r : ι → ℤ × ℤ)) x x).det : ℝ) := by
  have hpair : ∀ r, ∀ z ∈ L, ∑ i ∈ a, pr ((b r : ι → ℤ × ℤ) i) (z i) = 0 := by
    intro r z hz
    rw [sum_pr_eq_omega_of_supportedOn (Submodule.mem_inf.1 (b r).2).2]
    exact hL.isotropic _ (Submodule.mem_inf.1 (b r).2).1 _ hz
  have h1 := cutDetOf_mul_conj (fun r => (b r : ι → ℤ × ℤ)) e x x
    (fun r s => hpair r _ (Submodule.mem_inf.1 (b s).2).1) (fun r => hpair r x hx)
    (fun r => hpair r x hx)
  rw [Complex.mul_conj] at h1
  have h2 := congrArg Complex.re h1
  simpa using h2

/-- **`|A_a(x)|² = covol(N_a ⊕ ℤ π_a(x))²`** for `x ∈ L` whose part on `a` is not in `L`. -/
theorem normSq_cutDet {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    {a : Finset ι} (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    {x : ι → ℤ × ℤ} (hx : x ∈ L) (hxa : (fun i => if i ∈ a then x i else 0) ∉ L) :
    Complex.normSq (cutDet L a x) =
      (covolSq (L ⊓ supportedOn (a : Set ι) ⊔
        Submodule.span ℤ {fun i => if i ∈ a then x i else 0}) : ℝ) := by
  classical
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  set b := Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)) with hb
  set xa : ι → ℤ × ℤ := fun i => if i ∈ a then x i else 0 with hxa'
  have hxas : xa ∈ supportedOn (a : Set ι) := by
    intro i hi
    have : i ∉ a := by simpa using hi
    simp only [hxa', if_neg this]
  let f : Free.ChooseBasisIndex ℤ ↥(L ⊓ supportedOn (a : Set ι)) ⊕ Unit → ι → ℤ × ℤ :=
    Sum.elim (fun r => (b r : ι → ℤ × ℤ)) fun _ => xa
  have hli : LinearIndependent ℤ f := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    rw [Fintype.sum_sum_type] at hg
    simp only [f, Sum.elim_inl, Sum.elim_inr, Finset.univ_unique, Finset.sum_singleton] at hg
    have hsumN : ∑ r, g (Sum.inl r) • (b r : ι → ℤ × ℤ) ∈ L ⊓ supportedOn (a : Set ι) :=
      Submodule.sum_mem _ fun r _ => Submodule.smul_mem _ _ (b r).2
    have hg0 : g (Sum.inr default) = 0 := by
      by_contra hne
      have : g (Sum.inr default) • xa ∈ L := by
        have h1 : g (Sum.inr default) • xa = -∑ r, g (Sum.inl r) • (b r : ι → ℤ × ℤ) :=
          eq_neg_of_add_eq_zero_right hg
        rw [h1]
        exact L.neg_mem (Submodule.mem_inf.1 hsumN).1
      exact hxa (hL.saturated _ _ hne this)
    rw [hg0, zero_smul, add_zero] at hg
    have hg' : ∑ r, g (Sum.inl r) • b r = 0 := by
      apply Subtype.ext
      rw [Submodule.coe_sum]
      simpa only [Submodule.coe_smul, Submodule.coe_zero] using hg
    have h2 := Fintype.linearIndependent_iff.1 b.linearIndependent (fun r => g (Sum.inl r)) hg'
    rintro (r | u)
    · exact h2 r
    · rw [Subsingleton.elim u default]; exact hg0
  have hrange : Submodule.span ℤ (Set.range f) =
      L ⊓ supportedOn (a : Set ι) ⊔ Submodule.span ℤ {xa} := by
    have hr : Set.range f = (Set.range fun r => (b r : ι → ℤ × ℤ)) ∪ {xa} := by
      simp only [f, Set.Sum.elim_range, Set.range_const]
    rw [hr, Submodule.span_union]
    congr 1
    apply le_antisymm
    · rw [Submodule.span_le]
      rintro _ ⟨r, rfl⟩
      exact (b r).2
    · intro y hy
      exact mem_span_range_basis b hy
  have hbf : ∀ r, (((Basis.span hli).map (LinearEquiv.ofEq _ _ hrange) r :
      ↥(L ⊓ supportedOn (a : Set ι) ⊔ Submodule.span ℤ {xa})) : ι → ℤ × ℤ) = f r := by
    intro r
    rw [Basis.map_apply, LinearEquiv.coe_ofEq_apply, Basis.span_apply]
  have hcov := covolSq_eq ((Basis.span hli).map (LinearEquiv.ofEq _ _ hrange))
  rw [he, normSq_cutDetOf hL b e hx]
  have hG : (gramG fun r => (((Basis.span hli).map (LinearEquiv.ofEq _ _ hrange) r :
      ↥(L ⊓ supportedOn (a : Set ι) ⊔ Submodule.span ℤ {xa})) : ι → ℤ × ℤ)) =
      cutGram a (fun r => (b r : ι → ℤ × ℤ)) x x := by
    ext r s
    simp only [gramG, cutGram, of_apply, hbf]
    symm
    refine Finset.sum_subset_zero_on_sdiff (Finset.subset_univ a) (fun i hi => ?_) fun i hi => ?_
    · have hia : i ∉ a := (Finset.mem_sdiff.1 hi).2
      have h0 : ∀ r, f r i = 0 := by
        rintro (r | u)
        · exact (Submodule.mem_inf.1 (b r).2).2 i (by simpa using hia)
        · exact hxas i (by simpa using hia)
      rw [h0 r, h0 s]
      simp
    · have h1 : ∀ r, Sum.elim (fun r => (b r : ι → ℤ × ℤ)) (fun _ => x) r i = f r i := by
        rintro (r | u)
        · rfl
        · simp only [f, Sum.elim_inr, hxa', if_pos hi]
      rw [h1 r, h1 s]
  rw [← hG, hcov]

/-! ### The determinant on a class -/

/-- **The determinant on a class** (for a given basis).  If
`N_a = {∑ y_i v_i : h · y = 0}` with `h` primitive, then
`A_a(x) = ε (∏_{i ∈ a} v̂_i) ∑_{i ∈ a} h_i x̂_i / v̂_i` with `ε = ±1`. -/
theorem cutDetOf_class {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι} {v : ι → ℤ × ℤ}
    {h : ι → ℤ} (hv0 : ∀ i, v i ≠ 0) (hgcd : a.gcd h = 1)
    (hN : ∀ x, x ∈ L ⊓ supportedOn (a : Set ι) ↔ ∃ y : ι → ℤ, (∀ i ∉ a, y i = 0) ∧
      ∑ i ∈ a, h i * y i = 0 ∧ x = fun i => y i • v i)
    {ρ : Type*} [Fintype ρ] [DecidableEq ρ]
    (bA : Basis ρ ℤ ↥(L ⊓ supportedOn (a : Set ι))) (e : ρ ⊕ Unit ≃ {i // i ∈ a}) :
    ∃ ε : ℤ, ε * ε = 1 ∧ ∀ x : ι → ℤ × ℤ, cutDetOf (fun r => (bA r : ι → ℤ × ℤ)) e x =
      ε * (∏ i ∈ a, toC (v i)) * ∑ i ∈ a, h i * (toC (x i) / toC (v i)) := by
  classical
  have hV : ∀ i, toC (v i) ≠ 0 := fun i => toC_ne_zero (hv0 i)
  choose Y hY0 hYs hYv using fun r => (hN _).1 (bA r).2
  -- the integer matrix of the coefficients, with a zero last row
  let Y0 : Matrix (ρ ⊕ Unit) (ρ ⊕ Unit) ℤ :=
    of fun r c => Sum.elim (fun r' => Y r' (e c)) (fun _ => 0) r
  have hY0l : ∀ r c, Y0 (Sum.inl r) c = Y r (e c) := fun _ _ => rfl
  let m : ρ ⊕ Unit → ℤ := fun c => det (updateRow Y0 (Sum.inr ()) (Pi.single c 1))
  have hmdef : ∀ c, m c = det (updateRow Y0 (Sum.inr ()) (Pi.single c 1)) := fun _ => rfl
  have hdet : ∀ t : ρ ⊕ Unit → ℤ, det (updateRow Y0 (Sum.inr ()) t) = ∑ c, t c * m c := by
    intro t
    rw [det_eq_sum_mul_adjugate_row _ (Sum.inr ())]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [adjugate_apply, updateRow_self, updateRow_idem, hmdef]
  -- coefficients of a vector of the hyperplane in the basis
  have hcoef : ∀ y : ι → ℤ, (∀ i ∉ a, y i = 0) → ∑ i ∈ a, h i * y i = 0 →
      ∃ k : ρ → ℤ, ∀ i, y i = ∑ r, k r * Y r i := by
    intro y hy0 hys
    have hx := (hN _).2 ⟨y, hy0, hys, rfl⟩
    refine ⟨fun r => bA.repr ⟨_, hx⟩ r, fun i => ?_⟩
    have h1 := congrArg (fun z : ↥(L ⊓ supportedOn (a : Set ι)) => (z : ι → ℤ × ℤ) i)
      (bA.sum_repr ⟨_, hx⟩)
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply, hYv] at h1
    have h2 : (y i - ∑ r, bA.repr ⟨_, hx⟩ r * Y r i) • v i = 0 := by
      rw [sub_smul, Finset.sum_smul, sub_eq_zero, ← h1]
      exact Finset.sum_congr rfl fun r _ => by rw [mul_smul]
    exact sub_eq_zero.1 ((smul_eq_zero.1 h2).resolve_right (hv0 i))
  -- the cofactors are orthogonal to the hyperplane
  have hΘ : ∀ y : ι → ℤ, (∀ i ∉ a, y i = 0) → ∑ i ∈ a, h i * y i = 0 →
      ∑ c, y (e c) * m c = 0 := by
    intro y hy0 hys
    obtain ⟨k, hk⟩ := hcoef y hy0 hys
    have h1 : ∀ r, ∑ c, Y r (e c) * m c = 0 := by
      intro r
      have h2 := hdet fun c => Y r (e c)
      rw [← h2]
      refine det_zero_of_row_eq (Sum.inl_ne_inr (a := r) (b := ())) ?_
      rw [updateRow_ne Sum.inl_ne_inr, updateRow_self]
      rfl
    calc ∑ c, y (e c) * m c = ∑ c, ∑ r, k r * (Y r (e c) * m c) := by
          refine Finset.sum_congr rfl fun c _ => ?_
          rw [hk, Finset.sum_mul]
          exact Finset.sum_congr rfl fun r _ => by ring
      _ = ∑ r, k r * ∑ c, Y r (e c) * m c := by
          rw [Finset.sum_comm]
          exact Finset.sum_congr rfl fun r _ => by rw [Finset.mul_sum]
      _ = 0 := by simp [h1]
  -- a vector `z` with `h · z = 1`
  obtain ⟨z, hz⟩ := Finset.gcd_eq_sum_mul a h
  rw [hgcd] at hz
  let z' : ι → ℤ := fun i => if i ∈ a then z i else 0
  have hz'0 : ∀ i ∉ a, z' i = 0 := fun i hi => by simp only [z', if_neg hi]
  have hz' : ∑ i ∈ a, h i * z' i = 1 := by
    rw [hz]
    exact Finset.sum_congr rfl fun i hi => by simp only [z', if_pos hi]
  let yc : ρ ⊕ Unit → ι → ℤ := fun c₀ i => (if i = (e c₀ : ι) then 1 else 0) - h (e c₀) * z' i
  have hyc : ∀ c₀ i, yc c₀ i = (if i = (e c₀ : ι) then 1 else 0) - h (e c₀) * z' i :=
    fun _ _ => rfl
  have hyc0 : ∀ c₀, ∀ i ∉ a, yc c₀ i = 0 := by
    intro c₀ i hi
    have h1 : i ≠ (e c₀ : ι) := fun h' => hi (h' ▸ (e c₀).2)
    rw [hyc, if_neg h1, hz'0 i hi]
    ring
  have hycs : ∀ c₀, ∑ i ∈ a, h i * yc c₀ i = 0 := by
    intro c₀
    have s1 : ∑ i ∈ a, h i * (if i = (e c₀ : ι) then (1 : ℤ) else 0) = h (e c₀) := by
      rw [Finset.sum_eq_single (e c₀ : ι)]
      · simp
      · intro i _ hi; simp [hi]
      · intro h'; exact absurd (e c₀).2 h'
    have s2 : ∑ i ∈ a, h i * (h (e c₀) * z' i) = h (e c₀) * ∑ i ∈ a, h i * z' i := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by ring
    simp only [hyc, mul_sub, Finset.sum_sub_distrib]
    rw [s1, s2, hz', mul_one, sub_self]
  have hite : ∀ c₀ c : ρ ⊕ Unit,
      (if (e c : ι) = (e c₀ : ι) then (1 : ℤ) else 0) = if c = c₀ then 1 else 0 := by
    intro c₀ c
    by_cases hc : c = c₀
    · subst hc; simp
    · have : (e c : ι) ≠ (e c₀ : ι) := fun h' => hc (e.injective (Subtype.ext h'))
      simp [hc, this]
  set ε : ℤ := ∑ c, z' (e c) * m c with hε
  have hm : ∀ c₀, m c₀ = ε * h (e c₀) := by
    intro c₀
    have h1 := hΘ (yc c₀) (hyc0 c₀) (hycs c₀)
    have t1 : ∑ c, (if (e c : ι) = (e c₀ : ι) then (1 : ℤ) else 0) * m c = m c₀ := by
      simp [hite]
    have t2 : ∑ c, (h (e c₀) * z' (e c)) * m c = h (e c₀) * ε := by
      rw [hε, Finset.mul_sum]
      exact Finset.sum_congr rfl fun c _ => by ring
    simp only [hyc, sub_mul, Finset.sum_sub_distrib] at h1
    rw [t1, t2] at h1
    linarith
  -- the rows `Y` and `z` form a basis of `ℤ^a`, so `ε = ±1`
  have hε1 : ε * ε = 1 := by
    choose k hk using fun c₀ => hcoef (yc c₀) (hyc0 c₀) (hycs c₀)
    let C : Matrix (ρ ⊕ Unit) (ρ ⊕ Unit) ℤ :=
      of fun c₀ r => Sum.elim (k c₀) (fun _ => h (e c₀)) r
    have hCZ : C * updateRow Y0 (Sum.inr ()) (fun c => z' (e c)) = 1 := by
      ext c₀ c
      rw [Matrix.mul_apply, Fintype.sum_sum_type]
      have e1 : ∀ r' : ρ, C c₀ (Sum.inl r') *
          updateRow Y0 (Sum.inr ()) (fun c => z' (e c)) (Sum.inl r') c =
          k c₀ r' * Y r' (e c) := by
        intro r'
        rw [updateRow_ne Sum.inl_ne_inr]
        rfl
      have e2 : ∀ u' : Unit, C c₀ (Sum.inr u') *
          updateRow Y0 (Sum.inr ()) (fun c => z' (e c)) (Sum.inr u') c =
          h (e c₀) * z' (e c) := by
        rintro ⟨⟩
        rw [updateRow_self]
        rfl
      simp only [e1, e2, Finset.univ_unique, Finset.sum_singleton]
      rw [← hk c₀ (e c), hyc, hite, Matrix.one_apply]
      by_cases hcc : c = c₀
      · subst hcc; simp
      · have : ¬ c₀ = c := fun h' => hcc h'.symm
        simp [hcc, this]
    have hdetZ : det (updateRow Y0 (Sum.inr ()) fun c => z' (e c)) = ε := hdet _
    have h1 := congrArg det hCZ
    rw [det_mul, hdetZ, det_one] at h1
    have hu : IsUnit ε := IsUnit.of_mul_eq_one C.det (by rw [mul_comm]; exact h1)
    rcases Int.isUnit_iff.1 hu with h2 | h2 <;> rw [h2] <;> norm_num
  refine ⟨ε, hε1, fun x => ?_⟩
  -- factor the columns
  set M1 : Matrix (ρ ⊕ Unit) (ρ ⊕ Unit) ℂ :=
    updateRow (Y0.map fun t : ℤ => (t : ℂ)) (Sum.inr ())
      (fun c => toC (x (e c)) / toC (v (e c))) with hM1
  have hfac : cutMat (fun r => (bA r : ι → ℤ × ℤ)) e x =
      M1 * diagonal fun c => toC (v (e c)) := by
    ext r c
    rw [mul_diagonal, hM1]
    rcases r with r | ⟨⟩
    · have hrc : (bA r : ι → ℤ × ℤ) (e c) = Y r (e c) • v (e c) := congrFun (hYv r) (e c)
      rw [updateRow_ne Sum.inl_ne_inr]
      simp only [cutMat, of_apply, Sum.elim_inl, map_apply, hY0l]
      rw [hrc, toC_smul]
    · simp only [updateRow_self, cutMat, of_apply, Sum.elim_inr]
      rw [div_mul_cancel₀ _ (hV _)]
  have hrow : ∀ c, M1 (Sum.inr ()) c = toC (x (e c)) / toC (v (e c)) := by
    intro c
    rw [hM1, updateRow_self]
  have hadj : ∀ c, adjugate M1 c (Sum.inr ()) = ((m c : ℤ) : ℂ) := by
    intro c
    rw [adjugate_apply, hM1, updateRow_idem, hmdef, Int.cast_det, map_updateRow]
    refine congrArg det (congrArg (updateRow (Y0.map fun t : ℤ => (t : ℂ)) (Sum.inr ())) ?_)
    funext c'
    simp [Pi.single_apply]
  have s0 : ∑ c, (toC (x (e c)) / toC (v (e c))) * ((ε * h (e c) : ℤ) : ℂ) =
      ∑ i ∈ a, (toC (x i) / toC (v i)) * ((ε * h i : ℤ) : ℂ) :=
    sum_comp_equiv_mem e fun i => (toC (x i) / toC (v i)) * ((ε * h i : ℤ) : ℂ)
  have s1 : ∑ c, M1 (Sum.inr ()) c * adjugate M1 c (Sum.inr ()) =
      ∑ i ∈ a, (toC (x i) / toC (v i)) * ((ε * h i : ℤ) : ℂ) := by
    rw [← s0]
    exact Finset.sum_congr rfl fun c _ => by rw [hrow, hadj, hm]
  have s2 : ∏ c, toC (v (e c)) = ∏ i ∈ a, toC (v i) :=
    prod_comp_equiv_mem e fun i => toC (v i)
  rw [cutDetOf, hfac, det_mul, det_diagonal, det_eq_sum_mul_adjugate_row M1 (Sum.inr ()), s1, s2,
    Finset.sum_mul, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  push_cast
  ring

/-- **The determinant on a class.**  If `N_a = {∑ y_i v_i : h · y = 0}` with `h` primitive (so that
`a` is tight), then `A_a(x) = ε (∏_{i ∈ a} v̂_i) ∑_{i ∈ a} h_i x̂_i / v̂_i` with `ε = ±1`. -/
theorem cutDet_class {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι} {v : ι → ℤ × ℤ}
    {h : ι → ℤ} (hv0 : ∀ i, v i ≠ 0) (hgcd : a.gcd h = 1)
    (hN : ∀ x, x ∈ L ⊓ supportedOn (a : Set ι) ↔ ∃ y : ι → ℤ, (∀ i ∉ a, y i = 0) ∧
      ∑ i ∈ a, h i * y i = 0 ∧ x = fun i => y i • v i)
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) :
    ∃ ε : ℤ, ε * ε = 1 ∧ ∀ x : ι → ℤ × ℤ, cutDet L a x =
      ε * (∏ i ∈ a, toC (v i)) * ∑ i ∈ a, h i * (toC (x i) / toC (v i)) := by
  obtain ⟨e, he⟩ := cutDet_spec L a ht
  rw [he]
  exact cutDetOf_class hv0 hgcd hN _ e

/-! ### Tightness -/

/-- (F1) For a proper nonempty set `a` of tori, `rank (L ∩ V_a) < |a|`. -/
theorem finrank_inf_supportedOn_lt {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) (ha : a.Nonempty) (hne : a ≠ Finset.univ) :
    finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) < a.card := by
  classical
  have hNiso : ∀ x ∈ L ⊓ supportedOn (a : Set ι), ∀ y ∈ L ⊓ supportedOn (a : Set ι),
      omega x y = 0 := fun x hx y hy =>
    hL.isotropic x (Submodule.mem_inf.1 hx).1 y (Submodule.mem_inf.1 hy).1
  have hle := finrank_le_card_of_isotropic_of_le_supportedOn a (L ⊓ supportedOn (a : Set ι))
    inf_le_right hNiso
  by_contra hcon
  obtain ⟨o, ho⟩ := ha
  obtain ⟨p, hp⟩ : ∃ p, p ∉ a := by
    by_contra hc'
    push_neg at hc'
    exact hne (Finset.eq_univ_iff_forall.2 hc')
  refine hi (a : Set ι) ⟨o, ho⟩ ⟨p, by simpa using hp⟩ ((splitAcross_iff _ _).2 fun l hl => ?_)
  suffices hs : (fun i => if i ∈ a then l i else 0) ∈ L by
    convert hs using 1
    funext i
    by_cases hia : i ∈ a <;> simp [restrict, hia]
  by_contra hxL
  have hxs : (fun i => if i ∈ a then l i else 0) ∈ supportedOn (a : Set ι) := by
    intro i hi
    have : i ∉ a := by simpa using hi
    simp only [if_neg this]
  have hxN : ∀ y ∈ L ⊓ supportedOn (a : Set ι),
      omega (fun i => if i ∈ a then l i else 0) y = 0 := by
    intro y hy
    have : omega (fun i => if i ∈ a then l i else 0) y = omega l y := by
      simp only [omega]
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases hia : i ∈ a
      · simp only [if_pos hia]
      · rw [(Submodule.mem_inf.1 hy).2 i (by simpa using hia)]; simp
    rw [this]
    exact hL.isotropic l hl y (Submodule.mem_inf.1 hy).1
  have hx0 : (fun i => if i ∈ a then l i else 0) ≠ (0 : ι → ℤ × ℤ) := by
    intro h0
    exact hxL (h0 ▸ L.zero_mem)
  have hd : (L ⊓ supportedOn (a : Set ι)) ⊓
      Submodule.span ℤ {fun i => if i ∈ a then l i else 0} = ⊥ := by
    rw [eq_bot_iff]
    rintro y ⟨hy, hy'⟩
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hy'
    by_cases hk : k = 0
    · simp [hk]
    · exact absurd (hL.saturated k _ hk (Submodule.mem_inf.1 hy).1) hxL
  have h1 := finrank_sup_of_disjoint _ _ hd
  rw [← (LinearEquiv.toSpanNonzeroSingleton ℤ _ _ hx0).finrank_eq, finrank_self] at h1
  have h2 := finrank_le_card_of_isotropic_of_le_supportedOn a
    (L ⊓ supportedOn (a : Set ι) ⊔ Submodule.span ℤ {fun i => if i ∈ a then l i else 0})
    (sup_le inf_le_right (by
      rw [Submodule.span_le]
      intro y hy
      rw [Set.mem_singleton_iff.1 hy]
      exact hxs)) (by
    intro a' ha' b' hb'
    obtain ⟨a₁, ha₁, _, hk, rfl⟩ := Submodule.mem_sup.1 ha'
    obtain ⟨b₁, hb₁, _, hl', rfl⟩ := Submodule.mem_sup.1 hb'
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hk
    obtain ⟨l', rfl⟩ := Submodule.mem_span_singleton.1 hl'
    rw [omega_add_left, omega_add_right, omega_add_right, omega_smul_left, omega_smul_right,
      omega_smul_left, omega_smul_right, omega_self, hxN b₁ hb₁,
      omega_comm a₁ (fun i => if i ∈ a then l i else 0), hxN a₁ ha₁, hNiso a₁ ha₁ b₁ hb₁]
    simp)
  omega

/-- A hyperplane `{∑ y_i v_i : h · y = 0}` in `L ∩ V_a` has rank at least `|a| - 1`. -/
theorem card_le_finrank_add_one_of_hyperplane {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    {v : ι → ℤ × ℤ} {h : ι → ℤ} (hv : ∀ i, v i ≠ 0) (hh : ∀ i ∈ a, h i ≠ 0)
    (hN : ∀ y : ι → ℤ, (∀ i ∉ a, y i = 0) → ∑ i ∈ a, h i * y i = 0 →
      (fun i => y i • v i) ∈ L ⊓ supportedOn (a : Set ι)) :
    a.card ≤ finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 := by
  classical
  rcases a.eq_empty_or_nonempty with rfl | ⟨o, ho⟩
  · simp
  let y : {k // k ∈ a.erase o} → ι → ℤ := fun k => Pi.single o (h k) - Pi.single (k : ι) (h o)
  have hyd : ∀ k i, y k i = (Pi.single o (h k) : ι → ℤ) i - (Pi.single (k : ι) (h o) : ι → ℤ) i :=
    fun _ _ => rfl
  have hy : ∀ k, (fun i => y k i • v i) ∈ L ⊓ supportedOn (a : Set ι) := by
    intro k
    have hka : (k : ι) ∈ a := Finset.mem_of_mem_erase k.2
    have hko : (k : ι) ≠ o := Finset.ne_of_mem_erase k.2
    refine hN _ (fun i hi => ?_) ?_
    · have h1 : i ≠ o := fun h' => hi (h' ▸ ho)
      have h2 : i ≠ k := fun h' => hi (h' ▸ hka)
      rw [hyd, Pi.single_eq_of_ne h1, Pi.single_eq_of_ne h2, sub_zero]
    · simp only [hyd, mul_sub, Finset.sum_sub_distrib]
      rw [Finset.sum_eq_single o, Finset.sum_eq_single (k : ι)]
      · simp only [Pi.single_eq_same]; ring
      · intro i _ hi; rw [Pi.single_eq_of_ne hi, mul_zero]
      · intro h'; exact absurd hka h'
      · intro i _ hi; rw [Pi.single_eq_of_ne hi, mul_zero]
      · intro h'; exact absurd ho h'
  have hli : LinearIndependent ℤ
      (fun k : {k // k ∈ a.erase o} => (⟨_, hy k⟩ : ↥(L ⊓ supportedOn (a : Set ι)))) := by
    rw [Fintype.linearIndependent_iff]
    intro g hg k₀
    have hko : (k₀ : ι) ≠ o := Finset.ne_of_mem_erase k₀.2
    have h1 := congrArg (fun x : ↥(L ⊓ supportedOn (a : Set ι)) => (x : ι → ℤ × ℤ) (k₀ : ι)) hg
    simp only [Submodule.coe_sum, Submodule.coe_smul, Finset.sum_apply, Pi.smul_apply,
      Submodule.coe_zero, Pi.zero_apply] at h1
    rw [Finset.sum_eq_single k₀] at h1
    · rw [hyd, Pi.single_eq_of_ne hko, Pi.single_eq_same, zero_sub] at h1
      rcases smul_eq_zero.1 h1 with h2 | h2
      · exact h2
      · rcases smul_eq_zero.1 h2 with h3 | h3
        · exact absurd (neg_eq_zero.1 h3) (hh o ho)
        · exact absurd h3 (hv _)
    · intro k _ hk
      have : (k₀ : ι) ≠ (k : ι) := fun h' => hk (Subtype.ext h'.symm)
      rw [hyd, Pi.single_eq_of_ne hko, Pi.single_eq_of_ne this, sub_zero, zero_smul, smul_zero]
    · intro h'; exact absurd (Finset.mem_univ _) h'
  have := hli.fintype_card_le_finrank
  rw [Fintype.card_coe, Finset.card_erase_of_mem ho] at this
  omega

/-- **A set of pairwise related tori (at least two, not all) is tight.** -/
theorem finrank_add_one_of_related {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) (ha2 : 2 ≤ a.card) (hne : a ≠ Finset.univ)
    (hrel : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k) :
    finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card := by
  obtain ⟨u, v, h, huv, hh, -, -, -, hN⟩ := exists_class_hyperplane hL hi a ha2 hne hrel
  have hv0 : ∀ j, v j ≠ 0 := by
    intro j h0
    have := huv j
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  have h1 := finrank_inf_supportedOn_lt hL hi a (Finset.card_pos.1 (by omega)) hne
  have h2 := card_le_finrank_add_one_of_hyperplane hv0 hh
    fun y hy0 hys => (hN _).2 ⟨y, hy0, hys, rfl⟩
  omega

end NarainLattice
