import NarainLattice.BaseCount
import Mathlib.LinearAlgebra.Matrix.Symmetric

/-!
# `(I B)` with `B` symmetric and connected has at least `n²` nonzero maximal minors

The exchange graph of the base `I` is the bipartite double cover of the graph of `B`.  It is
connected, or it has two components which are exchanged by the covering involution.
-/

open Finset

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The columns of `(I B)`. -/
def colVec (B : Matrix ι ι ℚ) : ι ⊕ ι → ι → ℚ :=
  Sum.elim (fun i => Pi.single i 1) fun j i => B i j

/-- The columns of `I`. -/
def base₀ (ι : Type*) [Fintype ι] [DecidableEq ι] : Finset (ι ⊕ ι) := Finset.univ.image Sum.inl

@[simp] theorem inl_mem_base₀ (i : ι) : (Sum.inl i : ι ⊕ ι) ∈ base₀ ι := by simp [base₀]
@[simp] theorem inr_mem_base₀ (i : ι) : (Sum.inr i : ι ⊕ ι) ∉ base₀ ι := by simp [base₀]

theorem isB_base₀ (B : Matrix ι ι ℚ) : IsB (colVec B) (Fintype.card ι) (base₀ ι) := by
  refine ⟨?_, ?_⟩
  · rw [base₀, Finset.card_image_of_injective _ Sum.inl_injective, Finset.card_univ]
  · have : ((base₀ ι : Finset (ι ⊕ ι)) : Set (ι ⊕ ι)) = Set.range Sum.inl := by simp [base₀]
    rw [this, linearIndepOn_range_iff Sum.inl_injective]
    exact Pi.linearIndependent_single_one ι ℚ

/-- Vectors supported in `T`. -/
def suppIn (T : ι → Prop) : Submodule ℚ (ι → ℚ) where
  carrier := {x | ∀ i, ¬ T i → x i = 0}
  add_mem' := by intro a b ha hb i hi; simp [ha i hi, hb i hi]
  zero_mem' := by intro i _; rfl
  smul_mem' := by intro c x hx i hi; simp [hx i hi]

theorem swap_of_ne_zero {B : Matrix ι ι ℚ} {i j : ι} (h : B i j ≠ 0) :
    Swap (colVec B) (Fintype.card ι) (base₀ ι) (Sum.inl i) (Sum.inr j) := by
  refine ⟨by simp, by simp, ?_⟩
  rw [isB_insert_erase (isB_base₀ B) (by simp) (by simp)]
  intro hmem
  have hle : Submodule.span ℚ (colVec B '' ((base₀ ι).erase (Sum.inl i) : Set (ι ⊕ ι))) ≤
      suppIn fun k => k ≠ i := by
    rw [Submodule.span_le]
    rintro _ ⟨c, hc, rfl⟩ k hk
    have hc : c ∈ (base₀ ι).erase (Sum.inl i) := by exact_mod_cast hc
    rw [not_not] at hk
    subst hk
    rcases c with c | c
    · have : k ≠ c := by rintro rfl; simp at hc
      simp [colVec, this]
    · simp at hc
  exact h (hle hmem i (by simp))

theorem ne_zero_of_swap {B : Matrix ι ι ℚ} {i j : ι}
    (h : Swap (colVec B) (Fintype.card ι) (base₀ ι) (Sum.inl i) (Sum.inr j)) : B i j ≠ 0 := by
  intro h0
  have h1 := (isB_insert_erase (isB_base₀ B) h.1 h.2.1).1 h.2.2
  apply h1
  have e : colVec B (Sum.inr j) = ∑ k ∈ Finset.univ.erase i, B k j • colVec B (Sum.inl k) := by
    funext l
    rw [Finset.sum_apply]
    simp only [colVec, Sum.elim_inr, Sum.elim_inl, Pi.smul_apply, Pi.single_apply, smul_eq_mul,
      mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_eq]
    split_ifs with hl
    · rfl
    · have : l = i := by simpa using hl
      rw [this, h0]
  rw [e]
  refine Submodule.sum_mem _ fun k hk => Submodule.smul_mem _ _ (Submodule.subset_span ⟨_, ?_, rfl⟩)
  have : k ≠ i := Finset.ne_of_mem_erase hk
  simp [this]

