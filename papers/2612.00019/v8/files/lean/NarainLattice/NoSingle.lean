import NarainLattice.GramTools
import NarainLattice.ShortestTerm

/-!
# A primitive Lagrangian with no vector in a single torus has height at least `m`

`card_sq_le_covolSq_of_no_single`: if `K` is a primitive Lagrangian on `m` tori and no nonzero
vector of `K` lies in a single torus, then `m² ≤ covolSq K` (that is, `H(K) ≥ m`).

`K` may be decomposable.  Strong induction on `m`: an indecomposable `K` has `H(K) ≥ m`
(`card_sq_le_heightSq`); if `K` splits across `A`, the two parts are primitive Lagrangians on the
subtypes with the same property, each on at least two tori, the squared covolume is the product,
and `a² b² ≥ (a + b)²` for `a, b ≥ 2`.
-/

open Module

namespace NarainLattice

/-- No nonzero vector of `K` lies in a single torus. -/
def NoSingle {κ : Type*} (K : Submodule ℤ (κ → ℤ × ℤ)) : Prop :=
  ∀ i, ∀ x ∈ K, (∀ k, k ≠ i → x k = 0) → x = 0

section

variable {κ : Type*} [Fintype κ]

/-- A primitive Lagrangian on a single torus contains a nonzero vector of that torus. -/
theorem not_noSingle_of_card_eq_one {K : Submodule ℤ (κ → ℤ × ℤ)} (hK : IsPrimLagrangian K)
    (hc : Fintype.card κ = 1) : ¬ NoSingle K := by
  intro hns
  obtain ⟨i, hi⟩ := Fintype.card_eq_one_iff.1 hc
  have hpos : 0 < finrank ℤ K := by rw [hK.finrank_eq, hc]; exact one_pos
  obtain ⟨x, hx⟩ := Module.finrank_pos_iff_exists_ne_zero.1 hpos
  exact hx (Subtype.ext (hns i x x.2 fun k hk => absurd (hi k) hk))

/-- The part of a primitive Lagrangian on the tori in `A`, over the subtype: it is isotropic and
saturated, and inherits `NoSingle`. -/
theorem comap_extZ_isotropic (A : Set κ) [DecidablePred (· ∈ A)] {K : Submodule ℤ (κ → ℤ × ℤ)}
    (hK : ∀ x ∈ K, ∀ y ∈ K, omega x y = 0) :
    ∀ x ∈ K.comap (extZ A), ∀ y ∈ K.comap (extZ A), omega x y = 0 := by
  intro x hx y hy
  rw [← omega_extZ A]
  exact hK _ hx _ hy

