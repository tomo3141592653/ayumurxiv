import NarainLattice.TightBound

/-!
# No two tori related: `covol(N)² ≥ (n - 1)²`

* `card_mul_card_le_union` : gluing bases across two disjoint sets, one of them closed under the
  exchange graph.
* `one_add_mul_le_card_bases` : if every closed set meeting the base `B₀` has at least two
  elements outside `B₀`, and there are no loops, the number of bases is at least
  `1 + |B₀| |E \ B₀|`.
* `sq_le_covolSq_Nsub_of_not_related` : if no two tori are related in `L`, then
  `covol(L ∩ V')² ≥ (n - 1)²` for every torus `j`.
-/

open Module Matrix

namespace NarainLattice

section Glue

variable {V E : Type*} [AddCommGroup V] [Module ℚ V] [DecidableEq E] [Fintype E]
variable {w : E → V} {n : ℕ}

/-- For `T` closed under the exchange graph and `U` disjoint from `T`: the bases agreeing with
`B₀` outside `T ∪ U` are at least (those agreeing outside `T`) × (those agreeing outside `U`). -/
theorem card_mul_card_le_union {B₀ T U : Finset E} (hB₀ : IsB w n B₀)
    (hT : ∀ x ∈ T, ∀ y, Joined w n B₀ x y → y ∈ T) (hTU : Disjoint T U) :
    (basesIn w n B₀ T).card * (basesIn w n B₀ U).card ≤ (basesIn w n B₀ (T ∪ U)).card := by
  rw [← Finset.card_product]
  have hU : ∀ c ∈ T, c ∉ U := fun c hc hcU => Finset.disjoint_left.1 hTU hc hcU
  refine Finset.card_le_card_of_injOn (fun p => (p.1 ∩ T) ∪ (p.2 \ T)) ?_ ?_
  · intro p hp
    have hp := Finset.mem_product.1 hp
    have hp2 : p.2 ∈ basesIn w n B₀ Tᶜ := by
      have h := mem_basesIn.1 hp.2
      exact mem_basesIn.2 ⟨h.1, fun c hc => h.2 c (hU c (by simpa using hc))⟩
    refine mem_basesIn.2 ⟨isB_glue hB₀ hT hp.1 hp2, fun c hc => ?_⟩
    rw [Finset.mem_union, not_or] at hc
    have := (mem_basesIn.1 hp.2).2 c hc.2
    simpa [hc.1] using this
  · intro p hp q hq h
    have hp := Finset.mem_product.1 (Finset.mem_coe.1 hp)
    have hq := Finset.mem_product.1 (Finset.mem_coe.1 hq)
    have key : ∀ c, (c ∈ p.1 ∩ T ∪ p.2 \ T) ↔ (c ∈ q.1 ∩ T ∪ q.2 \ T) := fun c => by
      rw [show p.1 ∩ T ∪ p.2 \ T = q.1 ∩ T ∪ q.2 \ T from h]
    have hp1 := (mem_basesIn.1 hp.1).2
    have hp2 := (mem_basesIn.1 hp.2).2
    have hq1 := (mem_basesIn.1 hq.1).2
    have hq2 := (mem_basesIn.1 hq.2).2
    refine Prod.ext (Finset.ext fun c => ?_) (Finset.ext fun c => ?_)
    · by_cases hc : c ∈ T
      · simpa [hc] using key c
      · rw [hp1 c hc, hq1 c hc]
    · by_cases hc : c ∈ T
      · rw [hp2 c (hU c hc), hq2 c (hU c hc)]
      · simpa [hc] using key c

private theorem arith3 (r s r' s' : ℕ) (h0 : r = 0 → s = 0) (h1 : 1 ≤ r → 2 ≤ s) (hr' : 1 ≤ r')
    (hs' : 2 ≤ s') : 1 + (r + r') * (s + s') ≤ (1 + r * s) * (1 + r' * s') := by
  rcases Nat.eq_zero_or_pos r with h | h
  · have hs := h0 h
    subst h; subst hs
    simp
  · have hs := h1 h
    have hx : 2 ≤ r * s' := by nlinarith
    have hy : 2 ≤ r' * s := by nlinarith
    obtain ⟨p, hp⟩ := Nat.exists_eq_add_of_le hx
    obtain ⟨q, hq⟩ := Nat.exists_eq_add_of_le hy
    have e : r * s * (r' * s') = (2 + p) * (2 + q) := by rw [← hp, ← hq]; ring
    nlinarith [e, Nat.zero_le (p * q)]

