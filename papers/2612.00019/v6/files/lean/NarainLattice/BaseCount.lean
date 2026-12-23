import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic

/-!
# A connected component of the exchange graph has many bases

Let `w : E → V` be finitely many vectors and `B₀` a base.  Join `x ∈ B₀` to `y ∉ B₀` if
`B₀ - x + y` is a base.  `exists_closed_count`: every element lies in a set `S` closed under this
relation such that the bases agreeing with `B₀` outside `S` number at least
`|S ∩ B₀| · |S \ B₀| + 1`.  This is the bound `b(M) ≥ r r* + 1` of the paper for the components of
`M`; growing `S` one element at a time replaces Tutte's theorem on deletion and contraction.
-/

open Finset

namespace NarainLattice

variable {V E : Type*} [AddCommGroup V] [Module ℚ V] [DecidableEq E]

/-- `A` indexes `n` linearly independent vectors. -/
def IsB (w : E → V) (n : ℕ) (A : Finset E) : Prop := A.card = n ∧ LinearIndepOn ℚ w (A : Set E)

variable {w : E → V} {n : ℕ}

theorem finrank_span_of_indep {A : Finset E} (h : LinearIndepOn ℚ w (A : Set E)) :
    Module.finrank ℚ (Submodule.span ℚ (w '' (A : Set E))) = A.card := by
  have := finrank_span_eq_card h
  rw [← Set.image_eq_range] at this
  simpa using this