/-- A set of columns closed under the exchange graph. -/
structure Closed (B : Matrix ι ι ℚ) (S : Finset (ι ⊕ ι)) : Prop where
  l : ∀ i j, B i j ≠ 0 → Sum.inl i ∈ S → Sum.inr j ∈ S
  r : ∀ i j, B i j ≠ 0 → Sum.inr j ∈ S → Sum.inl i ∈ S

theorem Closed.joined {B : Matrix ι ι ℚ} {S : Finset (ι ⊕ ι)} (hS : Closed B S) :
    ∀ x ∈ S, ∀ y, Joined (colVec B) (Fintype.card ι) (base₀ ι) x y → y ∈ S := by
  intro x hx y hxy
  rcases x with x | x <;> rcases y with y | y <;> rcases hxy with h | h
  · exact absurd (inl_mem_base₀ y) h.2.1
  · exact absurd (inl_mem_base₀ x) h.2.1
  · exact hS.l _ _ (ne_zero_of_swap h) hx
  · exact absurd h.1 (inr_mem_base₀ y)
  · exact absurd h.1 (inr_mem_base₀ x)
  · exact hS.r _ _ (ne_zero_of_swap h) hx
  · exact absurd h.1 (inr_mem_base₀ x)
  · exact absurd h.1 (inr_mem_base₀ y)

theorem closed_of_joined {B : Matrix ι ι ℚ} {S : Finset (ι ⊕ ι)}
    (hS : ∀ x ∈ S, ∀ y, Joined (colVec B) (Fintype.card ι) (base₀ ι) x y → y ∈ S) : Closed B S :=
  ⟨fun _ _ h hi => hS _ hi _ (Or.inl (swap_of_ne_zero h)),
    fun _ _ h hj => hS _ hj _ (Or.inr (swap_of_ne_zero h))⟩

theorem card_inter_base₀ (S : Finset (ι ⊕ ι)) :
    (S ∩ base₀ ι).card = (Finset.univ.filter fun i => Sum.inl i ∈ S).card := by
  have e1 : S ∩ base₀ ι = (Finset.univ.filter fun i => Sum.inl i ∈ S).image Sum.inl := by
    ext c; rcases c with c | c <;> simp
  rw [e1, Finset.card_image_of_injective _ Sum.inl_injective]

theorem card_sdiff_base₀ (S : Finset (ι ⊕ ι)) :
    (S \ base₀ ι).card = (Finset.univ.filter fun i => Sum.inr i ∈ S).card := by
  have e2 : S \ base₀ ι = (Finset.univ.filter fun i => Sum.inr i ∈ S).image Sum.inr := by
    ext c; rcases c with c | c <;> simp
  rw [e2, Finset.card_image_of_injective _ Sum.inr_injective]

theorem exists_closed (B : Matrix ι ι ℚ) (o : ι ⊕ ι) : ∃ S : Finset (ι ⊕ ι), o ∈ S ∧ Closed B S ∧
    (∀ T, Closed B T → o ∈ T → S ⊆ T) ∧
    (Finset.univ.filter fun i => Sum.inl i ∈ S).card *
      (Finset.univ.filter fun i => Sum.inr i ∈ S).card + 1 ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) S).card := by
  obtain ⟨S, ho, hS, hmin, hc⟩ := exists_closed_count (isB_base₀ B) o
  rw [card_inter_base₀, card_sdiff_base₀] at hc
  exact ⟨S, ho, closed_of_joined hS, fun T hT => hmin T hT.joined, hc⟩

omit [Fintype ι] in
theorem Closed.span_le [Fintype ι] {B : Matrix ι ι ℚ} {S : Finset (ι ⊕ ι)} (hS : Closed B S)
    (A : Finset (ι ⊕ ι)) (hA : ∀ c ∈ A, c ∈ S) :
    Submodule.span ℚ (colVec B '' (A : Set (ι ⊕ ι))) ≤ suppIn fun i => Sum.inl i ∈ S := by
  rw [Submodule.span_le]
  rintro _ ⟨c, hc, rfl⟩ k hk
  have hc : c ∈ S := hA c (by exact_mod_cast hc)
  rcases c with c | c
  · have : k ≠ c := by rintro rfl; exact hk hc
    simp [colVec, this]
  · by_contra h
    exact hk (hS.r k c h hc)

