import NarainLattice.Covol

/-!
# Tools for Gram determinants of sublattices

* `euc` : the Euclidean inner product in the coordinates `e_i, f_i` (the entries of `gramG`).
* `covolSq_sup_of_orthogonal` : the squared covolume of an orthogonal sum is the product.
* `exists_covolSq_eq_sq_mul`, `covolSq_le_of_le` : a sublattice of the same rank has squared
  covolume `d² ·` that of the big lattice, `d ≠ 0` (so it is at least as large).
* `covolSq_map` : a linear map that preserves the inner product on `M` preserves `covolSq M`.
* `extZ A` : extension by zero from the tori in `A`; `covolSq_comap_extZ`.

(Positivity of `covolSq` is `covolSq_pos` in `Covol.lean`.)
-/

open Module Matrix

namespace NarainLattice

variable {κ : Type*}

section euc

variable [Fintype κ]

/-- The Euclidean inner product in the coordinates `e_i, f_i`. -/
def euc (x y : κ → ℤ × ℤ) : ℤ := ∑ i, ((x i).1 * (y i).1 + (x i).2 * (y i).2)

theorem gramG_eq_euc {ρ : Type*} (β : ρ → κ → ℤ × ℤ) (r s : ρ) :
    gramG β r s = euc (β r) (β s) := rfl

theorem euc_comm (x y : κ → ℤ × ℤ) : euc x y = euc y x := by
  simp only [euc]; exact Finset.sum_congr rfl fun i _ => by ring