theorem isB_insert_erase {A : Finset E} (hA : IsB w n A) {a b : E} (ha : a ∈ A) (hb : b ∉ A) :
    IsB w n (insert b (A.erase a)) ↔ w b ∉ Submodule.span ℚ (w '' (A.erase a : Set E)) := by
  have hb' : b ∉ A.erase a := fun h => hb (Finset.mem_of_mem_erase h)
  have hc : (insert b (A.erase a)).card = n := by
    rw [Finset.card_insert_of_notMem hb', Finset.card_erase_of_mem ha, hA.1]
    have := Finset.card_pos.2 ⟨a, ha⟩
    have := hA.1
    omega
  rw [IsB, Finset.coe_insert, linearIndepOn_insert (by exact_mod_cast hb')]
  constructor
  · exact fun h => h.2.2
  · exact fun h => ⟨hc, hA.2.mono (by exact_mod_cast Finset.erase_subset _ _), h⟩

/-- Exchange: replace a given `a ∈ A \ B` by some element of `B \ A`. -/
theorem IsB.exchange {A B : Finset E} (hA : IsB w n A) (hB : IsB w n B) {a : E} (ha : a ∈ A)
    (haB : a ∉ B) : ∃ b ∈ B, b ∉ A ∧ IsB w n (insert b (A.erase a)) := by
  by_contra! hc
  have hsub : Submodule.span ℚ (w '' (B : Set E)) ≤
      Submodule.span ℚ (w '' (A.erase a : Set E)) := by
    rw [Submodule.span_le]
    rintro _ ⟨b, hb, rfl⟩
    have hb : b ∈ B := hb
    by_cases hbA : b ∈ A
    · refine Submodule.subset_span ⟨b, ?_, rfl⟩
      have : b ≠ a := by rintro rfl; exact haB hb
      exact_mod_cast Finset.mem_erase.2 ⟨this, hbA⟩
    · have := hc b hb hbA
      rw [isB_insert_erase hA ha hbA, not_not] at this
      exact this
  have : FiniteDimensional ℚ (Submodule.span ℚ (w '' (A.erase a : Set E))) :=
    FiniteDimensional.span_of_finite ℚ ((A.erase a).finite_toSet.image w)
  have h1 := Submodule.finrank_mono hsub
  rw [finrank_span_of_indep hB.2, finrank_span_of_indep
    (hA.2.mono (by exact_mod_cast Finset.erase_subset _ _)), Finset.card_erase_of_mem ha, hA.1,
    hB.1] at h1
  have := Finset.card_pos.2 ⟨a, ha⟩
  have := hA.1
  omega

/-- Dual exchange: insert a given `y ∈ B \ A` for some element of `A \ B`. -/
theorem IsB.coexchange {A B : Finset E} (hA : IsB w n A) (hB : IsB w n B) {y : E} (hy : y ∈ B)
    (hyA : y ∉ A) : ∃ z ∈ A, z ∉ B ∧ IsB w n (insert y (A.erase z)) := by
  by_contra! hc
  have hc' : ∀ z ∈ A, z ∉ B → w y ∈ Submodule.span ℚ (w '' (A.erase z : Set E)) := by
    intro z hz hzB
    have := hc z hz hzB
    rwa [isB_insert_erase hA hz hyA, not_not] at this
  -- `A \ B` is not empty
  obtain ⟨z₀, hz₀, hz₀B⟩ : ∃ z ∈ A, z ∉ B := by
    by_contra! h
    have : A = B := Finset.eq_of_subset_of_card_le h (by rw [hA.1, hB.1])
    exact hyA (this ▸ hy)
  -- coefficients of `w y` in the base `A`
  have hcoef : ∀ z ∈ A, z ∉ B → ∃ c : E → ℚ, c z = 0 ∧ ∑ i ∈ A, c i • w i = w y := by
    intro z hz hzB
    obtain ⟨c, hc⟩ := (Submodule.mem_span_image_finset_iff_exists_fun' ℚ).1 (hc' z hz hzB)
    refine ⟨fun i => if i = z then 0 else c i, by simp, ?_⟩
    rw [← hc, ← Finset.add_sum_erase _ _ hz]
    simp only [ite_true, zero_smul, zero_add]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [if_neg (Finset.ne_of_mem_erase hi)]
  obtain ⟨c, -, hcs⟩ := hcoef z₀ hz₀ hz₀B
  have hzero : ∀ z ∈ A, z ∉ B → c z = 0 := by
    intro z hz hzB
    obtain ⟨d, hd, hds⟩ := hcoef z hz hzB
    have h0 : ∑ i ∈ A, (c i - d i) • w i = 0 := by
      simp only [sub_smul, Finset.sum_sub_distrib, hcs, hds, sub_self]
    have := (linearIndepOn_finset_iff.1 hA.2) (fun i => c i - d i) h0 z hz
    linarith
  -- so `w y` lies in the span of `B - y`
  have hmem : w y ∈ Submodule.span ℚ (w '' (B.erase y : Set E)) := by
    rw [← hcs]
    refine Submodule.sum_mem _ fun i hi => ?_
    by_cases hiB : i ∈ B
    · refine Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, ?_, rfl⟩)
      have : i ≠ y := by rintro rfl; exact hyA hi
      exact_mod_cast Finset.mem_erase.2 ⟨this, hiB⟩
    · rw [hzero i hi hiB, zero_smul]; exact Submodule.zero_mem _
  have hB' : LinearIndepOn ℚ w (insert y (B.erase y : Finset E) : Set E) := by
    have := hB.2
    rwa [← Finset.insert_erase hy, Finset.coe_insert] at this
  exact ((linearIndepOn_insert (by simp)).1 hB').2 hmem

/-! ### Growing a component -/

/-- `x ∈ B₀` and `y ∉ B₀` are joined if `B₀ - x + y` is a base. -/
def Swap (w : E → V) (n : ℕ) (B₀ : Finset E) (x y : E) : Prop :=
  x ∈ B₀ ∧ y ∉ B₀ ∧ IsB w n (insert y (B₀.erase x))

/-- The exchange graph. -/
def Joined (w : E → V) (n : ℕ) (B₀ : Finset E) (x y : E) : Prop :=
  Swap w n B₀ x y ∨ Swap w n B₀ y x

theorem Joined.symm {B₀ : Finset E} {x y : E} (h : Joined w n B₀ x y) : Joined w n B₀ y x :=
  Or.symm h

variable [Fintype E]

open Classical in
/-- The bases which agree with `B₀` outside `S`. -/
noncomputable def basesIn (w : E → V) (n : ℕ) (B₀ S : Finset E) : Finset (Finset E) :=
  Finset.univ.filter fun A => IsB w n A ∧ ∀ c ∉ S, (c ∈ A ↔ c ∈ B₀)

theorem mem_basesIn {B₀ S A : Finset E} :
    A ∈ basesIn w n B₀ S ↔ IsB w n A ∧ ∀ c ∉ S, (c ∈ A ↔ c ∈ B₀) := by
  simp [basesIn]

/-- Adding a vertex `v ∉ B₀` joined to `x ∈ S`: at least `|S ∩ B₀|` new bases contain `v`. -/
theorem card_new_of_notMem {B₀ S : Finset E} {v x : E} (hxS : x ∈ S)
    (hxv : Swap w n B₀ x v)
    (hnb : ∀ y ∈ S, y ∈ B₀ → y ≠ x → ∃ z ∈ S, Swap w n B₀ y z) :
    (S ∩ B₀).card ≤ ((basesIn w n B₀ (insert v S)).filter (v ∈ ·)).card := by
  obtain ⟨hx, hv, hB₁⟩ := hxv
  set B₁ := insert v (B₀.erase x) with hB₁def
  have H : ∀ y, ∃ C : Finset E, y ∈ S ∩ B₀ →
      C ∈ (basesIn w n B₀ (insert v S)).filter (v ∈ ·) ∧
      (y ≠ x → y ∉ C) ∧ (∀ y' ∈ B₀, y' ≠ x → y' ≠ y → y' ∈ C) := by
    intro y
    by_cases hyx : y = x
    · refine ⟨B₁, fun hy => ⟨?_, fun h => absurd hyx h, fun y' h1 h2 _ => ?_⟩⟩
      · rw [Finset.mem_filter, mem_basesIn]
        refine ⟨⟨hB₁, fun c hc => ?_⟩, Finset.mem_insert_self _ _⟩
        rw [Finset.mem_insert, not_or] at hc
        have : c ≠ x := by rintro rfl; exact hc.2 hxS
        simp [hB₁def, hc.1, this]
      · simp [hB₁def, h1, h2]
    · by_cases hy : y ∈ S ∩ B₀
      swap
      · exact ⟨∅, fun h => absurd h hy⟩
      rw [Finset.mem_inter] at hy
      obtain ⟨u, huS, -, hu, hB₂⟩ := hnb y hy.1 hy.2 hyx
      have hyv : y ≠ v := by rintro rfl; exact hv hy.2
      have hyu : y ≠ u := by rintro rfl; exact hu hy.2
      have hy1 : y ∈ B₁ := by simp [hB₁def, hyx, hy.2]
      obtain ⟨z, hz2, hz1, hC⟩ := hB₁.exchange hB₂ hy1 (by simp [hyu])
      have hzS : z ∈ insert v S := by
        rcases Finset.mem_insert.1 hz2 with h | h
        · rw [h]; exact Finset.mem_insert_of_mem huS
        · have : z = x := by
            by_contra hzx
            exact hz1 (by simp [hB₁def, hzx, Finset.mem_of_mem_erase h])
          rw [this]; exact Finset.mem_insert_of_mem hxS
      have hyz : y ≠ z := by rintro rfl; exact hz1 hy1
      refine ⟨insert z (B₁.erase y), fun _ => ⟨?_, fun _ => by simp [hyz], fun y' h1 h2 h3 => ?_⟩⟩
      · rw [Finset.mem_filter, mem_basesIn]
        refine ⟨⟨hC, fun c hc => ?_⟩, by simp [hB₁def, hyv.symm]⟩
        have c1 : c ≠ z := by rintro rfl; exact hc hzS
        rw [Finset.mem_insert, not_or] at hc
        have c2 : c ≠ x := by rintro rfl; exact hc.2 hxS
        have c3 : c ≠ y := by rintro rfl; exact hc.2 hy.1
        simp [hB₁def, c1, c2, c3, hc.1]
      · simp [hB₁def, h1, h2, h3]
  choose C hC using H
  refine Finset.card_le_card_of_injOn C (fun y hy => (hC y hy).1) ?_
  intro y hy y' hy' h
  by_contra hne
  have h1 := hC y hy
  have h2 := hC y' hy'
  by_cases hyx : y = x
  · have hy'x : y' ≠ x := fun e => hne (hyx.trans e.symm)
    exact h2.2.1 hy'x (h ▸ h1.2.2 y' (Finset.mem_inter.1 hy').2 hy'x (Ne.symm hne))
  · exact h1.2.1 hyx (h ▸ h2.2.2 y (Finset.mem_inter.1 hy).2 hyx hne)

/-- Adding a vertex `v ∈ B₀` joined to `x ∈ S`: at least `|S \ B₀|` new bases avoid `v`. -/
theorem card_new_of_mem {B₀ S : Finset E} {v x : E} (hxS : x ∈ S)
    (hvx : Swap w n B₀ v x)
    (hnb : ∀ y ∈ S, y ∉ B₀ → y ≠ x → ∃ z ∈ S, Swap w n B₀ z y) :
    (S \ B₀).card ≤ ((basesIn w n B₀ (insert v S)).filter (v ∉ ·)).card := by
  obtain ⟨hv, hx, hB₁⟩ := hvx
  have hvx : v ≠ x := by rintro rfl; exact hx hv
  set B₁ := insert x (B₀.erase v) with hB₁def
  have H : ∀ y, ∃ C : Finset E, y ∈ S \ B₀ →
      C ∈ (basesIn w n B₀ (insert v S)).filter (v ∉ ·) ∧
      (y ≠ x → y ∈ C) ∧ (∀ y' ∉ B₀, y' ≠ x → y' ≠ y → y' ∉ C) := by
    intro y
    by_cases hyx : y = x
    · refine ⟨B₁, fun hy => ⟨?_, fun h => absurd hyx h, fun y' h1 h2 _ => ?_⟩⟩
      · rw [Finset.mem_filter, mem_basesIn]
        refine ⟨⟨hB₁, fun c hc => ?_⟩, by simp [hB₁def, hvx]⟩
        rw [Finset.mem_insert, not_or] at hc
        have : c ≠ x := by rintro rfl; exact hc.2 hxS
        simp [hB₁def, hc.1, this]
      · simp [hB₁def, h1, h2]
    · by_cases hy : y ∈ S \ B₀
      swap
      · exact ⟨∅, fun h => absurd h hy⟩
      rw [Finset.mem_sdiff] at hy
      obtain ⟨u, huS, hu, -, hB₂⟩ := hnb y hy.1 hy.2 hyx
      have hyv : y ≠ v := by rintro rfl; exact hy.2 hv
      have hy1 : y ∉ B₁ := by simp [hB₁def, hyx, hy.2]
      obtain ⟨z, hz1, hz2, hC⟩ := hB₁.coexchange hB₂ (Finset.mem_insert_self _ _) hy1
      have hzS : z ∈ insert v S := by
        rcases Finset.mem_insert.1 hz1 with h | h
        · rw [h]; exact Finset.mem_insert_of_mem hxS
        · have : z = u := by
            by_contra hzu
            exact hz2 (Finset.mem_insert_of_mem
              (Finset.mem_erase.2 ⟨hzu, Finset.mem_of_mem_erase h⟩))
          rw [this]; exact Finset.mem_insert_of_mem huS
      refine ⟨insert y (B₁.erase z), fun _ => ⟨?_, fun _ => by simp, fun y' h1 h2 h3 => ?_⟩⟩
      · rw [Finset.mem_filter, mem_basesIn]
        refine ⟨⟨hC, fun c hc => ?_⟩, by simp [hB₁def, hyv.symm, hvx]⟩
        have c1 : c ≠ z := by rintro rfl; exact hc hzS
        rw [Finset.mem_insert, not_or] at hc
        have c2 : c ≠ x := by rintro rfl; exact hc.2 hxS
        have c3 : c ≠ y := by rintro rfl; exact hc.2 hy.1
        simp [hB₁def, c1, c2, c3, hc.1]
      · simp [hB₁def, h1, h2, h3]
  choose C hC using H
  refine Finset.card_le_card_of_injOn C (fun y hy => (hC y hy).1) ?_
  intro y hy y' hy' h
  by_contra hne
  have h1 := hC y hy
  have h2 := hC y' hy'
  by_cases hyx : y = x
  · have hy'x : y' ≠ x := fun e => hne (hyx.trans e.symm)
    exact h1.2.2 y' (Finset.mem_sdiff.1 hy').2 hy'x (Ne.symm hne) (h ▸ h2.2.1 hy'x)
  · exact h2.2.2 y (Finset.mem_sdiff.1 hy).2 hyx hne (h ▸ h1.2.1 hyx)

/-- The invariant of the growing set `S`, started from `S₀`; `δ` is the excess of the count. -/
structure Good (w : E → V) (n : ℕ) (B₀ : Finset E) (o : E) (δ : ℕ) (S₀ S : Finset E) : Prop where
  mem : o ∈ S
  sub : S₀ ⊆ S
  min : ∀ T : Finset E, (∀ x ∈ T, ∀ y, Joined w n B₀ x y → y ∈ T) → S₀ ⊆ T → S ⊆ T
  nb : ∀ y ∈ S, S ≠ {o} → ∃ z ∈ S, Joined w n B₀ y z
  count : (S ∩ B₀).card * (S \ B₀).card + 1 + δ ≤ (basesIn w n B₀ S).card

theorem good_singleton {B₀ : Finset E} (hB₀ : IsB w n B₀) (o : E) : Good w n B₀ o 0 {o} {o} := by
  refine ⟨Finset.mem_singleton_self o, subset_rfl, fun _ _ h => h, fun y _ h => absurd rfl h, ?_⟩
  have h1 : B₀ ∈ basesIn w n B₀ {o} := mem_basesIn.2 ⟨hB₀, fun _ _ => Iff.rfl⟩
  have h2 : 1 ≤ (basesIn w n B₀ {o}).card := Finset.card_pos.2 ⟨_, h1⟩
  by_cases ho : o ∈ B₀
  · have : ({o} : Finset E) \ B₀ = ∅ := by simpa using ho
    rw [this]; simpa using h2
  · have : ({o} : Finset E) ∩ B₀ = ∅ := Finset.singleton_inter_of_notMem ho
    rw [this]; simpa using h2

theorem Good.step {B₀ : Finset E} {o v x : E} {δ : ℕ} {S₀ S : Finset E}
    (h : Good w n B₀ o δ S₀ S) (hx : x ∈ S) (hv : v ∉ S) (hxv : Joined w n B₀ x v) :
    Good w n B₀ o δ S₀ (insert v S) := by
  have hnb : ∀ y ∈ S, y ≠ x → ∃ z ∈ S, Joined w n B₀ y z := by
    intro y hy hyx
    refine h.nb y hy ?_
    rintro rfl
    rw [Finset.mem_singleton] at hx hy
    exact hyx (hy.trans hx.symm)
  refine ⟨Finset.mem_insert_of_mem h.mem, h.sub.trans (Finset.subset_insert _ _),
    fun T hT hS => Finset.insert_subset_iff.2 ⟨hT x (h.min T hT hS hx) v hxv, h.min T hT hS⟩, ?_, ?_⟩
  · intro y hy _
    rcases Finset.mem_insert.1 hy with rfl | hy
    · exact ⟨x, Finset.mem_insert_of_mem hx, hxv.symm⟩
    · by_cases hyx : y = x
      · rw [hyx]; exact ⟨v, Finset.mem_insert_self _ _, hxv⟩
      · obtain ⟨z, hz, hyz⟩ := hnb y hy hyx
        exact ⟨z, Finset.mem_insert_of_mem hz, hyz⟩
  · have hsplit := Finset.card_filter_add_card_filter_not
      (s := basesIn w n B₀ (insert v S)) (fun A => v ∈ A)
    have hold : ∀ A ∈ basesIn w n B₀ S, A ∈ basesIn w n B₀ (insert v S) ∧ (v ∈ A ↔ v ∈ B₀) := by
      intro A hA
      rw [mem_basesIn] at hA ⊢
      exact ⟨⟨hA.1, fun c hc => hA.2 c fun h => hc (Finset.mem_insert_of_mem h)⟩, hA.2 v hv⟩
    have hc := h.count
    rcases hxv with hs | hs
    · -- `v ∉ B₀`
      have hvB : v ∉ B₀ := hs.2.1
      have hnew := card_new_of_notMem hx hs (fun y hy hyB hyx => by
        obtain ⟨z, hz, hyz | hyz⟩ := hnb y hy hyx
        · exact ⟨z, hz, hyz⟩
        · exact absurd hyB hyz.2.1)
      have hle : (basesIn w n B₀ S).card ≤
          ((basesIn w n B₀ (insert v S)).filter (v ∉ ·)).card := by
        refine Finset.card_le_card fun A hA => Finset.mem_filter.2 ⟨(hold A hA).1, ?_⟩
        rw [(hold A hA).2]; exact hvB
      have e1 : insert v S ∩ B₀ = S ∩ B₀ := Finset.insert_inter_of_notMem hvB
      have e2 : (insert v S \ B₀).card = (S \ B₀).card + 1 := by
        rw [Finset.insert_sdiff_of_notMem _ hvB, Finset.card_insert_of_notMem]
        intro h; exact hv (Finset.mem_sdiff.1 h).1
      rw [e1, e2, mul_add]
      omega
    · have hvB : v ∈ B₀ := hs.1
      have hnew := card_new_of_mem hx hs (fun y hy hyB hyx => by
        obtain ⟨z, hz, hyz | hyz⟩ := hnb y hy hyx
        · exact absurd hyz.1 hyB
        · exact ⟨z, hz, hyz⟩)
      have hle : (basesIn w n B₀ S).card ≤
          ((basesIn w n B₀ (insert v S)).filter (v ∈ ·)).card := by
        refine Finset.card_le_card fun A hA => Finset.mem_filter.2 ⟨(hold A hA).1, ?_⟩
        rw [(hold A hA).2]; exact hvB
      have e1 : insert v S \ B₀ = S \ B₀ := Finset.insert_sdiff_of_mem _ hvB
      have e2 : (insert v S ∩ B₀).card = (S ∩ B₀).card + 1 := by
        rw [Finset.insert_inter_of_mem hvB, Finset.card_insert_of_notMem]
        intro h; exact hv (Finset.mem_inter.1 h).1
      rw [e1, e2, add_mul]
      omega

/-- Growing `S₀` until it is closed under the exchange graph. -/
theorem Good.exists_closed {B₀ : Finset E} {o : E} {δ : ℕ} {S₀ : Finset E}
    (h₀ : Good w n B₀ o δ S₀ S₀) :
    ∃ S : Finset E, S₀ ⊆ S ∧ (∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S) ∧
      (∀ T : Finset E, (∀ x ∈ T, ∀ y, Joined w n B₀ x y → y ∈ T) → S₀ ⊆ T → S ⊆ T) ∧
      (S ∩ B₀).card * (S \ B₀).card + 1 + δ ≤ (basesIn w n B₀ S).card := by
  classical
  obtain ⟨S, hS, hmax⟩ := Finset.exists_max_image
    (Finset.univ.filter fun S => Good w n B₀ o δ S₀ S) Finset.card ⟨S₀, by simpa using h₀⟩
  have hS : Good w n B₀ o δ S₀ S := (Finset.mem_filter.1 hS).2
  refine ⟨S, hS.sub, fun x hx y hxy => ?_, hS.min, hS.count⟩
  by_contra hy
  have := hmax (insert y S) (by simpa using hS.step hx hy hxy)
  rw [Finset.card_insert_of_notMem hy] at this
  omega

/-- Every element lies in a smallest set `S` closed under the exchange graph, and at least
`|S ∩ B₀| |S \ B₀| + 1` bases agree with `B₀` outside `S`. -/
theorem exists_closed_count {B₀ : Finset E} (hB₀ : IsB w n B₀) (o : E) :
    ∃ S : Finset E, o ∈ S ∧ (∀ x ∈ S, ∀ y, Joined w n B₀ x y → y ∈ S) ∧
      (∀ T : Finset E, (∀ x ∈ T, ∀ y, Joined w n B₀ x y → y ∈ T) → o ∈ T → S ⊆ T) ∧
      (S ∩ B₀).card * (S \ B₀).card + 1 ≤ (basesIn w n B₀ S).card := by
  obtain ⟨S, h1, h2, h3, h4⟩ := (good_singleton hB₀ o).exists_closed
  exact ⟨S, h1 (Finset.mem_singleton_self o), h2,
    fun T hT ho => h3 T hT (Finset.singleton_subset_iff.2 ho), h4⟩

end NarainLattice