omit [Fintype κ] in
theorem comap_extZ_saturated (A : Set κ) [DecidablePred (· ∈ A)] {K : Submodule ℤ (κ → ℤ × ℤ)}
    (hK : ∀ (k : ℤ) (x : κ → ℤ × ℤ), k ≠ 0 → k • x ∈ K → x ∈ K) (k : ℤ)
    (x : {i // i ∈ A} → ℤ × ℤ) (hk : k ≠ 0) (hx : k • x ∈ K.comap (extZ A)) :
    x ∈ K.comap (extZ A) := by
  have : k • extZ A x ∈ K := by
    rw [← map_smul]; exact hx
  exact hK k _ hk this

omit [Fintype κ] in
theorem comap_extZ_noSingle (A : Set κ) [DecidablePred (· ∈ A)] {K : Submodule ℤ (κ → ℤ × ℤ)}
    (hns : NoSingle K) : NoSingle (K.comap (extZ A)) := by
  intro i x hx h
  apply extZ_injective A
  rw [map_zero]
  refine hns i _ hx fun k hk => ?_
  by_cases hkA : k ∈ A
  · have := h ⟨k, hkA⟩ (fun e => hk (congrArg Subtype.val e))
    rw [show extZ A x k = x ⟨k, hkA⟩ from extZ_apply_coe A x ⟨k, hkA⟩]
    exact this
  · exact extZ_apply_of_not_mem A x hkA

omit [Fintype κ] in
theorem supportedOn_inf_compl (A : Set κ) : supportedOn A ⊓ supportedOn Aᶜ = (⊥ : Submodule ℤ (κ → ℤ × ℤ)) := by
  classical
  rw [eq_bot_iff]
  rintro x ⟨h1, h2⟩
  rw [Submodule.mem_bot]
  funext i
  by_cases h : i ∈ A
  · exact h2 i (by simpa using h)
  · exact h1 i h

/-- If a primitive Lagrangian splits across `A`, both parts have full rank. -/
theorem finrank_parts_of_split {K : Submodule ℤ (κ → ℤ × ℤ)} (hK : IsPrimLagrangian K)
    (A : Set κ) [DecidablePred (· ∈ A)] (hs : SplitAcross K A) :
    finrank ℤ (K.comap (extZ A)) = Fintype.card {i // i ∈ A} ∧
      finrank ℤ (K.comap (extZ Aᶜ)) = Fintype.card {i // i ∈ Aᶜ} := by
  classical
  have h1 := finrank_le_of_isotropic _ (comap_extZ_isotropic A hK.isotropic)
  have h2 := finrank_le_of_isotropic _ (comap_extZ_isotropic Aᶜ hK.isotropic)
  have hd : (K ⊓ supportedOn A) ⊓ (K ⊓ supportedOn Aᶜ) = ⊥ := by
    rw [eq_bot_iff, ← supportedOn_inf_compl A]
    exact inf_le_inf inf_le_right inf_le_right
  have h3 := finrank_sup_of_disjoint _ _ hd
  rw [← hs, hK.finrank_eq, ← finrank_comap_extZ, ← finrank_comap_extZ] at h3
  have h4 : Fintype.card {i // i ∈ A} + Fintype.card {i // i ∈ Aᶜ} = Fintype.card κ := by
    have := Fintype.card_subtype_compl (fun i => i ∈ A)
    have h5 := Fintype.card_subtype_le (fun i => i ∈ A)
    simp only [Set.mem_compl_iff]
    omega
  omega

end

/-- **`H(K) ≥ m`** for a primitive Lagrangian `K` on `m` tori with no nonzero vector in a single
torus (`K` may be decomposable). -/
theorem card_sq_le_covolSq_of_no_single.{u} {κ : Type u} [Fintype κ]
    {K : Submodule ℤ (κ → ℤ × ℤ)} (hK : IsPrimLagrangian K) (hns : NoSingle K) :
    (Fintype.card κ : ℤ) ^ 2 ≤ covolSq K := by
  classical
  suffices H : ∀ n : ℕ, ∀ (κ : Type u) [Fintype κ] (K : Submodule ℤ (κ → ℤ × ℤ)),
      Fintype.card κ = n → IsPrimLagrangian K → NoSingle K →
      (Fintype.card κ : ℤ) ^ 2 ≤ covolSq K from H _ κ K rfl hK hns
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro κ _ K hn hK hns
    by_cases hi : Indecomposable K
    · -- indecomposable: `card_sq_le_heightSq`
      rcases Nat.lt_or_ge (Fintype.card κ) 2 with hc | hc
      · have h01 : Fintype.card κ = 0 ∨ Fintype.card κ = 1 := by omega
        rcases h01 with h0 | h1
        · rw [h0]; simpa using (covolSq_pos K).le
        · exact absurd hns (not_noSingle_of_card_eq_one hK h1)
      · have : Nontrivial κ := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
        have hcard : Fintype.card (Module.Free.ChooseBasisIndex ℤ K) = Fintype.card κ := by
          rw [← Module.finrank_eq_card_chooseBasisIndex, hK.finrank_eq]
        let β : Basis κ ℤ K :=
          (Module.Free.chooseBasis ℤ K).reindex (Fintype.equivOfCardEq hcard)
        have h1 := card_sq_le_heightSq hK hi β
        rw [heightSq_eq_covolSq hK β] at h1
        exact_mod_cast h1
    · -- split across `A`
      unfold Indecomposable at hi
      push Not at hi
      obtain ⟨A, hA, hAc, hs⟩ := hi
      obtain ⟨f1, f2⟩ := finrank_parts_of_split hK A hs
      have hK1 : IsPrimLagrangian (K.comap (extZ A)) :=
        ⟨comap_extZ_isotropic A hK.isotropic, comap_extZ_saturated A hK.saturated, f1⟩
      have hK2 : IsPrimLagrangian (K.comap (extZ Aᶜ)) :=
        ⟨comap_extZ_isotropic Aᶜ hK.isotropic, comap_extZ_saturated Aᶜ hK.saturated, f2⟩
      have hn1 := comap_extZ_noSingle A hns
      have hn2 := comap_extZ_noSingle Aᶜ hns
      have hsum : Fintype.card {i // i ∈ A} + Fintype.card {i // i ∈ Aᶜ} = Fintype.card κ := by
        have := Fintype.card_subtype_compl (fun i => i ∈ A)
        have h5 := Fintype.card_subtype_le (fun i => i ∈ A)
        simp only [Set.mem_compl_iff]
        omega
      have ha0 : Fintype.card {i // i ∈ A} ≠ 0 := by
        obtain ⟨i, hi⟩ := hA
        have : Nonempty {i // i ∈ A} := ⟨⟨i, hi⟩⟩
        exact Fintype.card_ne_zero
      have hb0 : Fintype.card {i // i ∈ Aᶜ} ≠ 0 := by
        obtain ⟨i, hi⟩ := hAc
        have : Nonempty {i // i ∈ Aᶜ} := ⟨⟨i, hi⟩⟩
        exact Fintype.card_ne_zero
      have ha1 : Fintype.card {i // i ∈ A} ≠ 1 := fun h =>
        not_noSingle_of_card_eq_one hK1 h hn1
      have hb1 : Fintype.card {i // i ∈ Aᶜ} ≠ 1 := fun h =>
        not_noSingle_of_card_eq_one hK2 h hn2
      have e1 := ih _ (by omega) {i // i ∈ A} _ rfl hK1 hn1
      have e2 := ih _ (by omega) {i // i ∈ Aᶜ} _ rfl hK2 hn2
      rw [covolSq_comap_extZ] at e1 e2
      have hprod : covolSq K = covolSq (K ⊓ supportedOn A) * covolSq (K ⊓ supportedOn Aᶜ) := by
        have h0 := covolSq_sup_of_orthogonal (K ⊓ supportedOn A) (K ⊓ supportedOn Aᶜ)
          fun x hx y hy => euc_eq_zero_of_supportedOn hx.2 hy.2
        rw [← h0]
        exact congrArg covolSq hs
      rw [hprod, ← hsum]
      have ha2 : (2 : ℤ) ≤ (Fintype.card {i // i ∈ A} : ℤ) := by omega
      have hb2 : (2 : ℤ) ≤ (Fintype.card {i // i ∈ Aᶜ} : ℤ) := by omega
      push_cast
      calc ((Fintype.card {i // i ∈ A} : ℤ) + (Fintype.card {i // i ∈ Aᶜ} : ℤ)) ^ 2
          ≤ (Fintype.card {i // i ∈ A} : ℤ) ^ 2 * (Fintype.card {i // i ∈ Aᶜ} : ℤ) ^ 2 := by
            have hab : (Fintype.card {i // i ∈ A} : ℤ) + (Fintype.card {i // i ∈ Aᶜ} : ℤ) ≤
                (Fintype.card {i // i ∈ A} : ℤ) * (Fintype.card {i // i ∈ Aᶜ} : ℤ) := by
              nlinarith [mul_nonneg (sub_nonneg.2 ha2) (sub_nonneg.2 hb2)]
            have := mul_self_le_mul_self (by positivity) hab
            nlinarith
        _ ≤ _ := mul_le_mul e1 e2 (by positivity) (le_trans (by positivity) e1)

/-- The same for a lattice on the tori of `B` inside a larger set of tori: if `K ⊂ V_B` is
isotropic, saturated, of rank `|B|`, and has no nonzero vector in a single torus, then
`|B|² ≤ covolSq K`. -/
theorem card_sq_le_covolSq_of_noSingle_of_le_supportedOn {κ : Type*} [Fintype κ] (B : Set κ)
    [DecidablePred (· ∈ B)] (K : Submodule ℤ (κ → ℤ × ℤ)) (hKB : K ≤ supportedOn B)
    (hiso : ∀ x ∈ K, ∀ y ∈ K, omega x y = 0)
    (hsat : ∀ (k : ℤ) (x : κ → ℤ × ℤ), k ≠ 0 → k • x ∈ K → x ∈ K)
    (hfr : finrank ℤ K = Fintype.card {i // i ∈ B}) (hns : NoSingle K) :
    (Fintype.card {i // i ∈ B} : ℤ) ^ 2 ≤ covolSq K := by
  have hKinf : K ⊓ supportedOn B = K := inf_eq_left.2 hKB
  have hK' : IsPrimLagrangian (K.comap (extZ B)) :=
    ⟨comap_extZ_isotropic B hiso, comap_extZ_saturated B hsat, by
      rw [finrank_comap_extZ, hKinf, hfr]⟩
  have h1 := card_sq_le_covolSq_of_no_single hK' (comap_extZ_noSingle B hns)
  rwa [covolSq_comap_extZ, hKinf] at h1

end NarainLattice