theorem euc_add_left (x y z : κ → ℤ × ℤ) : euc (x + y) z = euc x z + euc y z := by
  simp only [euc, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by simp; ring

theorem euc_add_right (x y z : κ → ℤ × ℤ) : euc x (y + z) = euc x y + euc x z := by
  rw [euc_comm, euc_add_left, euc_comm y, euc_comm z]

theorem euc_smul_left (k : ℤ) (x y : κ → ℤ × ℤ) : euc (k • x) y = k * euc x y := by
  simp only [euc, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by simp; ring

theorem euc_smul_right (k : ℤ) (x y : κ → ℤ × ℤ) : euc x (k • y) = k * euc x y := by
  rw [euc_comm, euc_smul_left, euc_comm]

@[simp] theorem euc_zero_left (y : κ → ℤ × ℤ) : euc 0 y = 0 := by simp [euc]

@[simp] theorem euc_zero_right (y : κ → ℤ × ℤ) : euc y 0 = 0 := by simp [euc]

theorem euc_neg_right (x y : κ → ℤ × ℤ) : euc x (-y) = -euc x y := by
  have := euc_smul_right (-1) x y
  simpa using this

theorem euc_self_nonneg (x : κ → ℤ × ℤ) : 0 ≤ euc x x :=
  Finset.sum_nonneg fun i _ => by nlinarith [sq_nonneg (x i).1, sq_nonneg (x i).2]

theorem euc_self_eq_zero {x : κ → ℤ × ℤ} (h : euc x x = 0) : x = 0 := by
  rw [euc, Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => by nlinarith [sq_nonneg (x i).1, sq_nonneg (x i).2])] at h
  funext i
  have := h i (Finset.mem_univ i)
  ext
  · simp; nlinarith [sq_nonneg (x i).1, sq_nonneg (x i).2]
  · simp; nlinarith [sq_nonneg (x i).1, sq_nonneg (x i).2]

end euc

/-! ### Change of family by an integer matrix -/

theorem rMat_sum_smul {ρ σ : Type*} [Fintype σ] (P : Matrix ρ σ ℤ) (β : σ → κ → ℤ × ℤ) :
    rMat (fun r => ∑ s, P r s • β s) = P * rMat β := by
  ext r c
  simp only [rMat, of_apply, Matrix.mul_apply, map_sum, map_smul, smul_eq_mul]

theorem gramG_sum_smul [Fintype κ] {ρ σ : Type*} [Fintype σ] (P : Matrix ρ σ ℤ)
    (β : σ → κ → ℤ × ℤ) :
    gramG (fun r => ∑ s, P r s • β s) = P * gramG β * Pᵀ := by
  rw [gramG_eq_rMat, rMat_sum_smul, gramG_eq_rMat, transpose_mul]
  simp only [Matrix.mul_assoc]

variable [Fintype κ]

/-- **A sublattice of the same rank**: its squared covolume is `d²` times that of the big
lattice, with `d ≠ 0` (`|d|` is the index). -/
theorem exists_covolSq_eq_sq_mul {M' M : Submodule ℤ (κ → ℤ × ℤ)} (h : M' ≤ M)
    (hr : finrank ℤ M' = finrank ℤ M) :
    ∃ d : ℤ, d ≠ 0 ∧ covolSq M' = d ^ 2 * covolSq M := by
  classical
  let b := Module.Free.chooseBasis ℤ M
  let b0 := Module.Free.chooseBasis ℤ M'
  have hc : Fintype.card (Module.Free.ChooseBasisIndex ℤ M') =
      Fintype.card (Module.Free.ChooseBasisIndex ℤ M) := by
    rw [← Module.finrank_eq_card_chooseBasisIndex, ← Module.finrank_eq_card_chooseBasisIndex, hr]
  let b' := b0.reindex (Fintype.equivOfCardEq hc)
  let P : Matrix (Module.Free.ChooseBasisIndex ℤ M) (Module.Free.ChooseBasisIndex ℤ M) ℤ :=
    of fun r s => b.repr ⟨b' r, h (b' r).2⟩ s
  have hP : (fun r => ((b' r : M') : κ → ℤ × ℤ)) = fun r => ∑ s, P r s • (b s : κ → ℤ × ℤ) := by
    funext r
    have := congrArg M.subtype (b.sum_repr ⟨b' r, h (b' r).2⟩)
    simp only [map_sum, map_smul, Submodule.subtype_apply] at this
    exact this.symm
  have key : covolSq M' = P.det ^ 2 * covolSq M := by
    rw [covolSq_eq b', covolSq_eq b, hP, gramG_sum_smul, det_mul, det_mul, det_transpose]
    ring
  refine ⟨P.det, fun h0 => ?_, key⟩
  have := covolSq_pos M'
  rw [key, h0] at this
  simp at this

/-- A sublattice of the same rank has squared covolume at least that of the big lattice. -/
theorem covolSq_le_of_le {M' M : Submodule ℤ (κ → ℤ × ℤ)} (h : M' ≤ M)
    (hr : finrank ℤ M' = finrank ℤ M) : covolSq M ≤ covolSq M' := by
  obtain ⟨d, hd, e⟩ := exists_covolSq_eq_sq_mul h hr
  have h1 : 1 ≤ d ^ 2 := by
    have : 0 < d ^ 2 := by positivity
    omega
  have h2 := covolSq_pos M
  rw [e]
  nlinarith

/-! ### Orthogonal sums -/

/-- **The squared covolume of an orthogonal sum is the product.** -/
theorem covolSq_sup_of_orthogonal (M₁ M₂ : Submodule ℤ (κ → ℤ × ℤ))
    (h : ∀ x ∈ M₁, ∀ y ∈ M₂, euc x y = 0) :
    covolSq (M₁ ⊔ M₂) = covolSq M₁ * covolSq M₂ := by
  classical
  let f : (M₁ × M₂) →ₗ[ℤ] (κ → ℤ × ℤ) := M₁.subtype.coprod M₂.subtype
  have hf : Function.Injective f := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    rintro ⟨x, y⟩ hxy
    have hxy' : (x : κ → ℤ × ℤ) + y = 0 := by simpa [f] using hxy
    have e : (y : κ → ℤ × ℤ) = -(x : κ → ℤ × ℤ) := eq_neg_of_add_eq_zero_right hxy'
    have hx : (x : κ → ℤ × ℤ) = 0 := by
      apply euc_self_eq_zero
      have h1 := h x x.2 y y.2
      rw [e, euc_neg_right] at h1
      omega
    have hy : (y : κ → ℤ × ℤ) = 0 := by rw [e, hx, neg_zero]
    exact Prod.ext (Subtype.ext hx) (Subtype.ext hy)
  have hr : LinearMap.range f = M₁ ⊔ M₂ := by
    simp [f, LinearMap.range_coprod]
  let e : (M₁ × M₂) ≃ₗ[ℤ] ↥(M₁ ⊔ M₂) :=
    (LinearEquiv.ofInjective f hf).trans (LinearEquiv.ofEq _ _ hr)
  let b₁ := Module.Free.chooseBasis ℤ M₁
  let b₂ := Module.Free.chooseBasis ℤ M₂
  let b := (b₁.prod b₂).map e
  have hb1 : ∀ r, ((b (Sum.inl r) : ↥(M₁ ⊔ M₂)) : κ → ℤ × ℤ) = b₁ r := by
    intro r; simp [b, e, f]
  have hb2 : ∀ r, ((b (Sum.inr r) : ↥(M₁ ⊔ M₂)) : κ → ℤ × ℤ) = b₂ r := by
    intro r; simp [b, e, f]
  have hG : (gramG fun r => ((b r : ↥(M₁ ⊔ M₂)) : κ → ℤ × ℤ)) =
      fromBlocks (gramG fun r => (b₁ r : κ → ℤ × ℤ)) 0 0 (gramG fun r => (b₂ r : κ → ℤ × ℤ)) := by
    ext (r | r) (s | s)
    · simp only [gramG_eq_euc, fromBlocks_apply₁₁, hb1]
    · simp only [gramG_eq_euc, fromBlocks_apply₁₂, hb1, hb2]
      exact h _ (b₁ r).2 _ (b₂ s).2
    · simp only [gramG_eq_euc, fromBlocks_apply₂₁, hb1, hb2]
      rw [euc_comm]; exact h _ (b₁ s).2 _ (b₂ r).2
    · simp only [gramG_eq_euc, fromBlocks_apply₂₂, hb2]
  rw [covolSq_eq b, covolSq_eq b₁, covolSq_eq b₂, hG, det_fromBlocks_zero₂₁]

/-! ### Maps that preserve the inner product -/

/-- A linear map that preserves the Euclidean inner product on `M` is injective on `M`. -/
theorem injective_domRestrict_of_euc {κ' : Type*} [Fintype κ']
    (φ : (κ → ℤ × ℤ) →ₗ[ℤ] (κ' → ℤ × ℤ)) (M : Submodule ℤ (κ → ℤ × ℤ))
    (hφ : ∀ x ∈ M, ∀ y ∈ M, euc (φ x) (φ y) = euc x y) :
    Function.Injective (φ.domRestrict M) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro x hx
  have h0 : φ (x : κ → ℤ × ℤ) = 0 := hx
  have := hφ x x.2 x x.2
  rw [h0, euc_zero_left] at this
  exact Subtype.ext (euc_self_eq_zero this.symm)

/-- **A linear map that preserves the Euclidean inner product on `M` preserves `covolSq M`.** -/
theorem covolSq_map {κ' : Type*} [Fintype κ']
    (φ : (κ → ℤ × ℤ) →ₗ[ℤ] (κ' → ℤ × ℤ)) (M : Submodule ℤ (κ → ℤ × ℤ))
    (hφ : ∀ x ∈ M, ∀ y ∈ M, euc (φ x) (φ y) = euc x y) :
    covolSq (M.map φ) = covolSq M := by
  classical
  have hf := injective_domRestrict_of_euc φ M hφ
  have hr : LinearMap.range (φ.domRestrict M) = M.map φ := LinearMap.range_domRestrict M φ
  let e : M ≃ₗ[ℤ] ↥(M.map φ) :=
    (LinearEquiv.ofInjective (φ.domRestrict M) hf).trans (LinearEquiv.ofEq _ _ hr)
  let b := Module.Free.chooseBasis ℤ M
  have hb : ∀ r, (((b.map e) r : ↥(M.map φ)) : κ' → ℤ × ℤ) = φ (b r) := by
    intro r; simp [e]
  rw [covolSq_eq (b.map e), covolSq_eq b]
  congr 1
  ext r s
  simp only [gramG_eq_euc, hb]
  exact hφ _ (b r).2 _ (b s).2

/-- The rank is preserved as well. -/
theorem finrank_map_of_euc {κ' : Type*} [Fintype κ']
    (φ : (κ → ℤ × ℤ) →ₗ[ℤ] (κ' → ℤ × ℤ)) (M : Submodule ℤ (κ → ℤ × ℤ))
    (hφ : ∀ x ∈ M, ∀ y ∈ M, euc (φ x) (φ y) = euc x y) :
    finrank ℤ (M.map φ) = finrank ℤ M := by
  have hf := injective_domRestrict_of_euc φ M hφ
  have hr : LinearMap.range (φ.domRestrict M) = M.map φ := LinearMap.range_domRestrict M φ
  rw [← hr]
  exact (LinearEquiv.ofInjective (φ.domRestrict M) hf).finrank_eq.symm

/-! ### Extension by zero from a set of tori -/

omit [Fintype κ] in
/-- Extension by zero from the tori in `A`. -/
def extZ (A : Set κ) [DecidablePred (· ∈ A)] : ({i // i ∈ A} → ℤ × ℤ) →ₗ[ℤ] (κ → ℤ × ℤ) where
  toFun y i := if h : i ∈ A then y ⟨i, h⟩ else 0
  map_add' := by intro x y; funext i; by_cases h : i ∈ A <;> simp [h]
  map_smul' := by intro k x; funext i; by_cases h : i ∈ A <;> simp [h]

section extZ

variable (A : Set κ) [DecidablePred (· ∈ A)]

omit [Fintype κ] in
@[simp] theorem extZ_apply_coe (y : {i // i ∈ A} → ℤ × ℤ) (i : {i // i ∈ A}) :
    extZ A y i = y i := by
  simp [extZ, i.2]

omit [Fintype κ] in
theorem extZ_apply_of_not_mem (y : {i // i ∈ A} → ℤ × ℤ) {i : κ} (h : i ∉ A) :
    extZ A y i = 0 := by
  simp [extZ, h]

omit [Fintype κ] in
theorem extZ_injective : Function.Injective (extZ A) := by
  intro x y h
  funext i
  have := congrFun h i
  simpa using this

omit [Fintype κ] in
theorem range_extZ : LinearMap.range (extZ A) = supportedOn A := by
  ext x
  constructor
  · rintro ⟨y, rfl⟩ i hi
    exact extZ_apply_of_not_mem A y hi
  · intro hx
    refine ⟨fun i => x i, ?_⟩
    funext i
    by_cases h : i ∈ A
    · simp [extZ, h]
    · simp [extZ, h, hx i h]

theorem sum_extZ (g : ℤ × ℤ → ℤ × ℤ → ℤ) (hg : g 0 0 = 0) (x y : {i // i ∈ A} → ℤ × ℤ) :
    ∑ i, g (extZ A x i) (extZ A y i) = ∑ i, g (x i) (y i) := by
  classical
  have h1 : ∑ i : {i // i ∈ A}, g (x i) (y i) =
      ∑ i : {i // i ∈ A}, g (extZ A x i) (extZ A y i) :=
    Finset.sum_congr rfl fun i _ => by simp
  rw [h1, ← Finset.sum_subtype (Finset.univ.filter (· ∈ A)) (by simp)
    (fun i => g (extZ A x i) (extZ A y i)), Finset.sum_filter]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h : i ∈ A
  · simp [h]
  · simp [h, hg, extZ_apply_of_not_mem A _ h]

theorem euc_extZ (x y : {i // i ∈ A} → ℤ × ℤ) : euc (extZ A x) (extZ A y) = euc x y :=
  sum_extZ A (fun a b => a.1 * b.1 + a.2 * b.2) (by simp) x y

theorem omega_extZ (x y : {i // i ∈ A} → ℤ × ℤ) : omega (extZ A x) (extZ A y) = omega x y :=
  sum_extZ A pr (by simp) x y

omit [Fintype κ] in
theorem map_comap_extZ (K : Submodule ℤ (κ → ℤ × ℤ)) :
    (K.comap (extZ A)).map (extZ A) = K ⊓ supportedOn A := by
  rw [Submodule.map_comap_eq, range_extZ, inf_comm]

/-- The part of `K` on the tori in `A`, seen as a lattice over the subtype, has the same
squared covolume. -/
theorem covolSq_comap_extZ (K : Submodule ℤ (κ → ℤ × ℤ)) :
    covolSq (K.comap (extZ A)) = covolSq (K ⊓ supportedOn A) := by
  rw [← map_comap_extZ, covolSq_map _ _ fun x _ y _ => euc_extZ A x y]

theorem finrank_comap_extZ (K : Submodule ℤ (κ → ℤ × ℤ)) :
    finrank ℤ (K.comap (extZ A)) = finrank ℤ (K ⊓ supportedOn A : Submodule ℤ (κ → ℤ × ℤ)) := by
  rw [← map_comap_extZ, finrank_map_of_euc _ _ fun x _ y _ => euc_extZ A x y]

end extZ

/-- Vectors supported on disjoint sets of tori are orthogonal. -/
theorem euc_eq_zero_of_supportedOn {A : Set κ} {x y : κ → ℤ × ℤ} (hx : x ∈ supportedOn A)
    (hy : y ∈ supportedOn Aᶜ) : euc x y = 0 := by
  classical
  refine Finset.sum_eq_zero fun i _ => ?_
  by_cases h : i ∈ A
  · have := hy i (by simpa using h)
    simp [this]
  · simp [hx i h]

end NarainLattice