theorem card_part {B : Matrix ι ι ℚ} {S A : Finset (ι ⊕ ι)}
    (hA : A ∈ basesIn (colVec B) (Fintype.card ι) (base₀ ι) S) :
    (A.filter (· ∈ S)).card = (Finset.univ.filter fun i : ι => Sum.inl i ∈ S).card := by
  rw [mem_basesIn] at hA
  have h1 := Finset.card_filter_add_card_filter_not (s := A) (· ∈ S)
  have h2 := Finset.card_filter_add_card_filter_not (s := base₀ ι) (· ∈ S)
  have h3 : A.filter (· ∉ S) = (base₀ ι).filter (· ∉ S) := by
    ext c; simp only [Finset.mem_filter]
    exact ⟨fun h => ⟨(hA.2 c h.2).1 h.1, h.2⟩, fun h => ⟨(hA.2 c h.2).2 h.1, h.2⟩⟩
  have h4 : (base₀ ι).filter (· ∈ S) =
      (Finset.univ.filter fun i => Sum.inl i ∈ S).image Sum.inl := by
    ext c; rcases c with c | c <;> simp
  rw [h3, hA.1.1] at h1
  rw [h4, Finset.card_image_of_injective _ Sum.inl_injective, (isB_base₀ B).1] at h2
  omega

