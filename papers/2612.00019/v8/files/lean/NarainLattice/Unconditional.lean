/-
Theorem `first` without any hypothesis: for `n ≥ 4` tori, an indecomposable primitive
Lagrangian that is not a product kernel has `H² ≥ min((2n-3)², (n+3)²)`.

The tori are divided into classes by the relation `Related`.  One class: `HubBound`.
Two classes: `TwoClasses`.  A class of at least two tori whose complement is not a class:
`ThreeClasses`.  No two tori related: `NoRelationHeight`.
-/
import NarainLattice.FirstHeight
import NarainLattice.TwoClasses
import NarainLattice.ThreeClasses
import NarainLattice.NoRelationHeight

open Module

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- **Theorem C.** If some pair of tori is not related, then `H² ≥ (2n-3)²` (`n ≥ 4`). -/
theorem sq_le_covolSq_of_not_related {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι)
    (hnr : ∃ i k, i ≠ k ∧ ¬ Related L i k) :
    (2 * (Fintype.card ι : ℝ) - 3) ^ 2 ≤ (covolSq L : ℝ) := by
  classical
  obtain ⟨i₀, k₀, hik₀, hnr₀⟩ := hnr
  by_cases hex : ∃ i k, i ≠ k ∧ Related L i k
  · obtain ⟨i, k, hik, hrik⟩ := hex
    set a : Finset ι := Finset.univ.filter (fun m => m = i ∨ Related L i m) with ha
    have hmem : ∀ m, m ∈ a ↔ (m = i ∨ Related L i m) := by
      intro m; simp [ha]
    have hrel : ∀ x ∈ a, ∀ y ∈ a, x ≠ y → Related L x y := by
      intro x hx y hy hxy
      rcases (hmem x).1 hx with rfl | hx'
      · rcases (hmem y).1 hy with rfl | hy'
        · exact absurd rfl hxy
        · exact hy'
      · rcases (hmem y).1 hy with rfl | hy'
        · exact hx'.symm
        · by_cases hxi : x = i
          · subst hxi; exact hy'
          by_cases hyi : y = i
          · subst hyi; exact hx'.symm
          exact Related.trans hL hi hxi (Ne.symm hyi) hxy hx'.symm hy'
    have hout : ∀ x ∈ a, ∀ m, m ∉ a → ¬ Related L x m := by
      intro x hx m hm hxm
      have hm' := (not_congr (hmem m)).1 hm
      rw [not_or] at hm'
      rcases (hmem x).1 hx with rfl | hx'
      · exact hm'.2 hxm
      · by_cases hxi : x = i
        · subst hxi; exact hm'.2 hxm
        have hxm' : x ≠ m := fun h => hm (h ▸ hx)
        exact hm'.2 (Related.trans hL hi (Ne.symm hxi) hxm' (Ne.symm hm'.1) hx' hxm)
    have hia : i ∈ a := (hmem i).2 (Or.inl rfl)
    have hka : k ∈ a := (hmem k).2 (Or.inr hrik)
    have ha2 : 2 ≤ a.card := Finset.one_lt_card.2 ⟨i, hia, k, hka, hik⟩
    have hbne : (aᶜ : Finset ι).Nonempty := by
      by_contra hne
      rw [Finset.not_nonempty_iff_eq_empty, Finset.compl_eq_empty_iff] at hne
      exact hnr₀ (hrel i₀ (hne ▸ Finset.mem_univ _) k₀ (hne ▸ Finset.mem_univ _) hik₀)
    have hZ : (2 * (Fintype.card ι : ℤ) - 3) ^ 2 ≤ covolSq L := by
      by_cases hb : ∀ x ∈ aᶜ, ∀ y ∈ aᶜ, x ≠ y → Related L x y
      · exact two_classes_covolSq_ge' hL hi hn a ⟨i, hia⟩ hbne hrel hb
          (fun x hx y hy => hout x hx y (Finset.mem_compl.1 hy))
      · push_neg at hb
        obtain ⟨x, hx, y, hy, hxy, hnxy⟩ := hb
        exact (three_classes_gt hL hi a ha2 hrel hout ⟨x, hx, y, hy, hxy, hnxy⟩).le
    exact_mod_cast hZ
  · push_neg at hex
    obtain ⟨β⟩ := exists_basis_of_isPrimLagrangian hL
    have h := four_mul_sq_le_heightSq_of_not_related hL hi (by omega) hex β
    rw [heightSq_eq_covolSq hL β] at h
    have hn' : (4 : ℝ) ≤ Fintype.card ι := by exact_mod_cast hn
    nlinarith

/-- **Theorem `first`, lower bound, with no hypothesis.** For `n ≥ 4` tori, an indecomposable
primitive Lagrangian that is not a product kernel has `H² ≥ (2n-3)²` or `H² ≥ (n+3)²`. -/
theorem first_height {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι) (hpk : ¬ IsProductKernel L)
    (β : Basis ι ℤ L) :
    min ((2 * (Fintype.card ι : ℝ) - 3) ^ 2) (((Fintype.card ι : ℝ) + 3) ^ 2) ≤
      heightSq fun i => (β i : ι → ℤ × ℤ) := by
  classical
  rw [min_le_iff]
  by_cases hall : ∀ i k : ι, i ≠ k → Related L i k
  · right
    obtain ⟨o⟩ : Nonempty ι := Fintype.card_pos_iff.1 (by omega)
    rcases hub_heightSq_ge hL hi hn o (fun k hk => hall o k (Ne.symm hk)) with h | h
    · exact absurd h hpk
    · exact h β
  · left
    push_neg at hall
    rw [heightSq_eq_covolSq hL β]
    exact sq_le_covolSq_of_not_related hL hi hn hall

end NarainLattice
