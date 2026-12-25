import NarainLattice.NoRelation
import NarainLattice.HeightSplit

/-!
# No two tori related: `H² ≥ 4 (n - 1)²`

`four_mul_sq_le_heightSq_of_not_related`: `sq_le_covolSq_Nsub_of_not_related` (`NoRelation.lean`)
with `heightSq_split` (`HeightSplit.lean`).
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem exists_basis_Lv {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0) :
    Nonempty (Basis {i // i ≠ j} ℤ (Lv L j v)) := by
  have h := (Lv_isPrimLagrangian hL hi hn j hv).finrank_eq
  exact ⟨(Module.finBasis ℤ (Lv L j v)).reindex (Fintype.equivOfCardEq (by simpa using h))⟩

/-- **No relations.**  If no two tori are related in `L` (`n ≥ 3`), then `H(L)² ≥ 4 (n - 1)²`. -/
theorem four_mul_sq_le_heightSq_of_not_related {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι)
    (hno : ∀ i k, i ≠ k → ¬ Related L i k) (β : Basis ι ℤ L) :
    4 * ((Fintype.card ι : ℝ) - 1) ^ 2 ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
  obtain ⟨j⟩ : Nonempty ι := Fintype.card_pos_iff.1 (by omega)
  obtain ⟨βf⟩ := exists_basis_Lv hL hi (by omega) j (v := (0, 1)) (by simp)
  obtain ⟨βe⟩ := exists_basis_Lv hL hi (by omega) j (v := (1, 0)) (by simp)
  obtain ⟨a, b, d, hd, -, -, -, -, -, h4⟩ := heightSq_split hL hi (by omega) j β βf βe
  have hc := sq_le_covolSq_Nsub_of_not_related hL hi hn hno j
  have hc' : ((Fintype.card ι : ℝ) - 1) ^ 2 ≤ (covolSq (Nsub L j) : ℝ) := by exact_mod_cast hc
  have hd1 : (1 : ℝ) ≤ (d : ℝ) ^ 2 := by
    have : (1 : ℤ) ≤ d ^ 2 := by
      have := sq_nonneg d
      have : d ^ 2 ≠ 0 := pow_ne_zero 2 hd
      omega
    exact_mod_cast this
  have hpos : (0 : ℝ) ≤ ((Fintype.card ι : ℝ) - 1) ^ 2 := sq_nonneg _
  nlinarith [mul_le_mul hd1 hc' hpos (by linarith)]

end NarainLattice