/-- Two complementary closed sets: bases of the two parts combine to bases. -/
theorem card_mul_le {B : Matrix ι ι ℚ} {S T : Finset (ι ⊕ ι)} (hS : Closed B S) (hT : Closed B T)
    (hST : ∀ c, c ∈ T ↔ c ∉ S) :
    (basesIn (colVec B) (Fintype.card ι) (base₀ ι) S).card *
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) T).card ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
  rw [← Finset.card_product]
  refine Finset.card_le_card_of_injOn
    (fun p => p.1.filter (· ∈ S) ∪ p.2.filter (· ∈ T)) ?_ ?_
  · rintro ⟨A₁, A₂⟩ h
    obtain ⟨h1, h2⟩ := Finset.mem_product.1 h
    change _ ∈ basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ
    rw [mem_basesIn]
    refine ⟨⟨?_, ?_⟩, fun c hc => absurd (Finset.mem_univ c) hc⟩
    · rw [Finset.card_union_of_disjoint, card_part h1, card_part h2]
      · have := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset ι))
          (fun i => Sum.inl i ∈ S)
        simp only [hST]
        rw [this, Finset.card_univ]
      · rw [Finset.disjoint_left]
        intro c hc hc'
        exact (hST c).1 (Finset.mem_filter.1 hc').2 (Finset.mem_filter.1 hc).2
    · rw [Finset.coe_union]
      refine LinearIndepOn.union
        ((mem_basesIn.1 h1).1.2.mono (by exact_mod_cast Finset.filter_subset _ _))
        ((mem_basesIn.1 h2).1.2.mono (by exact_mod_cast Finset.filter_subset _ _)) ?_
      refine Disjoint.mono (hS.span_le _ fun c hc => (Finset.mem_filter.1 hc).2)
        (hT.span_le _ fun c hc => (Finset.mem_filter.1 hc).2) ?_
      rw [Submodule.disjoint_def]
      intro x hx1 hx2
      funext i
      by_cases hi : Sum.inl i ∈ S
      · exact hx2 i fun h => (hST _).1 h hi
      · exact hx1 i hi
  · rintro ⟨A₁, A₂⟩ h ⟨A₁', A₂'⟩ h' e
    obtain ⟨h1, h2⟩ := Finset.mem_product.1 h
    obtain ⟨h1', h2'⟩ := Finset.mem_product.1 h'
    rw [mem_basesIn] at h1 h2 h1' h2'
    have e' : ∀ c, (c ∈ A₁ ∧ c ∈ S ∨ c ∈ A₂ ∧ c ∈ T) ↔ (c ∈ A₁' ∧ c ∈ S ∨ c ∈ A₂' ∧ c ∈ T) := by
      intro c
      have := congrArg (c ∈ ·) e
      simpa using this
    refine Prod.ext (Finset.ext fun c => ?_) (Finset.ext fun c => ?_)
    · by_cases hc : c ∈ S
      · have := e' c; rw [hST] at this; tauto
      · exact (h1.2 c hc).trans (h1'.2 c hc).symm
    · by_cases hc : c ∈ T
      · have := e' c; have := hST c; tauto
      · exact (h2.2 c hc).trans (h2'.2 c hc).symm

theorem basesIn_mono (B : Matrix ι ι ℚ) (S : Finset (ι ⊕ ι)) :
    (basesIn (colVec B) (Fintype.card ι) (base₀ ι) S).card ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card :=
  Finset.card_le_card fun A hA => mem_basesIn.2
    ⟨(mem_basesIn.1 hA).1, fun c hc => absurd (Finset.mem_univ c) hc⟩

/-- The exchange graph is connected, or it has two components `S` and `T`, each containing one
column of every torus. -/
theorem component_dichotomy [Nontrivial ι] {B : Matrix ι ι ℚ} (hB : B.IsSymm)
    (hconn : ∀ A : Finset ι, (∀ i ∈ A, ∀ j, B i j ≠ 0 → j ∈ A) → A = ∅ ∨ A = Finset.univ) :
    ((∀ S, Closed B S → S.Nonempty → S = Finset.univ) ∧ Fintype.card ι ^ 2 + 1 ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card) ∨
    ∃ S T : Finset (ι ⊕ ι), Closed B S ∧ Closed B T ∧ (∀ c, c ∈ T ↔ c ∉ S) ∧
      (∀ i, Sum.inr i ∈ S ↔ Sum.inl i ∉ S) ∧ (∃ i, Sum.inl i ∈ S) ∧ (∃ i, Sum.inr i ∈ S) ∧
      ((Finset.univ.filter fun i => Sum.inl i ∈ S).card *
        (Finset.univ.filter fun i => Sum.inr i ∈ S).card + 1) ^ 2 ≤
        (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
  have hsymm : ∀ i j, B i j ≠ 0 → B j i ≠ 0 := fun i j h => by rwa [hB.apply]
  obtain ⟨o⟩ : Nonempty ι := inferInstance
  -- a closed set contains both columns of every torus, or of no torus
  have both : ∀ S, Closed B S → (∃ i, Sum.inl i ∈ S ∧ Sum.inr i ∈ S) → S = Finset.univ := by
    rintro S hS ⟨i, hi⟩
    have := hconn (Finset.univ.filter fun i => Sum.inl i ∈ S ∧ Sum.inr i ∈ S) (by
      intro i hi j hij
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      exact ⟨hS.r j i (hsymm i j hij) hi.2, hS.l i j hij hi.1⟩)
    rcases this with h | h
    · have : i ∈ (∅ : Finset ι) := by rw [← h]; simpa using hi
      simp at this
    · ext c
      have key : ∀ k, Sum.inl k ∈ S ∧ Sum.inr k ∈ S := fun k => by
        have : k ∈ Finset.univ.filter fun i => Sum.inl i ∈ S ∧ Sum.inr i ∈ S := by
          rw [h]; exact Finset.mem_univ k
        simpa using this
      rcases c with c | c
      · simpa using (key c).1
      · simpa using (key c).2
  -- a closed set which is not empty meets every torus
  have either : ∀ S, Closed B S → S.Nonempty → ∀ k, Sum.inl k ∈ S ∨ Sum.inr k ∈ S := by
    intro S hS hne
    have := hconn (Finset.univ.filter fun i => Sum.inl i ∈ S ∨ Sum.inr i ∈ S) (by
      intro i hi j hij
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi ⊢
      rcases hi with hi | hi
      · exact Or.inr (hS.l i j hij hi)
      · exact Or.inl (hS.r j i (hsymm i j hij) hi))
    rcases this with h | h
    · exfalso
      obtain ⟨c, hc⟩ := hne
      rcases c with c | c
      · have : c ∈ (∅ : Finset ι) := by rw [← h]; simp [hc]
        simp at this
      · have : c ∈ (∅ : Finset ι) := by rw [← h]; simp [hc]
        simp at this
    · intro k
      have : k ∈ Finset.univ.filter fun i => Sum.inl i ∈ S ∨ Sum.inr i ∈ S := by
        rw [h]; exact Finset.mem_univ k
      simpa using this
  have hcompl : ∀ S, Closed B S → Closed B Sᶜ := by
    intro S hS
    constructor
    · intro i j h hi
      rw [Finset.mem_compl] at hi ⊢
      exact fun h' => hi (hS.r i j h h')
    · intro i j h hi
      rw [Finset.mem_compl] at hi ⊢
      exact fun h' => hi (hS.l i j h h')
  -- the connected case
  have full : ∀ c, (∀ T, Closed B T → c ∈ T → T = Finset.univ) →
      ∀ S, Closed B S → S.Nonempty → S = Finset.univ := by
    intro c hc S hS hne
    by_cases h : c ∈ S
    · exact hc S hS h
    · have := hc _ (hcompl S hS) (Finset.mem_compl.2 h)
      obtain ⟨d, hd⟩ := hne
      have hd' : d ∈ Sᶜ := by rw [this]; exact Finset.mem_univ d
      exact absurd hd (Finset.mem_compl.1 hd')
  have hcount : ∀ S, (Finset.univ.filter fun i => Sum.inl i ∈ S).card *
      (Finset.univ.filter fun i => Sum.inr i ∈ S).card + 1 ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) S).card → S = Finset.univ →
      Fintype.card ι ^ 2 + 1 ≤
        (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
    rintro S h rfl
    simp only [Finset.mem_univ, Finset.filter_true, Finset.card_univ] at h
    rw [sq]; omega
  obtain ⟨S, hoS, hS, hmS, hcS⟩ := exists_closed B (Sum.inl o)
  by_cases hSu : S = Finset.univ
  · exact Or.inl ⟨full _ fun T hT h => Finset.univ_subset_iff.1 (hSu ▸ hmS T hT h),
      hcount S hcS hSu⟩
  obtain ⟨T, hoT, hT, hmT, hcT⟩ := exists_closed B (Sum.inr o)
  by_cases hTu : T = Finset.univ
  · exact Or.inl ⟨full _ fun T' hT' h => Finset.univ_subset_iff.1 (hTu ▸ hmT T' hT' h),
      hcount T hcT hTu⟩
  right
  have nS : ∀ i, Sum.inl i ∈ S → Sum.inr i ∉ S := fun i h1 h2 => hSu (both S hS ⟨i, h1, h2⟩)
  have nT : ∀ i, Sum.inl i ∈ T → Sum.inr i ∉ T := fun i h1 h2 => hTu (both T hT ⟨i, h1, h2⟩)
  have eS := either S hS ⟨_, hoS⟩
  have eT := either T hT ⟨_, hoT⟩
  -- `S` and `T` are disjoint
  have hdisj : ∀ c, c ∈ S → c ∉ T := by
    intro c h1 h2
    have hcl : Closed B (S ∩ T) := by
      constructor
      · intro i j h hi
        rw [Finset.mem_inter] at hi ⊢
        exact ⟨hS.l i j h hi.1, hT.l i j h hi.2⟩
      · intro i j h hi
        rw [Finset.mem_inter] at hi ⊢
        exact ⟨hS.r i j h hi.1, hT.r i j h hi.2⟩
    rcases either _ hcl ⟨c, Finset.mem_inter.2 ⟨h1, h2⟩⟩ o with h | h
    · exact nT o (Finset.mem_inter.1 h).2 hoT
    · exact nS o hoS (Finset.mem_inter.1 h).1
  have hST : ∀ c, c ∈ T ↔ c ∉ S := by
    intro c
    refine ⟨fun h1 h2 => hdisj c h2 h1, fun h => ?_⟩
    rcases c with i | i
    · have h1 := (eS i).resolve_left h
      exact (eT i).resolve_right (hdisj _ h1)
    · have h1 := (eS i).resolve_right h
      exact (eT i).resolve_left (hdisj _ h1)
  have hprod := card_mul_le hS hT hST
  set a := (Finset.univ.filter fun i => Sum.inl i ∈ S).card with ha
  set b := (Finset.univ.filter fun i => Sum.inr i ∈ S).card with hb
  have e1 : (Finset.univ.filter fun i => Sum.inl i ∈ T).card = b := by
    rw [hb]; congr 1; ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, hST]
    exact ⟨fun h => (eS i).resolve_left h, fun h h' => nS i h' h⟩
  have e2 : (Finset.univ.filter fun i => Sum.inr i ∈ T).card = a := by
    rw [ha]; congr 1; ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, hST]
    exact ⟨fun h => (eS i).resolve_right h, fun h => nS i h⟩
  rw [e1, e2] at hcT
  refine ⟨S, T, hS, hT, hST, fun i => ⟨fun h h' => nS i h' h, fun h => (eS i).resolve_left h⟩,
    ⟨o, hoS⟩, ?_, ?_⟩
  · by_contra! hno
    rcases hconn {o} (by
      intro i hi j hij
      rw [Finset.mem_singleton] at hi
      subst hi
      exact absurd (hS.l i j hij hoS) (hno j)) with h | h
    · simp at h
    · obtain ⟨k, hk⟩ := exists_ne o
      have : k ∈ ({o} : Finset ι) := by rw [h]; exact Finset.mem_univ k
      exact hk (by simpa using this)
  · calc (a * b + 1) ^ 2 = (a * b + 1) * (b * a + 1) := by ring
      _ ≤ _ := Nat.mul_le_mul hcS hcT
      _ ≤ _ := hprod

