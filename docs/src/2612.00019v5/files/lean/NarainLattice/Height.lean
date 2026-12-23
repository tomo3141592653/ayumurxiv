import NarainLattice.NormalForm
import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.Basis
import Mathlib.LinearAlgebra.Matrix.SchurComplement

/-!
# The height, and the bound for lattices in normal form

`heightSq β = |det (iC + D)|²` for the rows `β` of the matrix `(C D)`.  For isotropic rows it is the
Gram determinant `det (R Rᵗ)`, and it is the same for every basis of `L`.  For a lattice in normal
form we get `16 (n - 1) ≤ H²` unless it is a product kernel (the kernel of `Σ_{0,n} × S¹`).
-/

open Module Matrix

namespace NarainLattice

/-- `a e + b f ↦ b + i a`. -/
noncomputable def toC (a : ℤ × ℤ) : ℂ := ⟨(a.2 : ℝ), (a.1 : ℝ)⟩

theorem toC_add (a b : ℤ × ℤ) : toC (a + b) = toC a + toC b := by
  apply Complex.ext <;> simp [toC]
theorem toC_smul (k : ℤ) (a : ℤ × ℤ) : toC (k • a) = (k : ℂ) * toC a := by
  apply Complex.ext <;> simp [toC]
theorem toC_zero : toC 0 = 0 := by apply Complex.ext <;> simp [toC]

theorem normSq_toC (a : ℤ × ℤ) : Complex.normSq (toC a) = ((a.1 ^ 2 + a.2 ^ 2 : ℤ) : ℝ) := by
  simp [toC, Complex.normSq_apply]; ring

theorem toC_mul_conj (a b : ℤ × ℤ) :
    toC a * (starRingEnd ℂ) (toC b) = ((a.1 * b.1 + a.2 * b.2 : ℤ) : ℂ) + (pr a b : ℂ) * Complex.I := by
  apply Complex.ext <;> simp [toC, pr] <;> ring

theorem one_le_normSq_toC {a : ℤ × ℤ} (ha : a ≠ 0) : 1 ≤ Complex.normSq (toC a) := by
  rw [normSq_toC]
  have : 0 < a.1 ^ 2 + a.2 ^ 2 := by
    by_contra h
    apply ha
    ext
    · simp; nlinarith [sq_nonneg a.1, sq_nonneg a.2]
    · simp; nlinarith [sq_nonneg a.1, sq_nonneg a.2]
  exact_mod_cast this

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The matrix `iC + D` of a family of vectors `(C D)`. -/
noncomputable def cMat {κ : Type*} (β : κ → ι → ℤ × ℤ) : Matrix κ ι ℂ := of fun i j => toC (β i j)

/-- The squared height `|det (iC + D)|²`. -/
noncomputable def heightSq (β : ι → ι → ℤ × ℤ) : ℝ := Complex.normSq (cMat β).det

/-- The Gram matrix `R Rᵗ`, `R = (C D)`. -/
def gram (β : ι → ι → ℤ × ℤ) : Matrix ι ι ℤ :=
  of fun i k => ∑ j, ((β i j).1 * (β k j).1 + (β i j).2 * (β k j).2)

/-- For isotropic rows, `|det (iC + D)|² = det (R Rᵗ)`. -/
theorem heightSq_eq_gram_det (β : ι → ι → ℤ × ℤ) (h : ∀ i k, omega (β i) (β k) = 0) :
    heightSq β = ((gram β).det : ℝ) := by
  have h1 : cMat β * (cMat β)ᴴ = (gram β).map (Int.castRingHom ℂ) := by
    ext i k
    simp only [Matrix.mul_apply, conjTranspose_apply, cMat, of_apply, gram, Matrix.map_apply]
    have : ∀ j, toC (β i j) * star (toC (β k j)) = _ := fun j => toC_mul_conj (β i j) (β k j)
    simp only [this, Finset.sum_add_distrib, ← Finset.sum_mul]
    have h0 : (∑ j, (pr (β i j) (β k j) : ℂ)) = 0 := by
      have := h i k
      rw [omega] at this
      exact_mod_cast this
    rw [h0]; simp [Finset.sum_add_distrib]
  have h2 := congrArg Matrix.det h1
  rw [det_mul, det_conjTranspose, ← RingHom.mapMatrix_apply, ← RingHom.map_det] at h2
  have h3 : (cMat β).det * star (cMat β).det = (Complex.normSq (cMat β).det : ℂ) :=
    Complex.mul_conj _
  rw [h3] at h2
  have h4 : ((Complex.normSq (cMat β).det : ℝ) : ℂ) = (((gram β).det : ℝ) : ℂ) := by
    rw [h2]; simp
  exact_mod_cast h4

