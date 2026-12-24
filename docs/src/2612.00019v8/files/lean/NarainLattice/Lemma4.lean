import NarainLattice.Covol
import NarainLattice.NormalForm
import NarainLattice.BaseCount

/-!
# Lemma `n5l4`: `N = L ∩ V'` is large or special

`N = Nsub L j` has rank `n - 2` in the `n - 1` tori other than `j`.

* `isB_glue`, `card_mul_card_le` : for a set `S` closed under the exchange graph of a base `B₀`,
  a base agreeing with `B₀` outside `S` and a base agreeing with `B₀` on `S` can be glued; so the
  number of bases is at least the product of the two numbers.
* `two_mul_le_card_bases_or` : a vector configuration of rank `n` without coloops has at least
  `2 n` bases, unless all its nonzero vectors lie in a set of `n + 1` elements.
* `related_of_Nsub_line` : if all vectors of `N` have their component on the torus `a` on one line
  `ℤ v`, then `a` is related to `j` in `L`.
* `related_of_Nsub_lines` : if this holds on every torus, any two tori other than `j` are related.
* `covolSq_Nsub_ge_or_hub` : `covol(N)² ≥ 2 n - 4`, or one torus is related to all the others.
-/

open Module Matrix

namespace NarainLattice

/-! ### Gluing bases across a closed set -/

section Glue

variable {V E : Type*} [AddCommGroup V] [Module ℚ V] [DecidableEq E]
variable {w : E → V} {n : ℕ}

