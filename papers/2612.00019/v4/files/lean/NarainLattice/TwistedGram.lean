import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Tactic

/-!
# The Gram determinant of the twisted product kernel

Section 5 of the paper (ayumuRxiv:2612.00019): for `n = m + 1` boundary tori, the boundary kernel of
`Σ_{0,n} × S¹` with the marking of the first torus twisted `ν` times has the basis
`v₀ = ∑ e_j`, `v_j = f_j − f_1 − ν e_1`, whose Gram matrix is

  ⎛ n      −ν ⋯ −ν ⎞
  ⎜ −ν             ⎟
  ⎜  ⋮   1 + (1+ν²) J ⎟
  ⎝ −ν             ⎠

Its determinant is `n² + (n−1)² ν²`.
-/

open Matrix

namespace NarainLattice

variable (m : ℕ)

/-- The Gram matrix of `v₀, v₂, …, v_n` (`n = m + 1`), with rational entries. -/
def twistedGram (ν : ℚ) : Matrix (Unit ⊕ Fin m) (Unit ⊕ Fin m) ℚ :=
  fromBlocks (((m : ℚ) + 1) • (1 : Matrix Unit Unit ℚ))
    (replicateRow Unit fun _ => -ν)
    (replicateCol Unit fun _ => -ν)
    (1 + replicateCol Unit (fun _ => 1 + ν ^ 2) * replicateRow Unit (fun _ => (1 : ℚ)))

theorem det_twistedGram (ν : ℚ) :
    (twistedGram m ν).det = ((m : ℚ) + 1) ^ 2 + (m : ℚ) ^ 2 * ν ^ 2 := by
  have hn : ((m : ℚ) + 1) ≠ 0 := by positivity
  let _ : Invertible (((m : ℚ) + 1) • (1 : Matrix Unit Unit ℚ)) :=
    ⟨((m : ℚ) + 1)⁻¹ • 1,
      by rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul, Matrix.mul_one, inv_mul_cancel₀ hn,
        one_smul],
      by rw [Matrix.smul_mul, Matrix.mul_smul, smul_smul, Matrix.mul_one, mul_inv_cancel₀ hn,
        one_smul]⟩
  have hinv : ⅟(((m : ℚ) + 1) • (1 : Matrix Unit Unit ℚ)) = ((m : ℚ) + 1)⁻¹ • 1 := rfl
  have hS : (1 + replicateCol Unit (fun _ => 1 + ν ^ 2) * replicateRow Unit (fun _ => (1 : ℚ))
        - replicateCol Unit (fun _ => -ν) * ⅟(((m : ℚ) + 1) • (1 : Matrix Unit Unit ℚ))
          * replicateRow Unit (fun _ => -ν) : Matrix (Fin m) (Fin m) ℚ)
      = 1 + replicateCol Unit (fun _ => 1 + ν ^ 2 - ν ^ 2 / ((m : ℚ) + 1))
          * replicateRow Unit (fun _ => (1 : ℚ)) := by
    rw [hinv]
    ext i j
    simp [Matrix.mul_apply, Matrix.add_apply, Matrix.sub_apply, replicateCol, replicateRow]
    ring
  unfold twistedGram
  rw [det_fromBlocks₁₁, hS, det_one_add_replicateCol_mul_replicateRow]
  simp [dotProduct, Finset.sum_const, Finset.card_univ]
  field_simp
  ring

/-! ### The lattice itself

Coordinates: `Sum.inl t` is `e_t`, `Sum.inr t` is `f_t`, with the tori indexed by `Unit ⊕ Fin m`
(the twisted torus is `Sum.inl ()`). -/

/-- The basis `v₀ = ∑ e_t`, `v_j = f_j − f_1 − ν e_1` as the rows of a matrix. -/
def twistedBasis (ν : ℚ) : Matrix (Unit ⊕ Fin m) ((Unit ⊕ Fin m) ⊕ (Unit ⊕ Fin m)) ℚ :=
  Matrix.of fun i c =>
    match i, c with
    | Sum.inl _, Sum.inl _ => 1
    | Sum.inl _, Sum.inr _ => 0
    | Sum.inr _, Sum.inl (Sum.inl _) => -ν
    | Sum.inr _, Sum.inl (Sum.inr _) => 0
    | Sum.inr _, Sum.inr (Sum.inl _) => -1
    | Sum.inr j, Sum.inr (Sum.inr k) => if j = k then 1 else 0

/-- The Gram matrix of the basis is `twistedGram`. -/
theorem twistedBasis_gram (ν : ℚ) :
    twistedBasis m ν * (twistedBasis m ν)ᵀ = twistedGram m ν := by
  ext i j
  rcases i with i | i <;> rcases j with j | j <;>
    simp [twistedBasis, twistedGram, Matrix.mul_apply, Fintype.sum_sum_type, Matrix.one_apply,
      Finset.sum_ite_eq] <;> ring

/-- The squared height of the lattice: `H² = n² + (n − 1)² ν²` with `n = m + 1`. -/
theorem twisted_height_sq (ν : ℚ) :
    (twistedBasis m ν * (twistedBasis m ν)ᵀ).det = ((m : ℚ) + 1) ^ 2 + (m : ℚ) ^ 2 * ν ^ 2 := by
  rw [twistedBasis_gram, det_twistedGram]

/-- The rows are isotropic for the intersection form `∑_t (x_{e_t} y_{f_t} − x_{f_t} y_{e_t})`. -/
theorem twistedBasis_isotropic (ν : ℚ) (i i' : Unit ⊕ Fin m) :
    ∑ t, (twistedBasis m ν i (Sum.inl t) * twistedBasis m ν i' (Sum.inr t)
        - twistedBasis m ν i (Sum.inr t) * twistedBasis m ν i' (Sum.inl t)) = 0 := by
  rcases i with i | i <;> rcases i' with i' | i' <;>
    simp [twistedBasis, Fintype.sum_sum_type, Finset.sum_ite_eq]

/-- A maximal minor equal to `1` (columns `e_k` and all `f_j`, `j ≠ 1`), so the lattice spanned
by the rows over `ℤ` (for integer `ν`) is primitive. -/
theorem twistedBasis_unit_minor (ν : ℚ) (k : Fin m) :
    ((twistedBasis m ν).submatrix id
      (Sum.elim (fun _ : Unit => Sum.inl (Sum.inr k)) (fun j : Fin m => Sum.inr (Sum.inr j)))).det
      = 1 := by
  have h : (twistedBasis m ν).submatrix id
      (Sum.elim (fun _ : Unit => Sum.inl (Sum.inr k)) (fun j : Fin m => Sum.inr (Sum.inr j)))
      = 1 := by
    ext i j
    rcases i with i | i <;> rcases j with j | j <;> simp [twistedBasis, Matrix.one_apply]
  rw [h, det_one]

end NarainLattice