/-- In the second case the two parts add up to `n`. -/
theorem card_add_card {S : Finset (ι ⊕ ι)} (h : ∀ i, Sum.inr i ∈ S ↔ Sum.inl i ∉ S) :
    (Finset.univ.filter fun i => Sum.inl i ∈ S).card +
      (Finset.univ.filter fun i => Sum.inr i ∈ S).card = Fintype.card ι := by
  have := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset ι))
    (fun i => Sum.inl i ∈ S)
  rw [Finset.card_univ] at this
  rw [← this]; simp only [h]

/-- **At least `n²` nonzero maximal minors.** -/
theorem sq_le_card_bases [Nontrivial ι] {B : Matrix ι ι ℚ} (hB : B.IsSymm)
    (hconn : ∀ A : Finset ι, (∀ i ∈ A, ∀ j, B i j ≠ 0 → j ∈ A) → A = ∅ ∨ A = Finset.univ) :
    Fintype.card ι ^ 2 ≤ (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
  rcases component_dichotomy hB hconn with ⟨-, h⟩ | ⟨S, T, -, -, -, h1, ⟨i, hi⟩, ⟨j, hj⟩, h⟩
  · omega
  refine le_trans ?_ h
  have ha1 := Finset.card_pos.2 ⟨i, (Finset.mem_filter.2 ⟨Finset.mem_univ i, hi⟩ :
    i ∈ Finset.univ.filter fun i => Sum.inl i ∈ S)⟩
  have hb1 := Finset.card_pos.2 ⟨j, (Finset.mem_filter.2 ⟨Finset.mem_univ j, hj⟩ :
    j ∈ Finset.univ.filter fun i => Sum.inr i ∈ S)⟩
  rw [← card_add_card h1]
  generalize (Finset.univ.filter fun i => Sum.inl i ∈ S).card = a at *
  generalize (Finset.univ.filter fun i => Sum.inr i ∈ S).card = b at *
  refine Nat.pow_le_pow_left ?_ 2
  obtain ⟨a', rfl⟩ := Nat.exists_eq_add_of_le ha1
  obtain ⟨b', rfl⟩ := Nat.exists_eq_add_of_le hb1
  nlinarith [Nat.zero_le (a' * b')]

end NarainLattice