theorem disjoint_span_image_of_linearIndepOn {s t u : Set E} (h : LinearIndepOn ℚ w u)
    (hs : s ⊆ u) (ht : t ⊆ u) (hst : Disjoint s t) :
    Disjoint (Submodule.span ℚ (w '' s)) (Submodule.span ℚ (w '' t)) := by
  have key := LinearIndependent.disjoint_span_image h
    (s := (Subtype.val : u → E) ⁻¹' s) (t := (Subtype.val : u → E) ⁻¹' t)
    (hst.preimage _)
  have e : ∀ r : Set E, r ⊆ u →
      (fun x : u => w x) '' ((Subtype.val : u → E) ⁻¹' r) = w '' r := by
    intro r hr
    ext v
    constructor
    · rintro ⟨x, hx, rfl⟩; exact ⟨x, hx, rfl⟩
    · rintro ⟨x, hx, rfl⟩; exact ⟨⟨x, hr hx⟩, hx, rfl⟩
  rw [e s hs, e t ht] at key
  exact key

/-- If `w y` lies in the span of `B₀ - x` for every `x ∈ T ⊆ B₀`, it lies in the span of
`B₀ \ T`. -/
theorem mem_span_sdiff {B₀ T : Finset E} (hB₀ : LinearIndepOn ℚ w (B₀ : Set E)) (hT : T ⊆ B₀)
    (hTne : T.Nonempty) {y : E}
    (h : ∀ x ∈ T, w y ∈ Submodule.span ℚ (w '' (B₀.erase x : Set E))) :
    w y ∈ Submodule.span ℚ (w '' ((B₀ \ T : Finset E) : Set E)) := by
  have hcoef : ∀ z ∈ T, ∃ c : E → ℚ, c z = 0 ∧ ∑ i ∈ B₀, c i • w i = w y := by
    intro z hz
    obtain ⟨c, hc⟩ := (Submodule.mem_span_image_finset_iff_exists_fun' ℚ).1 (h z hz)
    refine ⟨fun i => if i = z then 0 else c i, by simp, ?_⟩
    rw [← hc, ← Finset.add_sum_erase _ _ (hT hz)]
    simp only [ite_true, zero_smul, zero_add]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [if_neg (Finset.ne_of_mem_erase hi)]
  obtain ⟨z₀, hz₀⟩ := hTne
  obtain ⟨c, -, hcs⟩ := hcoef z₀ hz₀
  have hzero : ∀ z ∈ T, c z = 0 := by
    intro z hz
    obtain ⟨d, hd, hds⟩ := hcoef z hz
    have h0 : ∑ i ∈ B₀, (c i - d i) • w i = 0 := by
      simp only [sub_smul, Finset.sum_sub_distrib, hcs, hds, sub_self]
    have := (linearIndepOn_finset_iff.1 hB₀) (fun i => c i - d i) h0 z (hT hz)
    linarith
  rw [← hcs]
  refine Submodule.sum_mem _ fun i hi => ?_
  by_cases hiT : i ∈ T
  · rw [hzero i hiT, zero_smul]; exact Submodule.zero_mem _
  · exact Submodule.smul_mem _ _ (Submodule.subset_span
      ⟨i, by exact_mod_cast Finset.mem_sdiff.2 ⟨hi, hiT⟩, rfl⟩)

theorem not_swap_span {B₀ : Finset E} (hB₀ : IsB w n B₀) {x y : E} (hx : x ∈ B₀) (hy : y ∉ B₀)
    (h : ¬ Swap w n B₀ x y) : w y ∈ Submodule.span ℚ (w '' (B₀.erase x : Set E)) := by
  by_contra hc
  exact h ⟨hx, hy, (isB_insert_erase hB₀ hx hy).2 hc⟩

theorem mem_span_inter_of_closed {B₀ S : Finset E} (hB₀ : IsB w n B₀)
    (hS : ∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S) (hne : (B₀ \ S).Nonempty) {y : E}
    (hy : y ∈ S) : w y ∈ Submodule.span ℚ (w '' ((B₀ ∩ S : Finset E) : Set E)) := by
  by_cases hyB : y ∈ B₀
  · exact Submodule.subset_span ⟨y, by exact_mod_cast Finset.mem_inter.2 ⟨hyB, hy⟩, rfl⟩
  · have := mem_span_sdiff hB₀.2 Finset.sdiff_subset hne (y := y) fun x hx => by
      rw [Finset.mem_sdiff] at hx
      exact not_swap_span hB₀ hx.1 hyB fun hsw => hx.2 (hS y hy x (Or.inr hsw))
    have e : B₀ \ (B₀ \ S) = B₀ ∩ S := by
      ext c; simp only [Finset.mem_sdiff, Finset.mem_inter]; tauto
    rwa [e] at this

theorem mem_span_sdiff_of_closed {B₀ S : Finset E} (hB₀ : IsB w n B₀)
    (hS : ∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S) (hne : (B₀ ∩ S).Nonempty) {y : E}
    (hy : y ∉ S) : w y ∈ Submodule.span ℚ (w '' ((B₀ \ S : Finset E) : Set E)) := by
  by_cases hyB : y ∈ B₀
  · exact Submodule.subset_span ⟨y, by exact_mod_cast Finset.mem_sdiff.2 ⟨hyB, hy⟩, rfl⟩
  · have := mem_span_sdiff hB₀.2 Finset.inter_subset_left hne (y := y) fun x hx => by
      rw [Finset.mem_inter] at hx
      exact not_swap_span hB₀ hx.1 hyB fun hsw => hy (hS x hx.2 y (Or.inl hsw))
    have e : B₀ \ (B₀ ∩ S) = B₀ \ S := by
      ext c; simp only [Finset.mem_sdiff, Finset.mem_inter]; tauto
    rwa [e] at this

variable [Fintype E]

/-- **Gluing.**  Let `S` be closed under the exchange graph of the base `B₀`.  If `A₁` is a base
agreeing with `B₀` outside `S` and `A₂` a base agreeing with `B₀` on `S`, then
`(A₁ ∩ S) ∪ (A₂ \ S)` is a base. -/
theorem isB_glue {B₀ S A₁ A₂ : Finset E} (hB₀ : IsB w n B₀)
    (hS : ∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S)
    (h₁ : A₁ ∈ basesIn w n B₀ S) (h₂ : A₂ ∈ basesIn w n B₀ Sᶜ) :
    IsB w n ((A₁ ∩ S) ∪ (A₂ \ S)) := by
  rw [mem_basesIn] at h₁ h₂
  obtain ⟨hA₁, h₁⟩ := h₁
  obtain ⟨hA₂, h₂⟩ := h₂
  have h₂' : ∀ c ∈ S, (c ∈ A₂ ↔ c ∈ B₀) := fun c hc => h₂ c (by simpa using hc)
  have e₁ : A₁ \ S = B₀ \ S := by
    ext c; simp only [Finset.mem_sdiff]
    constructor
    · rintro ⟨h, hc⟩; exact ⟨(h₁ c hc).1 h, hc⟩
    · rintro ⟨h, hc⟩; exact ⟨(h₁ c hc).2 h, hc⟩
  have e₂ : A₂ ∩ S = B₀ ∩ S := by
    ext c; simp only [Finset.mem_inter]
    constructor
    · rintro ⟨h, hc⟩; exact ⟨(h₂' c hc).1 h, hc⟩
    · rintro ⟨h, hc⟩; exact ⟨(h₂' c hc).2 h, hc⟩
  have c₁ := Finset.card_inter_add_card_sdiff A₁ S
  have c₂ := Finset.card_inter_add_card_sdiff A₂ S
  have c₀ := Finset.card_inter_add_card_sdiff B₀ S
  rw [e₁, hA₁.1] at c₁
  rw [e₂, hA₂.1] at c₂
  rw [hB₀.1] at c₀
  have hdj : Disjoint (A₁ ∩ S) (A₂ \ S) := by
    rw [Finset.disjoint_left]
    intro c h1 h2
    exact (Finset.mem_sdiff.1 h2).2 (Finset.mem_inter.1 h1).2
  refine ⟨by rw [Finset.card_union_of_disjoint hdj]; omega, ?_⟩
  rw [Finset.coe_union]
  refine LinearIndepOn.union (hA₁.2.mono (by exact_mod_cast Finset.inter_subset_left))
    (hA₂.2.mono (by exact_mod_cast Finset.sdiff_subset)) ?_
  by_cases ha : (B₀ \ S).Nonempty
  swap
  · have h0 : (B₀ \ S).card = 0 := by
      rw [Finset.card_eq_zero]; exact Finset.not_nonempty_iff_eq_empty.1 ha
    have : A₂ \ S = ∅ := Finset.card_eq_zero.1 (by omega)
    rw [this, Finset.coe_empty, Set.image_empty, Submodule.span_empty]
    exact disjoint_bot_right
  by_cases hb : (B₀ ∩ S).Nonempty
  swap
  · have h0 : (B₀ ∩ S).card = 0 := by
      rw [Finset.card_eq_zero]; exact Finset.not_nonempty_iff_eq_empty.1 hb
    have : A₁ ∩ S = ∅ := Finset.card_eq_zero.1 (by omega)
    rw [this, Finset.coe_empty, Set.image_empty, Submodule.span_empty]
    exact disjoint_bot_left
  refine Disjoint.mono (Submodule.span_le.2 ?_) (Submodule.span_le.2 ?_)
    (disjoint_span_image_of_linearIndepOn hB₀.2
      (by exact_mod_cast (Finset.inter_subset_left : B₀ ∩ S ⊆ B₀))
      (by exact_mod_cast (Finset.sdiff_subset : B₀ \ S ⊆ B₀))
      (Finset.disjoint_coe.2 (Finset.disjoint_left.2 fun c h1 h2 =>
        (Finset.mem_sdiff.1 h2).2 (Finset.mem_inter.1 h1).2)))
  · rintro _ ⟨y, hy, rfl⟩
    have hy' : y ∈ A₁ ∩ S := by exact_mod_cast hy
    exact mem_span_inter_of_closed hB₀ hS ha (Finset.mem_inter.1 hy').2
  · rintro _ ⟨y, hy, rfl⟩
    have hy' : y ∈ A₂ \ S := by exact_mod_cast hy
    exact mem_span_sdiff_of_closed hB₀ hS hb (Finset.mem_sdiff.1 hy').2

/-- The number of bases is at least (bases agreeing with `B₀` outside `S`) × (bases agreeing with
`B₀` on `S`), for `S` closed under the exchange graph. -/
theorem card_mul_card_le {B₀ S : Finset E} (hB₀ : IsB w n B₀)
    (hS : ∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S) :
    (basesIn w n B₀ S).card * (basesIn w n B₀ Sᶜ).card ≤
      (basesIn w n B₀ Finset.univ).card := by
  rw [← Finset.card_product]
  refine Finset.card_le_card_of_injOn (fun p => (p.1 ∩ S) ∪ (p.2 \ S)) ?_ ?_
  · intro p hp
    have hp := Finset.mem_product.1 hp
    exact mem_basesIn.2 ⟨isB_glue hB₀ hS hp.1 hp.2, fun c hc => absurd (Finset.mem_univ c) hc⟩
  · intro p hp q hq h
    have hp := Finset.mem_product.1 (Finset.mem_coe.1 hp)
    have hq := Finset.mem_product.1 (Finset.mem_coe.1 hq)
    have key : ∀ c, (c ∈ p.1 ∩ S ∪ p.2 \ S) ↔ (c ∈ q.1 ∩ S ∪ q.2 \ S) := fun c => by
      rw [show p.1 ∩ S ∪ p.2 \ S = q.1 ∩ S ∪ q.2 \ S from h]
    have hp1 := (mem_basesIn.1 hp.1).2
    have hp2 := (mem_basesIn.1 hp.2).2
    have hq1 := (mem_basesIn.1 hq.1).2
    have hq2 := (mem_basesIn.1 hq.2).2
    refine Prod.ext (Finset.ext fun c => ?_) (Finset.ext fun c => ?_)
    · by_cases hc : c ∈ S
      · simpa [hc] using key c
      · rw [hp1 c hc, hq1 c hc]
    · by_cases hc : c ∈ S
      · rw [hp2 c (by simpa using hc), hq2 c (by simpa using hc)]
      · simpa [hc] using key c

/-- Without coloops, each element of `B₀ \ S` gives a base agreeing with `B₀` on `S`. -/
theorem card_sdiff_add_one_le {B₀ S : Finset E} (hB₀ : IsB w n B₀)
    (hS : ∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S)
    (hco : ∀ x ∈ B₀, ∃ y, Swap w n B₀ x y) :
    (B₀ \ S).card + 1 ≤ (basesIn w n B₀ Sᶜ).card := by
  have H : ∀ x, ∃ C : Finset E, x ∈ B₀ \ S →
      C ∈ basesIn w n B₀ Sᶜ ∧ x ∉ C ∧ ∀ x' ∈ B₀, x' ≠ x → x' ∈ C := by
    intro x
    by_cases hx : x ∈ B₀ \ S
    swap
    · exact ⟨∅, fun h => absurd h hx⟩
    rw [Finset.mem_sdiff] at hx
    obtain ⟨y, hsw⟩ := hco x hx.1
    have hyS : y ∉ S := fun h => hx.2 (hS y h x (Or.inr hsw))
    obtain ⟨-, hyB, hB₁⟩ := hsw
    have hxy : x ≠ y := by rintro rfl; exact hyB hx.1
    refine ⟨insert y (B₀.erase x), fun _ => ⟨mem_basesIn.2 ⟨hB₁, fun c hc => ?_⟩,
      by simp [hxy], fun x' h1 h2 => by simp [h1, h2]⟩⟩
    have hcS : c ∈ S := by simpa using hc
    have c1 : c ≠ x := by rintro rfl; exact hx.2 hcS
    have c2 : c ≠ y := by rintro rfl; exact hyS hcS
    simp [c1, c2]
  choose C hC using H
  have hB₀mem : B₀ ∈ basesIn w n B₀ Sᶜ := mem_basesIn.2 ⟨hB₀, fun _ _ => Iff.rfl⟩
  have hsub : insert B₀ ((B₀ \ S).image C) ⊆ basesIn w n B₀ Sᶜ := by
    intro A hA
    rcases Finset.mem_insert.1 hA with rfl | hA
    · exact hB₀mem
    · obtain ⟨x, hx, rfl⟩ := Finset.mem_image.1 hA
      exact (hC x hx).1
  have hnot : B₀ ∉ (B₀ \ S).image C := by
    intro h
    obtain ⟨x, hx, hxe⟩ := Finset.mem_image.1 h
    exact (hC x hx).2.1 (by rw [hxe]; exact (Finset.mem_sdiff.1 hx).1)
  have hinj : Set.InjOn C ((B₀ \ S : Finset E) : Set E) := by
    intro x hx x' hx' h
    have hx := Finset.mem_coe.1 hx
    have hx' := Finset.mem_coe.1 hx'
    by_contra hne
    exact (hC x hx).2.1 (by rw [h]; exact (hC x' hx').2.2 x (Finset.mem_sdiff.1 hx).1 hne)
  calc (B₀ \ S).card + 1 = (insert B₀ ((B₀ \ S).image C)).card := by
        rw [Finset.card_insert_of_notMem hnot, Finset.card_image_of_injOn hinj]
    _ ≤ _ := Finset.card_le_card hsub

private theorem arith1 (r s t N : ℕ) (hr : 1 ≤ r) (hs : 1 ≤ s) (ht : 1 ≤ t)
    (h : (r * s + 1) * (t + 1) ≤ N) : 2 * (r + t) ≤ N := by
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le hr
  obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hs
  obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le ht
  nlinarith [Nat.zero_le (a * b * c), Nat.zero_le (a * b), Nat.zero_le (a * c),
    Nat.zero_le (b * c), Nat.zero_le b]

private theorem arith2 (r s t N : ℕ) (hs : 2 ≤ s) (h : (r * s + 1) * (t + 1) ≤ N) :
    2 * r ≤ N := by
  nlinarith [Nat.zero_le (r * s * t), Nat.zero_le t, Nat.mul_le_mul_left r hs]

/-- A vector configuration with a base `B₀` of `n` elements and no coloops has at least `2 n`
bases, unless all its nonzero vectors lie in a set of `n + 1` elements. -/
theorem two_mul_le_card_bases_or {B₀ : Finset E} (hB₀ : IsB w n B₀)
    (hco : ∀ x ∈ B₀, ∃ y, Swap w n B₀ x y) :
    2 * n ≤ (basesIn w n B₀ Finset.univ).card ∨
      ∃ S : Finset E, S.card = n + 1 ∧ ∀ e ∉ S, w e = 0 := by
  rcases B₀.eq_empty_or_nonempty with he | ⟨o, ho⟩
  · left
    have : n = 0 := by rw [← hB₀.1, he, Finset.card_empty]
    omega
  obtain ⟨S, hoS, hS, -, hcount⟩ := exists_closed_count hB₀ o
  have hmul := card_mul_card_le hB₀ hS
  have hsec := card_sdiff_add_one_le hB₀ hS hco
  have hr : 1 ≤ (S ∩ B₀).card := Finset.card_pos.2 ⟨o, Finset.mem_inter.2 ⟨hoS, ho⟩⟩
  obtain ⟨y, hy⟩ := hco o ho
  have hs : 1 ≤ (S \ B₀).card :=
    Finset.card_pos.2 ⟨y, Finset.mem_sdiff.2 ⟨hS o hoS y (Or.inl hy), hy.2.1⟩⟩
  have hc₀ := Finset.card_inter_add_card_sdiff B₀ S
  rw [hB₀.1, Finset.inter_comm] at hc₀
  have htot : ((S ∩ B₀).card * (S \ B₀).card + 1) * ((B₀ \ S).card + 1) ≤
      (basesIn w n B₀ Finset.univ).card := le_trans (Nat.mul_le_mul hcount hsec) hmul
  by_cases ht : 1 ≤ (B₀ \ S).card
  · left
    have := arith1 _ _ _ _ hr hs ht htot
    omega
  have ht0 : (B₀ \ S).card = 0 := by omega
  rw [ht0, add_zero] at hc₀
  by_cases hs2 : 2 ≤ (S \ B₀).card
  · left
    have := arith2 _ _ _ _ hs2 htot
    omega
  right
  have hsub : B₀ ⊆ S := Finset.sdiff_eq_empty_iff_subset.1 (Finset.card_eq_zero.1 ht0)
  refine ⟨S, ?_, fun e he => ?_⟩
  · have := Finset.card_inter_add_card_sdiff S B₀
    omega
  · have heB : e ∉ B₀ := fun h => he (hsub h)
    have := mem_span_sdiff hB₀.2 (Finset.Subset.refl B₀) ⟨o, ho⟩ (y := e) fun x hx =>
      not_swap_span hB₀ hx heB fun hsw => he (hS x (hsub hx) e (Or.inl hsw))
    rw [Finset.sdiff_self, Finset.coe_empty, Set.image_empty, Submodule.span_empty] at this
    exact (Submodule.mem_bot ℚ).1 this

end Glue

/-! ### The lattice `N` -/

section Lattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- (F2) The projection of `L` to one torus has rank two. -/
private theorem exists_pr_ne_zero' {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) :
    ∃ w₁ ∈ L, ∃ w₂ ∈ L, pr (w₁ j) (w₂ j) ≠ 0 := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 hn
  by_contra! hc
  have h0 : ∀ l ∈ L, l j = 0 := by
    intro l hl
    apply hL.eq_zero_of_single_mem hi j
    rw [hL.mem_iff]
    intro y hy
    rw [omega_single_left]
    exact hc l hl y hy
  have h1 : Pi.single j ((1, 0) : ℤ × ℤ) ∈ L := by
    rw [hL.mem_iff]
    intro y hy
    rw [omega_single_left, h0 y hy, pr_zero_right]
  have := hL.eq_zero_of_single_mem hi j _ h1
  simp at this

/-- `x ↦ ext j x 0` as a linear map. -/
private def extL (j : ι) : ({i // i ≠ j} → ℤ × ℤ) →ₗ[ℤ] (ι → ℤ × ℤ) where
  toFun x := ext j x 0
  map_add' x y := by
    have := ext_add j x y 0 0
    rw [add_zero] at this
    exact this
  map_smul' k x := by
    have := ext_smul j k x 0
    rw [smul_zero] at this
    exact this

private theorem extL_apply (j : ι) (x : {i // i ≠ j} → ℤ × ℤ) : extL j x = ext j x 0 := rfl

private theorem extL_injective (j : ι) : Function.Injective (extL j) := by
  intro x x' h
  have := congrArg (drop j) h
  rw [extL_apply, extL_apply, drop_ext, drop_ext] at this
  exact this

private theorem card_subtype_ne (j : ι) :
    Fintype.card {i // i ≠ j} + 1 = Fintype.card ι := by
  rw [Fintype.card_subtype, Finset.filter_ne', Finset.card_erase_of_mem (Finset.mem_univ j),
    Finset.card_univ]
  have := Fintype.card_pos_iff.2 ⟨j⟩
  omega

/-- `N = L ∩ V'` has rank `n - 2`. -/
theorem finrank_Nsub_add_two {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) :
    finrank ℤ (Nsub L j) + 2 = Fintype.card ι := by
  obtain ⟨w₁, hw₁, w₂, hw₂, hd⟩ := exists_pr_ne_zero' hL hi hn j
  let f : L →ₗ[ℤ] ℤ × ℤ := (LinearMap.proj j).comp L.subtype
  have hrn := LinearMap.finrank_range_add_finrank_ker f
  rw [hL.finrank_eq] at hrn
  have hr2 : finrank ℤ (LinearMap.range f) = 2 := by
    apply le_antisymm
    · have := Submodule.finrank_le (LinearMap.range f)
      simpa [Module.finrank_prod] using this
    · have hli : LinearIndependent ℤ ![(⟨w₁ j, ⟨⟨w₁, hw₁⟩, rfl⟩⟩ : LinearMap.range f),
          ⟨w₂ j, ⟨⟨w₂, hw₂⟩, rfl⟩⟩] := by
        rw [LinearIndependent.pair_iff]
        intro s t hst
        have h : s • w₁ j + t • w₂ j = 0 := congrArg Subtype.val hst
        have e1 : pr (s • w₁ j + t • w₂ j) (w₂ j) = 0 := by rw [h]; exact pr_zero_left _
        rw [pr_add_left, pr_smul_left, pr_smul_left, pr_self, mul_zero, add_zero] at e1
        have e2 : pr (w₁ j) (s • w₁ j + t • w₂ j) = 0 := by rw [h]; exact pr_zero_right _
        rw [pr_add_right, pr_smul_right, pr_smul_right, pr_self, mul_zero, zero_add] at e2
        exact ⟨(mul_eq_zero.1 e1).resolve_right hd, (mul_eq_zero.1 e2).resolve_right hd⟩
      have := hli.fintype_card_le_finrank
      simpa using this
  let g : Nsub L j →ₗ[ℤ] LinearMap.ker f :=
    { toFun := fun x => ⟨⟨ext j x.1 0, x.2⟩, by
        rw [LinearMap.mem_ker]; exact ext_self j _ _⟩
      map_add' := fun x y => Subtype.ext (Subtype.ext ((extL j).map_add x.1 y.1))
      map_smul' := fun k x => Subtype.ext (Subtype.ext ((extL j).map_smul k x.1)) }
  have hinj : Function.Injective g := by
    intro x y h
    have h' : ext j x.1 0 = ext j y.1 0 := congrArg (fun l : LinearMap.ker f => l.1.1) h
    have := congrArg (drop j) h'
    rw [drop_ext, drop_ext] at this
    exact Subtype.ext this
  have hsurj : Function.Surjective g := by
    intro l
    have hl : l.1.1 j = 0 := LinearMap.mem_ker.1 l.2
    have e := ext_drop j l.1.1
    rw [hl] at e
    refine ⟨⟨drop j l.1.1, ?_⟩, ?_⟩
    · rw [mem_Nsub, e]; exact l.1.2
    · exact Subtype.ext (Subtype.ext e)
  have hker := (LinearEquiv.ofBijective g ⟨hinj, hsurj⟩).finrank_eq
  omega

/-- An isotropic lattice on the tori of `A` has rank at most `|A|`. -/
theorem finrank_le_card_of_isotropic_of_le_supportedOn (A : Finset ι)
    (M : Submodule ℤ (ι → ℤ × ℤ)) (hM : M ≤ supportedOn (A : Set ι))
    (h : ∀ x ∈ M, ∀ y ∈ M, omega x y = 0) : finrank ℤ M ≤ A.card := by
  have hd : M ⊓ M.map (rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] _).toLinearMap = ⊥ := by
    rw [eq_bot_iff]
    rintro x ⟨hx, y, hy, rfl⟩
    have : y = 0 := eq_zero_of_omega_rot y (h _ hy _ hx)
    simp [this]
  have h1 := finrank_sup_of_disjoint _ _ hd
  have hle : M ⊔ M.map (rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] _).toLinearMap ≤ supportedOn (A : Set ι) := by
    refine sup_le hM ?_
    rintro _ ⟨y, hy, rfl⟩ k hk
    change (-(y k).2, (y k).1) = 0
    rw [hM hy k hk]
    simp
  have h2 := Submodule.finrank_mono hle
  have h3 : finrank ℤ (M.map (rot : (ι → ℤ × ℤ) ≃ₗ[ℤ] _).toLinearMap) = finrank ℤ M :=
    LinearEquiv.finrank_map_eq rot M
  have h4 : finrank ℤ (supportedOn (A : Set ι)) ≤ 2 * A.card := by
    let g : supportedOn (A : Set ι) →ₗ[ℤ] (A → ℤ × ℤ) :=
      (LinearMap.funLeft ℤ (ℤ × ℤ) (Subtype.val : A → ι)).comp (supportedOn (A : Set ι)).subtype
    have hg : Function.Injective g := by
      rw [injective_iff_map_eq_zero]
      intro x hx
      apply Subtype.ext
      funext k
      by_cases hk : k ∈ A
      · exact congrFun hx ⟨k, hk⟩
      · exact x.2 k (by simpa using hk)
    have := LinearMap.finrank_le_finrank_of_injective hg
    simpa [Module.finrank_pi_fintype, Module.finrank_prod, mul_comm] using this
  omega

private theorem omega_restrict_of_mem_supportedOn (A : Set ι) (inst : DecidablePred (· ∈ A))
    (x b : ι → ℤ × ℤ) (hb : b ∈ supportedOn A) : omega (@restrict ι A inst x) b = omega x b := by
  simp only [omega]
  refine Finset.sum_congr rfl fun k _ => ?_
  by_cases hk : k ∈ A
  · simp [restrict, hk]
  · rw [hb k hk]; simp

private theorem restrict_mem_aux {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) (j : ι)
    (A : Finset ι) (hrk : A.card < finrank ℤ (Nsub L j) + 1)
    (hsupp : ∀ x ∈ Nsub L j, extL j x ∈ supportedOn (A : Set ι))
    (inst : DecidablePred (· ∈ (A : Set ι))) (l : ι → ℤ × ℤ) (hl : l ∈ L) :
    @restrict ι (A : Set ι) inst l ∈ L := by
  by_contra hy
  set y := @restrict ι (A : Set ι) inst l with hydef
  have hN'L : (Nsub L j).map (extL j) ≤ L := by
    rintro _ ⟨x, hx, rfl⟩; exact hx
  have hN'A : (Nsub L j).map (extL j) ≤ supportedOn (A : Set ι) := by
    rintro _ ⟨x, hx, rfl⟩; exact hsupp x hx
  have hyA : y ∈ supportedOn (A : Set ι) := fun k hk => by simp [hydef, restrict, hk]
  have hy0 : y ≠ 0 := by
    intro h; rw [h] at hy; exact hy L.zero_mem
  have hd : (Nsub L j).map (extL j) ⊓ Submodule.span ℤ {y} = ⊥ := by
    rw [eq_bot_iff]
    rintro z ⟨hz, hz'⟩
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hz'
    by_cases hk : k = 0
    · simp [hk]
    · exact absurd (hL.saturated k y hk (hN'L hz)) hy
  have h1 := finrank_sup_of_disjoint _ _ hd
  rw [← (LinearEquiv.toSpanNonzeroSingleton ℤ _ y hy0).finrank_eq, finrank_self] at h1
  have h3 : finrank ℤ (Nsub L j) = finrank ℤ ((Nsub L j).map (extL j)) :=
    (Submodule.equivMapOfInjective (extL j) (extL_injective j) (Nsub L j)).finrank_eq
  have h2 := finrank_le_card_of_isotropic_of_le_supportedOn A
    ((Nsub L j).map (extL j) ⊔ Submodule.span ℤ {y})
    (sup_le hN'A ((Submodule.span_singleton_le_iff_mem _ _).2 hyA)) (by
      intro a' ha' b' hb'
      obtain ⟨a, ha, _, hk, rfl⟩ := Submodule.mem_sup.1 ha'
      obtain ⟨b, hb, _, hm, rfl⟩ := Submodule.mem_sup.1 hb'
      obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hk
      obtain ⟨m, rfl⟩ := Submodule.mem_span_singleton.1 hm
      have e1 : omega y b = 0 := by
        rw [hydef, omega_restrict_of_mem_supportedOn _ _ _ _ (hN'A hb)]
        exact hL.isotropic _ hl _ (hN'L hb)
      have e2 : omega y a = 0 := by
        rw [hydef, omega_restrict_of_mem_supportedOn _ _ _ _ (hN'A ha)]
        exact hL.isotropic _ hl _ (hN'L ha)
      rw [omega_add_left, omega_add_right, omega_add_right, omega_smul_left, omega_smul_right,
        omega_smul_left, omega_smul_right, omega_self, e1, omega_comm a y, e2,
        hL.isotropic a (hN'L ha) b (hN'L hb)]
      simp)
  omega

/-- (F3) On each torus other than `j`, some vector of `N` has a nonzero component. -/
theorem exists_Nsub_apply_ne_zero {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι) (j : ι) (i : {i // i ≠ j}) :
    ∃ x ∈ Nsub L j, x i ≠ 0 := by
  classical
  by_contra! hc
  have hrk := finrank_Nsub_add_two hL hi (by omega) j
  have hAcard : ((Finset.univ.erase j).erase i.1).card + 2 = Fintype.card ι := by
    have h1 : i.1 ∈ Finset.univ.erase j := Finset.mem_erase.2 ⟨i.2, Finset.mem_univ _⟩
    rw [Finset.card_erase_of_mem h1, Finset.card_erase_of_mem (Finset.mem_univ j),
      Finset.card_univ]
    omega
  have hAmem : ∀ k, k ∉ (((Finset.univ.erase j).erase i.1 : Finset ι) : Set ι) →
      k = j ∨ k = i.1 := by
    intro k hk
    by_contra! h
    exact hk (by simp [h.1, h.2])
  obtain ⟨k₀, hk₀⟩ : ((Finset.univ.erase j).erase i.1).Nonempty :=
    Finset.card_pos.1 (by omega)
  have hsupp : ∀ x ∈ Nsub L j,
      extL j x ∈ supportedOn (((Finset.univ.erase j).erase i.1 : Finset ι) : Set ι) := by
    intro x hx k hk
    rw [extL_apply]
    rcases hAmem k hk with h | h
    · rw [h]; exact ext_self j _ _
    · rw [h, ext_of_ne j x 0 i]; exact hc x hx
  refine hi (((Finset.univ.erase j).erase i.1 : Finset ι) : Set ι) ⟨k₀, hk₀⟩ ⟨j, by simp⟩
    ((splitAcross_iff _ _).2 fun l hl => ?_)
  exact restrict_mem_aux hL j _ (by omega) hsupp _ l hl

/-- A vector of `N` on a single torus is zero. -/
theorem eq_zero_of_Nsub_single {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) (z : {i // i ≠ j} → ℤ × ℤ)
    (hz : z ∈ Nsub L j) (i₀ : {i // i ≠ j}) (h : ∀ k, k ≠ i₀ → z k = 0) : z = 0 := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 hn
  have e : ext j z 0 = Pi.single i₀.1 (z i₀) := by
    funext k
    by_cases hkj : k = j
    · rw [hkj, ext_self, Pi.single_eq_of_ne (fun h' => i₀.2 h'.symm)]
    · have h1 : ext j z 0 k = z ⟨k, hkj⟩ := ext_of_ne j z 0 ⟨k, hkj⟩
      rw [h1]
      by_cases hk : (⟨k, hkj⟩ : {i // i ≠ j}) = i₀
      · rw [← hk]; simp
      · rw [h _ hk, Pi.single_eq_of_ne]
        intro h'; exact hk (Subtype.ext h')
  have hmem : Pi.single i₀.1 (z i₀) ∈ L := by rw [← e]; exact hz
  have h0 := hL.eq_zero_of_single_mem hi _ _ hmem
  funext k
  by_cases hk : k = i₀
  · rw [hk]; exact h0
  · exact h k hk

/-- If every vector of `N` has its component on the torus `a` on the line `ℤ v` (rationally), then
`a` is related to `j` in `L`. -/
theorem related_of_Nsub_line {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j a : ι) (haj : a ≠ j) (v : ℤ × ℤ)
    (hv : v ≠ 0) (h : ∀ x ∈ Nsub L j, pr v (x ⟨a, haj⟩) = 0) : Related L a j := by
  obtain ⟨w₁, hw₁, w₂, hw₂, hd⟩ := exists_pr_ne_zero' hL hi hn j
  have key : ∀ l ∈ L, pr (w₁ j) (w₂ j) * pr v (l a) =
      pr (l j) (pr v (w₁ a) • w₂ j - pr v (w₂ a) • w₁ j) := by
    intro l hl
    set l' : ι → ℤ × ℤ :=
      pr (w₁ j) (w₂ j) • l - pr (l j) (w₂ j) • w₁ + pr (l j) (w₁ j) • w₂ with hl'
    have hl'L : l' ∈ L :=
      L.add_mem (L.sub_mem (L.smul_mem _ hl) (L.smul_mem _ hw₁)) (L.smul_mem _ hw₂)
    have hl'j : l' j = 0 := by
      ext
      · simp only [hl', pr, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Prod.fst_add,
          Prod.fst_sub, Prod.smul_fst, smul_eq_mul, Prod.fst_zero]
        ring
      · simp only [hl', pr, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Prod.snd_add,
          Prod.snd_sub, Prod.smul_snd, smul_eq_mul, Prod.snd_zero]
        ring
    have hmem : drop j l' ∈ Nsub L j := by
      have e := ext_drop j l'
      rw [hl'j] at e
      rw [mem_Nsub, e]; exact hl'L
    have e' : pr v (l' a) = 0 := h _ hmem
    simp only [hl', pr, Pi.add_apply, Pi.sub_apply, Pi.smul_apply, Prod.fst_add, Prod.snd_add,
      Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] at e' ⊢
    linear_combination e'
  have hxL : Pi.single a (pr (w₁ j) (w₂ j) • v) +
      Pi.single j (pr v (w₁ a) • w₂ j - pr v (w₂ a) • w₁ j) ∈ L := by
    rw [hL.mem_iff]
    intro y hy
    rw [omega_add_left, omega_single_left, omega_single_left, pr_smul_left, key y hy,
      pr_comm (pr v (w₁ a) • w₂ j - pr v (w₂ a) • w₁ j) (y j)]
    ring
  refine ⟨_, hxL, ?_, ?_⟩
  · intro h0
    have := congrFun h0 a
    rw [Pi.add_apply, Pi.single_eq_same, Pi.single_eq_of_ne haj, add_zero, Pi.zero_apply] at this
    exact (smul_ne_zero hd hv) this
  · intro k hka hkj
    rw [Pi.add_apply, Pi.single_eq_of_ne hka, Pi.single_eq_of_ne hkj, add_zero]

private theorem eq_zero_of_pr_of_inner {v u : ℤ × ℤ} (hv : v ≠ 0) (h1 : pr v u = 0)
    (h2 : v.1 * u.1 + v.2 * u.2 = 0) : u = 0 := by
  have hq : v.1 ^ 2 + v.2 ^ 2 ≠ 0 := by
    intro h
    apply hv
    have a1 : v.1 ^ 2 = 0 := by linarith [sq_nonneg v.1, sq_nonneg v.2]
    have a2 : v.2 ^ 2 = 0 := by linarith [sq_nonneg v.1, sq_nonneg v.2]
    ext
    · simpa using a1
    · simpa using a2
  simp only [pr] at h1
  have e1 : (v.1 ^ 2 + v.2 ^ 2) * u.1 = 0 := by linear_combination v.1 * h2 - v.2 * h1
  have e2 : (v.1 ^ 2 + v.2 ^ 2) * u.2 = 0 := by linear_combination v.2 * h2 + v.1 * h1
  ext
  · simpa using (mul_eq_zero.1 e1).resolve_left hq
  · simpa using (mul_eq_zero.1 e2).resolve_left hq

/-- If on every torus `i ≠ j` the components of the vectors of `N` lie on one line, then any two
tori other than `j` are related in `L`. -/
theorem related_of_Nsub_lines {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) (v : {i // i ≠ j} → ℤ × ℤ)
    (hv : ∀ i, v i ≠ 0) (h : ∀ i, ∀ x ∈ Nsub L j, pr (v i) (x i) = 0) (a i : {i // i ≠ j})
    (hai : a ≠ i) : Related L a.1 i.1 := by
  classical
  have hrk := finrank_Nsub_add_two hL hi hn j
  let φ : Nsub L j →ₗ[ℤ] ({k : {i // i ≠ j} // k ≠ a ∧ k ≠ i} → ℤ) :=
    { toFun := fun x k => (v k.1).1 * (x.1 k.1).1 + (v k.1).2 * (x.1 k.1).2
      map_add' := fun x y => by
        funext k
        simp only [Submodule.coe_add, Pi.add_apply, Prod.fst_add, Prod.snd_add]
        ring
      map_smul' := fun c x => by
        funext k
        simp only [Submodule.coe_smul, Pi.smul_apply, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
          RingHom.id_apply]
        ring }
  have hrn := LinearMap.finrank_range_add_finrank_ker φ
  have hK : Fintype.card {k : {i // i ≠ j} // k ≠ a ∧ k ≠ i} + 3 = Fintype.card ι := by
    have h1 : Fintype.card {k : {i // i ≠ j} // k ≠ a ∧ k ≠ i} =
        ((Finset.univ.erase a).erase i).card := by
      rw [Fintype.card_subtype]
      congr 1
      ext k
      simp only [Finset.mem_filter, Finset.mem_erase, Finset.mem_univ, true_and, and_true]
      tauto
    have h2 : i ∈ Finset.univ.erase a := Finset.mem_erase.2 ⟨Ne.symm hai, Finset.mem_univ _⟩
    rw [h1, Finset.card_erase_of_mem h2, Finset.card_erase_of_mem (Finset.mem_univ a),
      Finset.card_univ]
    have := card_subtype_ne j
    have := Finset.card_pos.2 ⟨i, h2⟩
    rw [Finset.card_erase_of_mem (Finset.mem_univ a), Finset.card_univ] at this
    omega
  have hr : finrank ℤ (LinearMap.range φ) ≤
      Fintype.card {k : {i // i ≠ j} // k ≠ a ∧ k ≠ i} := by
    have := Submodule.finrank_le (LinearMap.range φ)
    rwa [Module.finrank_fintype_fun_eq_card] at this
  have hker : LinearMap.ker φ ≠ ⊥ := by
    intro hb
    rw [hb, finrank_bot] at hrn
    omega
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hker
  have hφ : ∀ k : {k : {i // i ≠ j} // k ≠ a ∧ k ≠ i},
      (v k.1).1 * (x.1 k.1).1 + (v k.1).2 * (x.1 k.1).2 = 0 :=
    fun k => congrFun (LinearMap.mem_ker.1 hx) k
  have hz : ∀ k, k ≠ a → k ≠ i → x.1 k = 0 := fun k h1 h2 =>
    eq_zero_of_pr_of_inner (hv k) (h k x.1 x.2) (hφ ⟨k, h1, h2⟩)
  refine ⟨ext j x.1 0, x.2, ?_, ?_⟩
  · intro h0
    apply hx0
    apply Subtype.ext
    have := congrArg (drop j) h0
    rw [drop_ext] at this
    exact this
  · intro k hka hki
    by_cases hkj : k = j
    · rw [hkj]; exact ext_self j _ _
    · rw [show ext j x.1 0 k = x.1 ⟨k, hkj⟩ from ext_of_ne j x.1 0 ⟨k, hkj⟩]
      exact hz _ (fun h => hka (congrArg Subtype.val h)) (fun h => hki (congrArg Subtype.val h))

end Lattice

/-! ### The columns of a basis matrix -/

section Columns

/-- The column `c` of the basis matrix, over `ℚ`. -/
def colQ {κ ρ : Type*} (β : ρ → κ → ℤ × ℤ) (c : κ × Bool) : ρ → ℚ :=
  fun r => (coordL c (β r) : ℚ)

private theorem exists_int_multiple {ρ : Type*} [Fintype ρ] [DecidableEq ρ] (cq : ρ → ℚ) :
    ∃ (D : ℤ) (m : ρ → ℤ), D ≠ 0 ∧ ∀ r, (m r : ℚ) = D * cq r := by
  refine ⟨∏ s, ((cq s).den : ℤ),
    fun r => (cq r).num * ∏ s ∈ Finset.univ.erase r, ((cq s).den : ℤ), ?_, fun r => ?_⟩
  · exact Finset.prod_ne_zero_iff.2 fun s _ => by exact_mod_cast (cq s).den_ne_zero
  · have e := Finset.mul_prod_erase Finset.univ (fun s => ((cq s).den : ℤ)) (Finset.mem_univ r)
    have e' := congrArg (Int.cast : ℤ → ℚ) e
    push_cast at e'
    have hden : ((cq r).den : ℚ) ≠ 0 := by exact_mod_cast (cq r).den_ne_zero
    have hq : ((cq r).num : ℚ) = cq r * (cq r).den := (div_eq_iff hden).1 (Rat.num_div_den (cq r))
    push_cast
    linear_combination (∏ s ∈ Finset.univ.erase r, ((cq s).den : ℚ)) * hq + cq r * e'

/-- If the columns in `C` lie in a proper subspace, some nonzero vector of the lattice has zero
coordinates in `C`. -/
theorem exists_ne_zero_coordL_eq_zero {κ ρ : Type*} [Fintype ρ] [DecidableEq ρ]
    {M : Submodule ℤ (κ → ℤ × ℤ)} (b : Basis ρ ℤ M) (W : Submodule ℚ (ρ → ℚ)) (hW : W ≠ ⊤)
    (C : Set (κ × Bool)) (hC : ∀ c ∈ C, colQ (fun r => (b r : κ → ℤ × ℤ)) c ∈ W) :
    ∃ z ∈ M, z ≠ 0 ∧ ∀ c ∈ C, coordL c z = 0 := by
  obtain ⟨f, hf0, hWf⟩ := W.exists_le_ker_of_lt_top (lt_top_iff_ne_top.2 hW)
  obtain ⟨cq, hf⟩ : ∃ cq : ρ → ℚ, ∀ v : ρ → ℚ, f v = ∑ r, v r * cq r :=
    ⟨fun r => f (fun s => if r = s then 1 else 0), fun v => by
      rw [LinearMap.pi_apply_eq_sum_univ f v]; rfl⟩
  obtain ⟨r₀, hr₀⟩ : ∃ r, cq r ≠ 0 := by
    by_contra! h
    exact hf0 (LinearMap.ext fun v => by rw [hf]; simp [h])
  obtain ⟨D, m, hD, hm⟩ := exists_int_multiple cq
  have hm0 : m r₀ ≠ 0 := by
    intro h0
    have := hm r₀
    rw [h0, Int.cast_zero] at this
    have hD' : (D : ℚ) ≠ 0 := by exact_mod_cast hD
    exact (mul_ne_zero hD' hr₀) this.symm
  refine ⟨((∑ r, m r • b r : M) : κ → ℤ × ℤ), Submodule.coe_mem _, ?_, ?_⟩
  · intro hz
    have hz' : ∑ r, m r • b r = 0 := Subtype.ext hz
    exact hm0 (Fintype.linearIndependent_iff.1 b.linearIndependent m hz' r₀)
  · intro c hc
    have h1 : coordL c (M.subtype (∑ r, m r • b r)) =
        ∑ r, m r * coordL c (b r : κ → ℤ × ℤ) := by
      simp only [map_sum, map_smul, smul_eq_mul, Submodule.subtype_apply]
    have h2 := hWf (hC c hc)
    rw [LinearMap.mem_ker, hf] at h2
    have h3 : ((∑ r, m r * coordL c (b r : κ → ℤ × ℤ) : ℤ) : ℚ) = 0 := by
      push_cast
      simp_rw [hm]
      have : ∑ r, (D : ℚ) * cq r * (coordL c (b r : κ → ℤ × ℤ) : ℚ) =
          D * ∑ r, colQ (fun r => (b r : κ → ℤ × ℤ)) c r * cq r := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun r _ => ?_
        simp only [colQ]
        ring
      rw [this, h2, mul_zero]
    change coordL c (M.subtype (∑ r, m r • b r)) = 0
    rw [h1]
    exact_mod_cast h3

end Columns

/-! ### The lemma -/

section Main

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem bool_third (t s s' : Bool) (h1 : t ≠ s) (h2 : s ≠ s') : t = s' := by
  cases t <;> cases s <;> cases s' <;> simp_all

/-- For any basis of `N`: the Gram determinant is at least `2 n - 4`, or on every torus `i ≠ j`
the components of the vectors of `N` lie on one of the two lines `ℤ e_i`, `ℤ f_i`. -/
theorem two_mul_sub_le_gram_or_lines {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι) (j : ι) {ρ : Type*} [Fintype ρ]
    [DecidableEq ρ] (b : Basis ρ ℤ (Nsub L j)) :
    2 * (Fintype.card ι : ℤ) - 4 ≤ (gramG fun r => (b r : {i // i ≠ j} → ℤ × ℤ)).det ∨
      ∀ i : {i // i ≠ j}, ∃ v : ℤ × ℤ, v ≠ 0 ∧ ∀ x ∈ Nsub L j, pr v (x i) = 0 := by
  classical
  have hrk := finrank_Nsub_add_two hL hi (by omega) j
  rw [Module.finrank_eq_card_basis b] at hrk
  set β : ρ → {i // i ≠ j} → ℤ × ℤ := fun r => (b r : {i // i ≠ j} → ℤ × ℤ) with hβ
  set w : {i // i ≠ j} × Bool → ρ → ℚ := colQ β with hw
  have hall : ∀ z : {i // i ≠ j} → ℤ × ℤ, (∀ c, coordL c z = 0) → z = 0 := by
    intro z hz
    funext i
    ext
    · simpa using hz (i, true)
    · simpa using hz (i, false)
  -- a base
  obtain ⟨B₀, hB₀⟩ : ∃ B₀, IsB w (Fintype.card ρ) B₀ := by
    obtain ⟨A, hA, hmax⟩ := Finset.exists_max_image
      (Finset.univ.filter fun A : Finset ({i // i ≠ j} × Bool) =>
        LinearIndepOn ℚ w (A : Set ({i // i ≠ j} × Bool))) Finset.card ⟨∅, by simp⟩
    have hA : LinearIndepOn ℚ w (A : Set ({i // i ≠ j} × Bool)) := (Finset.mem_filter.1 hA).2
    have hspan : ∀ e, w e ∈ Submodule.span ℚ (w '' (A : Set ({i // i ≠ j} × Bool))) := by
      intro e
      by_cases he : e ∈ A
      · exact Submodule.subset_span ⟨e, he, rfl⟩
      · by_contra hne
        have hins : LinearIndepOn ℚ w ((insert e A : Finset _) : Set ({i // i ≠ j} × Bool)) := by
          rw [Finset.coe_insert, linearIndepOn_insert (by exact_mod_cast he)]
          exact ⟨hA, hne⟩
        have := hmax (insert e A) (Finset.mem_filter.2 ⟨Finset.mem_univ _, hins⟩)
        rw [Finset.card_insert_of_notMem he] at this
        omega
    have htop : Submodule.span ℚ (w '' (A : Set ({i // i ≠ j} × Bool))) = ⊤ := by
      by_contra hne
      obtain ⟨z, hz, hz0, hzc⟩ :=
        exists_ne_zero_coordL_eq_zero b _ hne Set.univ (fun c _ => hspan c)
      exact hz0 (hall z fun c => hzc c (Set.mem_univ c))
    refine ⟨A, ?_, hA⟩
    have := finrank_span_of_indep hA
    rw [htop, finrank_top, Module.finrank_fintype_fun_eq_card] at this
    exact this.symm
  -- no coloops
  have hco : ∀ x ∈ B₀, ∃ y, Swap w (Fintype.card ρ) B₀ x y := by
    intro x hx
    by_contra! hns
    have hWne : Submodule.span ℚ (w '' ((B₀.erase x : Finset _) : Set ({i // i ≠ j} × Bool))) ≠
        ⊤ := by
      intro htop
      have := finrank_span_of_indep (A := B₀.erase x)
        (hB₀.2.mono (by exact_mod_cast Finset.erase_subset x B₀))
      rw [htop, finrank_top, Module.finrank_fintype_fun_eq_card, Finset.card_erase_of_mem hx,
        hB₀.1] at this
      have := Finset.card_pos.2 ⟨x, hx⟩
      have := hB₀.1
      omega
    obtain ⟨z, hz, hz0, hzc⟩ := exists_ne_zero_coordL_eq_zero b _ hWne {c | c ≠ x} (by
      intro c hc
      by_cases hcB : c ∈ B₀
      · exact Submodule.subset_span ⟨c, by exact_mod_cast Finset.mem_erase.2 ⟨hc, hcB⟩, rfl⟩
      · exact not_swap_span hB₀ hx hcB (hns c))
    apply hz0
    refine eq_zero_of_Nsub_single hL hi (by omega) j z hz x.1 fun k hk => ?_
    ext
    · simpa using hzc (k, true) (fun h => hk (congrArg Prod.fst h))
    · simpa using hzc (k, false) (fun h => hk (congrArg Prod.fst h))
  rcases two_mul_le_card_bases_or hB₀ hco with hbig | ⟨S, hScard, hSz⟩
  · left
    have hCB := card_le_det_mul_transpose (rMat β)
      (basesIn w (Fintype.card ρ) B₀ Finset.univ) (by
        intro A hA
        obtain ⟨⟨hAc, hAi⟩, -⟩ := mem_basesIn.1 hA
        have e : ρ ≃ A := Fintype.equivOfCardEq (by simp [hAc])
        refine ⟨fun r => e r, Subtype.val_injective.comp e.injective, ?_, ?_⟩
        · ext s
          simp only [Finset.mem_image, Finset.mem_univ, true_and]
          exact ⟨fun ⟨r, hr⟩ => hr ▸ (e r).2, fun hs => ⟨e.symm ⟨s, hs⟩, by simp⟩⟩
        · let W : Matrix ρ ρ ℚ := of fun r k => w (e k) r
          have hW : IsUnit W.det := by
            rw [← Matrix.isUnit_iff_isUnit_det, ← linearIndependent_col_iff_isUnit]
            exact LinearIndependent.comp hAi e e.injective
          have hRW : ((rMat β).submatrix id fun r => ((e r : A) : {i // i ≠ j} × Bool)).map
              (Int.castRingHom ℚ) = W := by
            ext r k
            simp [W, hw, colQ, rMat]
          intro h0
          have h1 := congrArg Matrix.det hRW
          rw [← RingHom.mapMatrix_apply, ← RingHom.map_det, h0, map_zero] at h1
          exact hW.ne_zero h1.symm)
    rw [← gramG_eq_rMat] at hCB
    have h2 : (2 * Fintype.card ρ : ℤ) ≤
        ((basesIn w (Fintype.card ρ) B₀ Finset.univ).card : ℤ) := by exact_mod_cast hbig
    have h3 : (Fintype.card ρ : ℤ) + 2 = Fintype.card ι := by exact_mod_cast hrk
    linarith
  · right
    have hzero : ∀ e ∉ S, ∀ x ∈ Nsub L j, coordL e x = 0 := by
      intro e he x hx
      have h0 : ∀ r, coordL e (β r) = 0 := fun r => by
        have := congrFun (hSz e he) r
        simpa [hw, colQ] using this
      have hlin : (coordL e).comp (Nsub L j).subtype = 0 := b.ext fun r => h0 r
      exact congrArg (fun f : Nsub L j →ₗ[ℤ] ℤ => f ⟨x, hx⟩) hlin
    have hinj : Set.InjOn Prod.fst ((Sᶜ : Finset ({i // i ≠ j} × Bool)) :
        Set ({i // i ≠ j} × Bool)) := by
      rintro ⟨i, s⟩ he ⟨i', s'⟩ he' hfst
      by_contra hne
      have he : (i, s) ∉ S := by simpa using he
      have he' : (i', s') ∉ S := by simpa using he'
      have hfst : i = i' := hfst
      subst hfst
      have hss : s ≠ s' := fun h => hne (by rw [h])
      obtain ⟨x, hx, hxi⟩ := exists_Nsub_apply_ne_zero hL hi hn j i
      have h1 := hzero _ he x hx
      have h2 := hzero _ he' x hx
      have key : ∀ t, coordL (i, t) x = 0 := by
        intro t
        by_cases ht : t = s
        · rw [ht]; exact h1
        · rw [bool_third t s s' ht hss]; exact h2
      apply hxi
      ext
      · simpa using key true
      · simpa using key false
    have hcardS : (Sᶜ).card = Fintype.card {i // i ≠ j} := by
      rw [Finset.card_compl, hScard, Fintype.card_prod, Fintype.card_bool]
      have := card_subtype_ne j
      omega
    have himg : (Sᶜ).image Prod.fst = Finset.univ := by
      apply Finset.eq_univ_of_card
      rw [Finset.card_image_of_injOn hinj, hcardS]
    intro i
    have hi' : i ∈ (Sᶜ).image Prod.fst := by rw [himg]; exact Finset.mem_univ i
    obtain ⟨⟨i', s⟩, he, hii⟩ := Finset.mem_image.1 hi'
    have hii : i' = i := hii
    subst hii
    have he : (i', s) ∉ S := by simpa using he
    cases s
    · refine ⟨(1, 0), by simp, fun x hx => ?_⟩
      have := hzero _ he x hx
      rw [coordL_false] at this
      simp [pr, this]
    · refine ⟨(0, 1), by simp, fun x hx => ?_⟩
      have := hzero _ he x hx
      rw [coordL_true] at this
      simp [pr, this]

/-- **Lemma `n5l4`.**  Either `covol(N)² ≥ 2 n - 4`, or one torus is related in `L` to all the
others. -/
theorem covolSq_Nsub_ge_or_hub {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι) (j : ι) :
    2 * (Fintype.card ι : ℤ) - 4 ≤ covolSq (Nsub L j) ∨ ∃ o, ∀ k, k ≠ o → Related L o k := by
  classical
  rw [covolSq_eq (Module.Free.chooseBasis ℤ (Nsub L j))]
  rcases two_mul_sub_le_gram_or_lines hL hi hn j (Module.Free.chooseBasis ℤ (Nsub L j)) with h | h
  · exact Or.inl h
  · right
    choose v hv hvN using h
    obtain ⟨a⟩ : Nonempty {i // i ≠ j} := by
      rw [← Fintype.card_pos_iff]
      have := card_subtype_ne j
      omega
    refine ⟨a.1, fun k hk => ?_⟩
    by_cases hkj : k = j
    · rw [hkj]
      exact related_of_Nsub_line hL hi (by omega) j a.1 a.2 (v a) (hv a) (hvN a)
    · exact related_of_Nsub_lines hL hi (by omega) j v hv hvN a ⟨k, hkj⟩
        (fun h => hk (congrArg Subtype.val h).symm)

end Main

end NarainLattice