/-- The height does not depend on the basis. -/
theorem heightSq_eq_of_basis {L : Submodule ℤ (ι → ℤ × ℤ)} (β β' : Basis ι ℤ L) :
    heightSq (fun i => (β i : ι → ℤ × ℤ)) = heightSq (fun i => (β' i : ι → ℤ × ℤ)) := by
  have key : ∀ γ γ' : Basis ι ℤ L, cMat (fun i => (γ' i : ι → ℤ × ℤ)) =
      ((γ.toMatrix γ')ᵀ.map (Int.castRingHom ℂ)) * cMat (fun i => (γ i : ι → ℤ × ℤ)) := by
    intro γ γ'
    ext i j
    have h := congrArg (fun x : L => toC ((x : ι → ℤ × ℤ) j)) (γ.sum_toMatrix_smul_self γ' (j := i))
    simp only [cMat, of_apply, Matrix.mul_apply, transpose_apply, Matrix.map_apply] at h ⊢
    rw [← h]
    have hs : ∀ s : Finset ι, toC ((((∑ k ∈ s, γ.toMatrix γ' k i • γ k : L)) : ι → ℤ × ℤ) j) =
        ∑ k ∈ s, (Int.castRingHom ℂ) (γ.toMatrix γ' k i) * toC ((γ k : ι → ℤ × ℤ) j) := by
      intro s
      induction s using Finset.induction_on with
      | empty => simp [toC_zero]
      | insert a s ha ih =>
        rw [Finset.sum_insert ha, Finset.sum_insert ha, ← ih]
        simp only [Submodule.coe_add, Submodule.coe_smul, Pi.add_apply, Pi.smul_apply, toC_add,
          toC_smul]
        rfl
    exact hs Finset.univ
  have hu : IsUnit (β.toMatrix β').det := by
    apply IsUnit.of_mul_eq_one (β'.toMatrix β).det
    rw [← det_mul, Basis.toMatrix_mul_toMatrix_flip, det_one]
  rw [heightSq, heightSq, key β β', det_mul, ← RingHom.mapMatrix_apply, ← RingHom.map_det,
    det_transpose, map_mul]
  rcases Int.isUnit_iff.1 hu with h | h <;> rw [h] <;> simp

/-! ### A basis of the normal form -/

/-- `t ↦ (h·t) w + ∑ (t_j - (h·t) z_j) v_j`; for `h·z = 1` it is an isomorphism `ℤⁿ → L`. -/
def nfMap (u v : ι → ℤ × ℤ) (g : ℤ) (h b z : ι → ℤ) : (ι → ℤ) →ₗ[ℤ] (ι → ℤ × ℤ) where
  toFun t := (∑ j, h j * t j) • sectionVec u v g h b
    + fun j => (t j - (∑ j, h j * t j) * z j) • v j
  map_add' s t := by
    funext j
    simp only [Pi.add_apply, Pi.smul_apply, mul_add, Finset.sum_add_distrib, sub_smul, add_smul,
      add_mul]
    abel
  map_smul' c t := by
    have : ∑ j, h j * (c • t) j = c * ∑ j, h j * t j := by
      rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by simp; ring
    funext j
    rw [this]
    simp only [Pi.add_apply, Pi.smul_apply, RingHom.id_apply, smul_add, smul_smul, smul_eq_mul]
    congr 2; ring

theorem nfMap_injective {u v : ι → ℤ × ℤ} {g : ℤ} {h b z : ι → ℤ} [Nonempty ι]
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0) :
    Function.Injective (nfMap u v g h b z) := by
  rw [injective_iff_map_eq_zero]
  intro t ht
  have h1 : ∑ j, h j * t j = 0 := by
    obtain ⟨o⟩ := ‹Nonempty ι›
    have := congrArg (fun x : ι → ℤ × ℤ => pr (x o) (v o)) ht
    simp only [nfMap, LinearMap.coe_mk, AddHom.coe_mk, sectionVec, Pi.add_apply, Pi.smul_apply,
      pr_add_left, pr_smul_left, pr_self, huv, Pi.zero_apply, pr_zero_left, mul_zero, add_zero,
      mul_one] at this
    exact (mul_eq_zero.1 this).resolve_right (mul_ne_zero hg (hh o))
  funext j
  have := congrArg (fun x : ι → ℤ × ℤ => pr (u j) (x j)) ht
  simp only [nfMap, LinearMap.coe_mk, AddHom.coe_mk, h1, zero_smul, zero_add, zero_mul, sub_zero,
    pr_smul_right, huv, mul_one, Pi.zero_apply, pr_zero_right] at this
  exact this

omit [DecidableEq ι] in
theorem range_nfMap {u v : ι → ℤ × ℤ} {g : ℤ} {h b z : ι → ℤ} (hz : ∑ j, h j * z j = 1) :
    LinearMap.range (nfMap u v g h b z) = normalForm u v g h b := by
  ext x
  rw [mem_normalForm, LinearMap.mem_range]
  constructor
  · rintro ⟨t, rfl⟩
    refine ⟨∑ j, h j * t j, fun j => t j - (∑ j, h j * t j) * z j, ?_, rfl⟩
    have : ∀ j, h j * (t j - (∑ j, h j * t j) * z j) =
        h j * t j - (∑ j, h j * t j) * (h j * z j) := fun j => by ring
    simp only [this, Finset.sum_sub_distrib, ← Finset.mul_sum, hz]; ring
  · rintro ⟨m, y, hy, rfl⟩
    have e : ∑ j, h j * (m * z j + y j) = m := by
      have : ∀ j, h j * (m * z j + y j) = m * (h j * z j) + h j * y j := fun j => by ring
      simp only [this, Finset.sum_add_distrib, ← Finset.mul_sum, hz, hy]; ring
    refine ⟨fun j => m * z j + y j, ?_⟩
    simp only [nfMap, LinearMap.coe_mk, AddHom.coe_mk, e]
    congr 1; funext j; congr 1; ring

/-- The basis of the normal form given by `nfMap`. -/
noncomputable def nfBasis {u v : ι → ℤ × ℤ} {g : ℤ} {h b z : ι → ℤ} [Nonempty ι]
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0) (hz : ∑ j, h j * z j = 1) :
    Basis ι ℤ (normalForm u v g h b) :=
  (Pi.basisFun ℤ ι).map ((LinearEquiv.ofInjective _ (nfMap_injective (b := b) (z := z) huv hh hg)).trans
    (LinearEquiv.ofEq _ _ (range_nfMap hz)))

theorem nfBasis_apply {u v : ι → ℤ × ℤ} {g : ℤ} {h b z : ι → ℤ} [Nonempty ι]
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0) (hz : ∑ j, h j * z j = 1)
    (i : ι) : ((nfBasis (b := b) huv hh hg hz i : normalForm u v g h b) : ι → ℤ × ℤ) =
      nfMap u v g h b z (Pi.single i 1) := by
  simp [nfBasis]

/-! ### The determinant -/

theorem det_diagonal_add (V h r : ι → ℂ) (hV : ∀ j, V j ≠ 0) :
    (of fun i j => (if i = j then V j else 0) + h i * r j : Matrix ι ι ℂ).det =
      (∏ j, V j) * (1 + ∑ j, h j * r j / V j) := by
  have : (of fun i j => (if i = j then V j else 0) + h i * r j : Matrix ι ι ℂ) =
      (1 + replicateCol Unit h * replicateRow Unit (fun j => r j / V j)) * diagonal V := by
    ext i j
    rw [mul_diagonal]
    simp only [of_apply, Matrix.add_apply, Matrix.mul_apply, replicateCol_apply,
      replicateRow_apply, Finset.univ_unique, Finset.sum_singleton, Matrix.one_apply]
    have := hV j
    by_cases hij : i = j
    · simp only [hij, ite_true]; field_simp
    · simp only [hij, ite_false]; field_simp; ring
  rw [this, det_mul, det_one_add_replicateCol_mul_replicateRow, det_diagonal, mul_comm]
  congr 2
  exact Finset.sum_congr rfl fun j _ => by ring

/-- The determinant of the normal form: `∏ V_j · (b·h + g ∑ h_j² U_j / V_j)`. -/
theorem det_nfBasis {u v : ι → ℤ × ℤ} {g : ℤ} {h b z : ι → ℤ}
    (hv : ∀ j, v j ≠ 0) (hz : ∑ j, h j * z j = 1) :
    (cMat fun i => nfMap u v g h b z (Pi.single i 1)).det =
      (∏ j, toC (v j)) * (∑ j, (b j * h j : ℂ) + g * ∑ j, (h j : ℂ) ^ 2 * (toC (u j) / toC (v j))) := by
  have hV : ∀ j, toC (v j) ≠ 0 := by
    intro j h0
    have := one_le_normSq_toC (hv j)
    rw [h0] at this; simp at this; linarith
  have e : (cMat fun i => nfMap u v g h b z (Pi.single i 1)) =
      of fun i j => (if i = j then toC (v j) else 0) +
        (h i : ℂ) * (g * h j * toC (u j) + (b j - z j) * toC (v j)) := by
    ext i j
    have h1 : ∑ k, h k * (Pi.single i 1 : ι → ℤ) k = h i := by
      simp [Pi.single_apply]
    simp only [cMat, of_apply, nfMap, LinearMap.coe_mk, AddHom.coe_mk, h1, Pi.add_apply,
      Pi.smul_apply, sectionVec, toC_add, toC_smul, Pi.single_apply]
    by_cases hij : i = j
    · subst hij; simp; ring
    · simp [hij, Ne.symm hij]; ring
  rw [e, det_diagonal_add _ _ _ hV]
  congr 1
  have hz' : ∑ j, (h j : ℂ) * z j = 1 := by exact_mod_cast hz
  have : ∀ j, (h j : ℂ) * (g * h j * toC (u j) + (b j - z j) * toC (v j)) / toC (v j) =
      b j * h j + g * ((h j : ℂ) ^ 2 * (toC (u j) / toC (v j))) - h j * z j := by
    intro j; have := hV j; field_simp; ring
  simp only [this, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, hz']
  ring

/-- `H ≥ g ∏ x_k ∑ h_j² / x_j²`, squared (`x_j = |v_j|`). -/
theorem heightSq_ge {u v : ι → ℤ × ℤ} {g : ℤ} {h b : ι → ℤ} [Nonempty ι]
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0)
    (hgcd : Finset.univ.gcd h = 1) (β : Basis ι ℤ (normalForm u v g h b)) :
    (∏ j, Complex.normSq (toC (v j))) *
      (g * ∑ j, (h j : ℝ) ^ 2 / Complex.normSq (toC (v j))) ^ 2 ≤
      heightSq fun i => (β i : ι → ℤ × ℤ) := by
  obtain ⟨z, hz⟩ := Finset.gcd_eq_sum_mul Finset.univ h
  rw [hgcd] at hz
  have hz' : ∑ j, h j * z j = 1 := by rw [hz]
  have hv : ∀ j, v j ≠ 0 := by
    intro j h0; have := huv j; rw [h0, pr_zero_right] at this; exact zero_ne_one this
  rw [heightSq_eq_of_basis β (nfBasis (b := b) huv hh hg hz')]
  simp only [nfBasis_apply]
  rw [heightSq, det_nfBasis hv hz', map_mul, map_prod]
  refine mul_le_mul_of_nonneg_left ?_ (Finset.prod_nonneg fun j _ => Complex.normSq_nonneg _)
  have him : (∑ j, (b j * h j : ℂ) + g * ∑ j, (h j : ℂ) ^ 2 * (toC (u j) / toC (v j))).im =
      g * ∑ j, (h j : ℝ) ^ 2 / Complex.normSq (toC (v j)) := by
    have h1 : ∀ j, (toC (u j) / toC (v j)).im = 1 / Complex.normSq (toC (v j)) := by
      intro j
      have := toC_mul_conj (u j) (v j)
      rw [huv j] at this
      rw [Complex.div_im, ← sub_div]
      congr 1
      have := congrArg Complex.im this
      simp at this
      linarith
    have h2 : (∑ j, (b j * h j : ℂ)) = ((∑ j, b j * h j : ℤ) : ℝ) := by push_cast; rfl
    rw [Complex.add_im, h2, Complex.ofReal_im, zero_add, show (g : ℂ) = ((g : ℝ) : ℂ) by simp,
      Complex.im_ofReal_mul, Complex.im_sum]
    congr 1
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [show ((h j : ℂ) ^ 2) = (((h j : ℝ) ^ 2 : ℝ) : ℂ) by simp, Complex.im_ofReal_mul, h1]
    ring
  rw [← him, Complex.normSq_apply]
  nlinarith [sq_nonneg (∑ j, (b j * h j : ℂ) + g * ∑ j, (h j : ℂ) ^ 2 * (toC (u j) / toC (v j))).re]

/-! ### The bound -/

theorem four_mul_le (n s : ι → ℝ) (G : ℝ) (hn : ∀ j, 1 ≤ n j) (hs : ∀ j, 1 ≤ s j) (o : ι) :
    4 * ((Fintype.card ι : ℝ) - 1) * (G ^ 2 * s o) ≤ (∏ j, n j) * (G * ∑ j, s j / n j) ^ 2 := by
  have hpos : ∀ j, 0 < n j := fun j => lt_of_lt_of_le one_pos (hn j)
  set P := ∏ j ∈ Finset.univ.erase o, n j with hP
  set T := ∑ j ∈ Finset.univ.erase o, s j / n j with hT
  have e1 : ∏ j, n j = n o * P := (Finset.mul_prod_erase _ _ (Finset.mem_univ o)).symm
  have e2 : ∑ j, s j / n j = s o / n o + T := (Finset.add_sum_erase _ _ (Finset.mem_univ o)).symm
  have hPT : (Fintype.card ι : ℝ) - 1 ≤ P * T := by
    have hc : ((Finset.univ.erase o).card : ℝ) = (Fintype.card ι : ℝ) - 1 := by
      rw [Finset.card_erase_of_mem (Finset.mem_univ o), Finset.card_univ,
        Nat.cast_sub (Fintype.card_pos_iff.2 ⟨o⟩)]
      simp
    rw [← hc, hT, Finset.mul_sum, Finset.card_eq_sum_ones, Nat.cast_sum]
    refine Finset.sum_le_sum fun j hj => ?_
    have hq : 1 ≤ ∏ k ∈ (Finset.univ.erase o).erase j, n k :=
      Finset.one_le_prod₀ fun k _ => hn k
    rw [hP, ← Finset.mul_prod_erase _ _ hj]
    have : n j * (∏ k ∈ (Finset.univ.erase o).erase j, n k) * (s j / n j) =
        (∏ k ∈ (Finset.univ.erase o).erase j, n k) * s j := by
      have := (hpos j).ne'
      field_simp
    rw [this]
    push_cast
    nlinarith [hs j]
  have hP0 : 0 < P := Finset.prod_pos fun j _ => hpos j
  rw [e1, e2]
  have h1 : n o * P * (G * (s o / n o + T)) ^ 2 - 4 * (P * T) * (G ^ 2 * s o) =
      n o * P * G ^ 2 * (s o / n o - T) ^ 2 := by
    have := (hpos o).ne'
    field_simp; ring
  have h2 : 0 ≤ n o * P * G ^ 2 * (s o / n o - T) ^ 2 := by
    have := (hpos o).le; positivity
  have h3 : 0 ≤ G ^ 2 * s o := mul_nonneg (sq_nonneg _) (by linarith [hs o])
  nlinarith [mul_le_mul_of_nonneg_right hPT h3]

/-- `H² ≥ 4 (n - 1) (g h_o)²` for every torus `o`. -/
theorem heightSq_normalForm_ge {u v : ι → ℤ × ℤ} {g : ℤ} {h b : ι → ℤ}
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ≠ 0) (hg : g ≠ 0)
    (hgcd : Finset.univ.gcd h = 1) (β : Basis ι ℤ (normalForm u v g h b)) (o : ι) :
    4 * ((Fintype.card ι : ℝ) - 1) * ((g : ℝ) ^ 2 * (h o : ℝ) ^ 2) ≤
      heightSq fun i => (β i : ι → ℤ × ℤ) := by
  have : Nonempty ι := ⟨o⟩
  refine le_trans (four_mul_le _ (fun j => (h j : ℝ) ^ 2) g (fun j => one_le_normSq_toC ?_)
    (fun j => ?_) o) (heightSq_ge huv hh hg hgcd β)
  · intro h0; have := huv j; rw [h0, pr_zero_right] at this; exact zero_ne_one this
  · have : 0 < h j ^ 2 := by have := hh j; positivity
    exact_mod_cast this

/-! ### Product kernels -/

/-- The boundary kernel of `Σ_{0,n} × S¹` in the markings `(l_j, m_j)`:
`ℤ (∑ l_j) + {∑ y_j m_j : ∑ y_j = 0}`. -/
def productKernel (l m : ι → ℤ × ℤ) : Submodule ℤ (ι → ℤ × ℤ) :=
  Submodule.span ℤ {l} ⊔ fibrePart m fun _ => 1

/-- `L` is a product kernel for some markings. -/
def IsProductKernel (L : Submodule ℤ (ι → ℤ × ℤ)) : Prop :=
  ∃ l m : ι → ℤ × ℤ, (∀ j, pr (l j) (m j) = 1) ∧ L = productKernel l m

omit [DecidableEq ι] in
theorem isProductKernel_normalForm {u v : ι → ℤ × ℤ} {h b : ι → ℤ}
    (huv : ∀ j, pr (u j) (v j) = 1) (hh : ∀ j, h j ^ 2 = 1) :
    IsProductKernel (normalForm u v 1 h b) := by
  have hh' : ∀ j, h j * h j = 1 := fun j => by rw [← hh j]; ring
  refine ⟨sectionVec u v 1 h b, fun j => h j • v j, fun j => ?_, ?_⟩
  · simp only [sectionVec, pr_add_left, pr_smul_left, pr_smul_right, pr_self, huv]
    linear_combination hh j
  · rw [normalForm, productKernel]
    congr 1
    ext x
    constructor
    · rintro ⟨y, hy, rfl⟩
      refine ⟨fun j => h j * y j, by simpa using hy, ?_⟩
      funext j
      rw [smul_smul, show h j * y j * h j = (h j * h j) * y j by ring, hh' j, one_mul]
    · rintro ⟨y, hy, rfl⟩
      refine ⟨fun j => h j * y j, ?_, ?_⟩
      · rw [← hy]; refine Finset.sum_congr rfl fun j _ => ?_
        rw [← mul_assoc, hh' j]
      · funext j; rw [smul_smul, mul_comm]

/-- **Theorem 12, the bound.**  An indecomposable primitive Lagrangian in which one torus is
related to all the others is a product kernel or has `H² ≥ 16 (n - 1)`. -/
theorem isProductKernel_or_le_heightSq [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (o : ι)
    (hrel : ∀ k, k ≠ o → Related L o k) :
    IsProductKernel L ∨ ∀ β : Basis ι ℤ L,
      16 * ((Fintype.card ι : ℝ) - 1) ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
  obtain ⟨u, v, g, h, b, huv, hh, hg, hgcd, rfl⟩ := exists_normalForm hL hi o hrel
  by_cases hc : g = 1 ∧ ∀ j, h j ^ 2 = 1
  · obtain ⟨rfl, hc⟩ := hc
    exact Or.inl (isProductKernel_normalForm huv hc)
  right
  intro β
  have hcard : (1 : ℝ) ≤ Fintype.card ι := by exact_mod_cast Fintype.card_pos
  obtain ⟨j, hj⟩ : ∃ j, 4 ≤ g ^ 2 * h j ^ 2 := by
    by_contra! hlt
    apply hc
    have hpos : ∀ j, 1 ≤ h j ^ 2 := fun j => by
      have := hh j; have : 0 < h j ^ 2 := by positivity
      omega
    constructor
    · have := hlt o; have := hpos o
      by_contra hg1
      have : 2 ≤ g := by omega
      nlinarith
    · intro j
      have h1 := hlt j
      have h2 : h j ^ 2 < 4 := by nlinarith [hpos j]
      have l1 : -2 < h j := by nlinarith
      have l2 : h j < 2 := by nlinarith
      have h3 := hh j
      have : h j = -1 ∨ h j = 1 := by omega
      rcases this with e | e <;> rw [e] <;> norm_num
  have hj' : (4 : ℝ) ≤ (g : ℝ) ^ 2 * (h j : ℝ) ^ 2 := by exact_mod_cast hj
  have := heightSq_normalForm_ge huv hh (by omega) hgcd β j
  nlinarith

/-- **Corollary 13, the bound.**  Three tori: an indecomposable primitive Lagrangian is a product
kernel or has `H² ≥ 32`. -/
theorem isProductKernel_or_thirtyTwo_le {L : Submodule ℤ (Fin 3 → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) :
    IsProductKernel L ∨ ∀ β : Basis (Fin 3) ℤ L, 32 ≤ heightSq fun i => (β i : Fin 3 → ℤ × ℤ) := by
  refine (isProductKernel_or_le_heightSq hL hi 0 (related_three hL)).imp_right fun h β => ?_
  have := h β
  simp at this
  linarith

end NarainLattice