/-- If every set closed under the exchange graph which meets `B₀` has at least two elements
outside `B₀`, and no element outside `B₀` is a loop, then there are at least
`1 + |B₀| |E \ B₀|` bases. -/
theorem one_add_mul_le_card_bases {B₀ : Finset E} (hB₀ : IsB w n B₀)
    (h2 : ∀ S : Finset E, (∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S) → (S ∩ B₀).Nonempty →
      2 ≤ (S \ B₀).card)
    (h3 : ∀ y ∉ B₀, ∃ x, Swap w n B₀ x y) :
    1 + B₀.card * (B₀ᶜ).card ≤ (basesIn w n B₀ Finset.univ).card := by
  classical
  let Inv : Finset E → Prop := fun T => (∀ x ∈ T, ∀ y, Joined w n B₀ x y → y ∈ T) ∧
    (T ∩ B₀ = ∅ → T = ∅) ∧ 1 + (T ∩ B₀).card * (T \ B₀).card ≤ (basesIn w n B₀ T).card
  have h0 : Inv ∅ := by
    refine ⟨fun x hx => absurd hx (Finset.notMem_empty x), fun _ => rfl, ?_⟩
    have : B₀ ∈ basesIn w n B₀ ∅ := mem_basesIn.2 ⟨hB₀, fun _ _ => Iff.rfl⟩
    have := Finset.card_pos.2 ⟨_, this⟩
    simpa using this
  obtain ⟨T, hT, hmax⟩ := Finset.exists_max_image (Finset.univ.filter Inv) Finset.card
    ⟨∅, Finset.mem_filter.2 ⟨Finset.mem_univ _, h0⟩⟩
  obtain ⟨hTc, hTe, hTn⟩ : Inv T := (Finset.mem_filter.1 hT).2
  have hsub : B₀ ⊆ T := by
    intro x hxB
    by_contra hxT
    obtain ⟨S, hxS, hS, hmin, hcnt⟩ := exists_closed_count hB₀ x
    have hST : S ⊆ S \ T := hmin (S \ T) (by
      intro u hu y huy
      rw [Finset.mem_sdiff] at hu ⊢
      exact ⟨hS u hu.1 y huy, fun hyT => hu.2 (hTc y hyT u huy.symm)⟩)
      (Finset.mem_sdiff.2 ⟨hxS, hxT⟩)
    have hdj : Disjoint T S := Finset.disjoint_left.2 fun c hcT hcS =>
      (Finset.mem_sdiff.1 (hST hcS)).2 hcT
    have hmul := card_mul_card_le_union hB₀ hTc hdj
    have hr' : 1 ≤ (S ∩ B₀).card := Finset.card_pos.2 ⟨x, Finset.mem_inter.2 ⟨hxS, hxB⟩⟩
    have hs' : 2 ≤ (S \ B₀).card := h2 S hS ⟨x, Finset.mem_inter.2 ⟨hxS, hxB⟩⟩
    have e1 : ((T ∪ S) ∩ B₀).card = (T ∩ B₀).card + (S ∩ B₀).card := by
      rw [Finset.union_inter_distrib_right, Finset.card_union_of_disjoint
        (hdj.mono Finset.inter_subset_left Finset.inter_subset_left)]
    have e2 : ((T ∪ S) \ B₀).card = (T \ B₀).card + (S \ B₀).card := by
      rw [Finset.union_sdiff_distrib, Finset.card_union_of_disjoint
        (hdj.mono Finset.sdiff_subset Finset.sdiff_subset)]
    have har := arith3 (T ∩ B₀).card (T \ B₀).card (S ∩ B₀).card (S \ B₀).card
      (fun h => by
        have := hTe (Finset.card_eq_zero.1 h)
        rw [this]; simp)
      (fun h => h2 T hTc (Finset.card_pos.1 h)) hr' hs'
    have hInv : Inv (T ∪ S) := by
      refine ⟨fun u hu y huy => ?_, fun h => ?_, ?_⟩
      · rcases Finset.mem_union.1 hu with hu | hu
        · exact Finset.mem_union_left _ (hTc u hu y huy)
        · exact Finset.mem_union_right _ (hS u hu y huy)
      · exact absurd (Finset.mem_inter.2 ⟨Finset.mem_union_right T hxS, hxB⟩)
          (by rw [h]; exact Finset.notMem_empty x)
      · rw [e1, e2]
        have hcnt' : 1 + (S ∩ B₀).card * (S \ B₀).card ≤ (basesIn w n B₀ S).card := by omega
        exact le_trans har (le_trans (Nat.mul_le_mul hTn hcnt') hmul)
    have := hmax (T ∪ S) (Finset.mem_filter.2 ⟨Finset.mem_univ _, hInv⟩)
    rw [Finset.card_union_of_disjoint hdj] at this
    have := Finset.card_pos.2 ⟨x, hxS⟩
    omega
  have hTu : T = Finset.univ := by
    apply Finset.eq_univ_of_forall
    intro y
    by_cases hy : y ∈ B₀
    · exact hsub hy
    · obtain ⟨x, hsw⟩ := h3 y hy
      exact hTc x (hsub hsw.1) y (Or.inl hsw)
  rw [hTu, Finset.univ_inter, ← Finset.compl_eq_univ_sdiff] at hTn
  exact hTn

end Glue

section Lattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem card_subtype_ne' (j : ι) :
    Fintype.card {i // i ≠ j} + 1 = Fintype.card ι := by
  rw [Fintype.card_subtype, Finset.filter_ne', Finset.card_erase_of_mem (Finset.mem_univ j),
    Finset.card_univ]
  have := Fintype.card_pos_iff.2 ⟨j⟩
  omega

/-- For any basis of `N = L ∩ V'`: if no two tori are related in `L`, the Gram determinant is at
least `(n - 1)²`. -/
theorem sq_le_gramG_Nsub_of_not_related {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι)
    (hno : ∀ i k, i ≠ k → ¬ Related L i k) (j : ι) {ρ : Type*} [Fintype ρ] [DecidableEq ρ]
    (b : Basis ρ ℤ (Nsub L j)) :
    ((Fintype.card ι : ℤ) - 1) ^ 2 ≤ (gramG fun r => (b r : {i // i ≠ j} → ℤ × ℤ)).det := by
  classical
  have hrk := finrank_Nsub_add_two hL hi (by omega) j
  rw [Module.finrank_eq_card_basis b] at hrk
  obtain ⟨B₀, hB₀⟩ := exists_isB_colQ b
  obtain ⟨o, ho⟩ : B₀.Nonempty := Finset.card_pos.1 (by rw [hB₀.1]; omega)
  -- no loops
  have h3 : ∀ y ∉ B₀, ∃ x,
      Swap (colQ fun r => (b r : {i // i ≠ j} → ℤ × ℤ)) (Fintype.card ρ) B₀ x y := by
    intro y hy
    by_contra! hns
    have := mem_span_sdiff hB₀.2 (Finset.Subset.refl B₀) ⟨o, ho⟩ (y := y) fun x hx =>
      not_swap_span hB₀ hx hy (hns x)
    rw [Finset.sdiff_self, Finset.coe_empty, Set.image_empty, Submodule.span_empty] at this
    have hy0 := (Submodule.mem_bot ℚ).1 this
    obtain ⟨v, hv, hvN⟩ := exists_line_of_coordL_eq_zero (Nsub L j) y.1 y.2
      (fun x hx => coordL_eq_zero_of_colQ_eq_zero b y hy0 x hx)
    exact hno y.1.1 j y.1.2 (related_of_Nsub_line hL hi (by omega) j y.1.1 y.1.2 v hv hvN)
  -- every closed set meeting `B₀` has two elements outside `B₀`
  have h2 : ∀ S : Finset ({i // i ≠ j} × Bool),
      (∀ x ∈ S, ∀ y, Joined (colQ fun r => (b r : {i // i ≠ j} → ℤ × ℤ)) (Fintype.card ρ)
        B₀ x y → y ∈ S) → (S ∩ B₀).Nonempty → 2 ≤ (S \ B₀).card := by
    rintro S hS ⟨x, hx⟩
    by_contra hlt
    have hle : (S \ B₀).card ≤ 1 := by omega
    rw [Finset.mem_inter] at hx
    obtain ⟨y₀, hy₀⟩ : ∃ y₀, ∀ c ∈ S \ B₀, c = y₀ := by
      rcases (S \ B₀).eq_empty_or_nonempty with he | ⟨y₀, hy₀⟩
      · exact ⟨x, fun c hc => by rw [he] at hc; exact absurd hc (Finset.notMem_empty c)⟩
      · exact ⟨y₀, fun c hc => Finset.card_le_one.1 hle c hc y₀ hy₀⟩
    obtain ⟨z, hz, hz0, hzc⟩ := exists_ne_zero_of_not_swap b hB₀ hx.2 {c | c ≠ x ∧ c ≠ y₀}
      (fun c hc => ⟨hc.1, fun hsw => hc.2
        (hy₀ c (Finset.mem_sdiff.2 ⟨hS x hx.1 c (Or.inl hsw), hsw.2.1⟩))⟩)
    have hzt : ∀ t, t ≠ x.1 → t ≠ y₀.1 → z t = 0 := by
      intro t h1 h2
      ext
      · simpa using hzc (t, true)
          ⟨fun h => h1 (congrArg Prod.fst h), fun h => h2 (congrArg Prod.fst h)⟩
      · simpa using hzc (t, false)
          ⟨fun h => h1 (congrArg Prod.fst h), fun h => h2 (congrArg Prod.fst h)⟩
    by_cases hik : x.1 = y₀.1
    · exact hz0 (eq_zero_of_Nsub_single hL hi (by omega) j z hz x.1 fun k hk =>
        hzt k hk (by rw [← hik]; exact hk))
    · refine hno x.1.1 y₀.1.1 (fun h => hik (Subtype.ext h)) ⟨ext j z 0, hz, ?_, ?_⟩
      · intro h0
        apply hz0
        have := congrArg (drop j) h0
        rw [drop_ext] at this
        exact this
      · intro k hk1 hk2
        by_cases hkj : k = j
        · rw [hkj]; exact ext_self j _ _
        · rw [show ext j z 0 k = z ⟨k, hkj⟩ from ext_of_ne j z 0 ⟨k, hkj⟩]
          exact hzt _ (fun h => hk1 (congrArg Subtype.val h))
            (fun h => hk2 (congrArg Subtype.val h))
  have hcount := one_add_mul_le_card_bases hB₀ h2 h3
  have hCB := card_bases_le_gramG_det b B₀
  have hcompl : (B₀ᶜ).card = Fintype.card ι := by
    rw [Finset.card_compl, hB₀.1, Fintype.card_prod, Fintype.card_bool]
    have := card_subtype_ne' j
    omega
  rw [hB₀.1, hcompl] at hcount
  have h4 : ((1 + Fintype.card ρ * Fintype.card ι : ℕ) : ℤ) ≤
      ((basesIn (colQ fun r => (b r : {i // i ≠ j} → ℤ × ℤ)) (Fintype.card ρ) B₀
        Finset.univ).card : ℤ) := by exact_mod_cast hcount
  have h5 : (Fintype.card ι : ℤ) = Fintype.card ρ + 2 := by exact_mod_cast hrk.symm
  have h6 : ((Fintype.card ι : ℤ) - 1) ^ 2 = ((1 + Fintype.card ρ * Fintype.card ι : ℕ) : ℤ) := by
    push_cast
    rw [h5]
    ring
  rw [h6]
  exact le_trans h4 hCB

/-- **No relations.**  If no two tori are related in `L` (`n ≥ 3`), then
`covol(L ∩ V')² ≥ (n - 1)²` for every torus `j`. -/
theorem sq_le_covolSq_Nsub_of_not_related {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι)
    (hno : ∀ i k, i ≠ k → ¬ Related L i k) (j : ι) :
    ((Fintype.card ι : ℤ) - 1) ^ 2 ≤ covolSq (Nsub L j) := by
  classical
  rw [covolSq_eq (Module.Free.chooseBasis ℤ (Nsub L j))]
  exact sq_le_gramG_Nsub_of_not_related hL hi hn hno j _

end Lattice

end NarainLattice
