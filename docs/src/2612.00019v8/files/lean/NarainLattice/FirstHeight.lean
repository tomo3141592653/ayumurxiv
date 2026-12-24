/-
The induction of Section 7 (second proof of the lower bound `h_n ≥ n + 3`):
if every indecomposable primitive Lagrangian on six tori that is not a product kernel
has `H² ≥ 81`, then on `n ≥ 6` tori every such lattice has `H² ≥ (n + 3)²`.

The hypothesis `h6` is NOT proved in this file.
-/
import NarainLattice.HeightSplit
import NarainLattice.Lemma3
import NarainLattice.Lemma4
import NarainLattice.Lemma5
import NarainLattice.HubBound

open Module

namespace NarainLattice

/-- A primitive Lagrangian has a basis indexed by the tori. -/
theorem exists_basis_of_isPrimLagrangian {κ : Type*} [Fintype κ]
    {M : Submodule ℤ (κ → ℤ × ℤ)} (hM : IsPrimLagrangian M) : Nonempty (Basis κ ℤ M) := by
  classical
  have h := hM.finrank_eq
  rw [Module.finrank_eq_card_chooseBasisIndex] at h
  exact ⟨(Module.Free.chooseBasis ℤ M).reindex (Fintype.equivOfCardEq h)⟩

/-- The step of the induction: from `n - 1 ≥ 6` tori to `n` tori. -/
theorem first_height_step {ι : Type} [Fintype ι] [DecidableEq ι] (hn : 7 ≤ Fintype.card ι)
    (ih : ∀ (κ : Type) [Fintype κ] [DecidableEq κ], Fintype.card κ + 1 = Fintype.card ι →
      ∀ M : Submodule ℤ (κ → ℤ × ℤ), IsPrimLagrangian M → Indecomposable M →
      ¬ IsProductKernel M → ∀ β : Basis κ ℤ M,
        ((Fintype.card κ : ℝ) + 3) ^ 2 ≤ heightSq fun i => (β i : κ → ℤ × ℤ))
    {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) (hi : Indecomposable L)
    (hpk : ¬ IsProductKernel L) (β : Basis ι ℤ L) :
    ((Fintype.card ι : ℝ) + 3) ^ 2 ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
  classical
  by_cases hhub : ∃ o, ∀ k, k ≠ o → Related L o k
  · obtain ⟨o, ho⟩ := hhub
    rcases hub_heightSq_ge hL hi (by omega) o ho with h | h
    · exact absurd h hpk
    · exact h β
  obtain ⟨j⟩ : Nonempty ι := Fintype.card_pos_iff.1 (by omega)
  have he0 : ((1 : ℤ), (0 : ℤ)) ≠ 0 := by simp
  have hf0 : ((0 : ℤ), (1 : ℤ)) ≠ 0 := by simp
  have hLe := Lv_isPrimLagrangian hL hi (by omega) j he0
  have hLf := Lv_isPrimLagrangian hL hi (by omega) j hf0
  obtain ⟨βe⟩ := exists_basis_of_isPrimLagrangian hLe
  obtain ⟨βf⟩ := exists_basis_of_isPrimLagrangian hLf
  obtain ⟨a, b, d, hd, hH, hfa, heb, ha1, hb1, h4⟩ := heightSq_split hL hi (by omega) j β βf βe
  have hcard : Fintype.card {i // i ≠ j} + 1 = Fintype.card ι := by
    have := card_ne j; omega
  have hcardR : (Fintype.card {i // i ≠ j} : ℝ) + 1 = Fintype.card ι := by exact_mod_cast hcard
  have hd1 : (1 : ℝ) ≤ (d : ℝ) ^ 2 := by
    have h1 : (1 : ℤ) ≤ d ^ 2 := by
      have h2 : 0 < d ^ 2 := by positivity
      omega
    exact_mod_cast h1
  have hn' : (7 : ℝ) ≤ Fintype.card ι := by exact_mod_cast hn
  have hc0 : (0 : ℝ) ≤ covolSq (Nsub L j) := by exact_mod_cast (covolSq_pos (Nsub L j)).le
  have hdc : (covolSq (Nsub L j) : ℝ) ≤ (d : ℝ) ^ 2 * (covolSq (Nsub L j) : ℝ) := by nlinarith
  have key : ∀ v : ℤ × ℤ, v ≠ 0 → Indecomposable (Lv L j v) → IsPrimLagrangian (Lv L j v) →
      ∀ (βv : Basis {i // i ≠ j} ℤ (Lv L j v)) (x y : ℝ),
        heightSq (fun i => (βv i : {i // i ≠ j} → ℤ × ℤ)) ≤ x → 1 ≤ y →
        heightSq (fun i => (β i : ι → ℤ × ℤ)) = x + y + 2 * (d : ℝ) ^ 2 * (covolSq (Nsub L j) : ℝ) →
        ((Fintype.card ι : ℝ) + 3) ^ 2 ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
    intro v hv hiv hLv βv x y hx hy hxy
    by_cases hp : IsProductKernel (Lv L j v)
    · rcases covolSq_Nsub_ge_of_productKernel hL hi (by omega) j v hv hp with h | h
      · exact absurd h hhub
      · have h' : ((Fintype.card ι : ℝ) - 2) ^ 2 ≤ (covolSq (Nsub L j) : ℝ) := by exact_mod_cast h
        nlinarith [mul_nonneg (sub_nonneg.2 hn') (by linarith : (0 : ℝ) ≤ 3 * (Fintype.card ι : ℝ) - 1)]
    · have h1 := ih {i // i ≠ j} hcard (Lv L j v) hLv hiv hp βv
      rcases covolSq_Nsub_ge_or_hub hL hi (by omega) j with h | h
      · have h' : 2 * (Fintype.card ι : ℝ) - 4 ≤ (covolSq (Nsub L j) : ℝ) := by exact_mod_cast h
        have h2 : ((Fintype.card ι : ℝ) + 2) ^ 2 ≤ x := by
          have : (Fintype.card {i // i ≠ j} : ℝ) + 3 = (Fintype.card ι : ℝ) + 2 := by linarith
          rw [this] at h1; linarith
        nlinarith
      · exact absurd h hhub
  rcases Lv_indecomposable_or hL hi j (1, 0) (0, 1) (by simp [pr]) hLe hLf with h | h
  · exact key (1, 0) he0 h hLe βe b a heb ha1 (by rw [hH]; ring)
  · exact key (0, 1) hf0 h hLf βf a b hfa hb1 hH

/-- **The induction of Section 7.** If `H² ≥ 81` for every indecomposable primitive Lagrangian
on six tori that is not a product kernel (hypothesis `h6`, not proved here), then
`H² ≥ (n + 3)²` for every such lattice on `n ≥ 6` tori. -/
theorem first_height_ge
    (h6 : ∀ (κ : Type) [Fintype κ] [DecidableEq κ], Fintype.card κ = 6 →
      ∀ L : Submodule ℤ (κ → ℤ × ℤ), IsPrimLagrangian L → Indecomposable L →
      ¬ IsProductKernel L → ∀ β : Basis κ ℤ L,
        (81 : ℝ) ≤ heightSq fun i => (β i : κ → ℤ × ℤ)) :
    ∀ (n : ℕ), 6 ≤ n → ∀ (ι : Type) [Fintype ι] [DecidableEq ι], Fintype.card ι = n →
      ∀ L : Submodule ℤ (ι → ℤ × ℤ), IsPrimLagrangian L → Indecomposable L →
      ¬ IsProductKernel L → ∀ β : Basis ι ℤ L,
        ((Fintype.card ι : ℝ) + 3) ^ 2 ≤ heightSq fun i => (β i : ι → ℤ × ℤ) := by
  intro n hn
  induction n, hn using Nat.le_induction with
  | base =>
    intro ι _ _ hc L hL hi hpk β
    have h := h6 ι hc L hL hi hpk β
    rw [hc]; norm_num; exact h
  | succ n hn ih =>
    intro ι _ _ hc L hL hi hpk β
    exact first_height_step (by omega)
      (fun κ _ _ hκ M hM hiM hpM βM => ih κ (by omega) M hM hiM hpM βM) hL hi hpk β

end NarainLattice
