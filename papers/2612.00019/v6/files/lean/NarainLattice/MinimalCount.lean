import NarainLattice.SymmetricCount

/-!
# When `(I B)` has at most `n² + 1` nonzero maximal minors

`star_or_rank_one`: then either `B` is a star (some `o` such that every other row is supported on
the column `o`), or all entries of `B` are nonzero and `B` has rank one.  This replaces the
uniqueness statement for connected matroids with `r r* + 1` bases (Dinolt, Murty) in the paper.
-/

open Finset

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Two swaps with a nonzero `2 × 2` minor. -/
theorem isB_double {B : Matrix ι ι ℚ} {i i' j j' : ι} (hi : i ≠ i') (hj : j ≠ j')
    (h : B i j ≠ 0) (hd : B i j * B i' j' ≠ B i j' * B i' j) :
    IsB (colVec B) (Fintype.card ι)
      (insert (Sum.inr j') ((insert (Sum.inr j) ((base₀ ι).erase (Sum.inl i))).erase
        (Sum.inl i'))) := by
  have hB₁ := (swap_of_ne_zero h).2.2
  rw [isB_insert_erase hB₁ (by simp [hi.symm]) (by simp [hj.symm])]
  intro hmem
  let N : Submodule ℚ (ι → ℚ) :=
    { carrier := {v | v i' * B i j = v i * B i' j}
      add_mem' := by
        intro a b ha hb
        simp only [Set.mem_ofPred_eq, Pi.add_apply] at *
        rw [add_mul, add_mul, ha, hb]
      zero_mem' := by simp
      smul_mem' := by
        intro c a ha
        simp only [Set.mem_ofPred_eq, Pi.smul_apply, smul_eq_mul] at *
        rw [mul_assoc, ha, mul_assoc] }
  have hle : Submodule.span ℚ (colVec B '' (((insert (Sum.inr j)
      ((base₀ ι).erase (Sum.inl i))).erase (Sum.inl i') : Finset (ι ⊕ ι)) : Set (ι ⊕ ι))) ≤ N := by
    rw [Submodule.span_le]
    rintro _ ⟨c, hc, rfl⟩
    have hc : c ∈ (insert (Sum.inr j) ((base₀ ι).erase (Sum.inl i))).erase (Sum.inl i') := by
      exact_mod_cast hc
    change colVec B c i' * B i j = colVec B c i * B i' j
    rcases c with c | c
    · simp at hc
      simp [colVec, Ne.symm hc.1, Ne.symm hc.2]
    · simp at hc
      subst hc
      simp [colVec, mul_comm]
  have := hle hmem
  change B i' j' * B i j = B i j' * B i' j at this
  exact hd (by rw [mul_comm, this])

/-- Counting a family through its image. -/
theorem card_le_of_forall_exists {α γ : Type*} [DecidableEq γ] (F : Finset α) (ψ : α → γ)
    (W : Finset γ) (h : ∀ v ∈ W, ∃ A ∈ F, ψ A = v) : W.card ≤ F.card :=
  Finset.card_le_card_of_surjOn ψ fun v hv => by
    obtain ⟨A, hA, e⟩ := h v (by exact_mod_cast hv)
    exact ⟨A, by exact_mod_cast hA, e⟩

/-- An excess in a part of a connected exchange graph gives an excess in total. -/
theorem excess {B : Matrix ι ι ℚ} (hall : ∀ S, Closed B S → S.Nonempty → S = Finset.univ)
    {o : ι ⊕ ι} {S₀ : Finset (ι ⊕ ι)}
    (h : Good (colVec B) (Fintype.card ι) (base₀ ι) o 1 S₀ S₀) :
    Fintype.card ι ^ 2 + 2 ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
  obtain ⟨S, h1, h2, -, h4⟩ := h.exists_closed
  have := hall S (closed_of_joined h2) ⟨o, h1 h.mem⟩
  subst this
  rw [card_inter_base₀, card_sdiff_base₀] at h4
  simp only [Finset.mem_univ, Finset.filter_true, Finset.card_univ] at h4
  rw [sq]; omega

/-- A `2 × 2` block without zeros and with nonzero determinant. -/
theorem excess_of_block {B : Matrix ι ι ℚ}
    (hall : ∀ S, Closed B S → S.Nonempty → S = Finset.univ) {i i' j j' : ι} (hi : i ≠ i')
    (hj : j ≠ j') (h1 : B i j ≠ 0) (h2 : B i j' ≠ 0) (h3 : B i' j ≠ 0) (h4 : B i' j' ≠ 0)
    (hd : B i j * B i' j' ≠ B i j' * B i' j) :
    Fintype.card ι ^ 2 + 2 ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
  refine excess hall (o := Sum.inl i)
    (S₀ := {Sum.inl i, Sum.inl i', Sum.inr j, Sum.inr j'}) ⟨by simp, subset_rfl, fun _ _ h => h, ?_, ?_⟩
  · intro y hy _
    simp only [Finset.mem_insert, Finset.mem_singleton] at hy
    rcases hy with rfl | rfl | rfl | rfl
    · exact ⟨Sum.inr j, by simp, Or.inl (swap_of_ne_zero h1)⟩
    · exact ⟨Sum.inr j, by simp, Or.inl (swap_of_ne_zero h3)⟩
    · exact ⟨Sum.inl i, by simp, Or.inr (swap_of_ne_zero h1)⟩
    · exact ⟨Sum.inl i, by simp, Or.inr (swap_of_ne_zero h2)⟩
  · have e1 : (({Sum.inl i, Sum.inl i', Sum.inr j, Sum.inr j'} : Finset (ι ⊕ ι)) ∩ base₀ ι) =
        {Sum.inl i, Sum.inl i'} := by ext c; rcases c with c | c <;> simp
    have e2 : (({Sum.inl i, Sum.inl i', Sum.inr j, Sum.inr j'} : Finset (ι ⊕ ι)) \ base₀ ι) =
        {Sum.inr j, Sum.inr j'} := by ext c; rcases c with c | c <;> simp
    rw [e1, e2, Finset.card_pair (by simpa using hi), Finset.card_pair (by simpa using hj)]
    refine le_trans (le_of_eq ?_) (card_le_of_forall_exists _
      (fun A : Finset (ι ⊕ ι) => (decide (Sum.inl i ∈ A), decide (Sum.inl i' ∈ A),
        decide (Sum.inr j ∈ A), decide (Sum.inr j' ∈ A)))
      {(true, true, false, false), (false, true, true, false), (false, true, false, true),
        (true, false, true, false), (true, false, false, true), (false, false, true, true)} ?_)
    · decide
    · intro v hv
      simp only [Finset.mem_insert, Finset.mem_singleton] at hv
      rcases hv with rfl | rfl | rfl | rfl | rfl | rfl
      · exact ⟨_, mem_basesIn.2 ⟨isB_base₀ B, fun _ _ => Iff.rfl⟩, by simp⟩
      · refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h1).2.2, ?_⟩, by simp [hi.symm, hj.symm]⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
      · refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h2).2.2, ?_⟩, by simp [hi.symm, hj]⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
      · refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h3).2.2, ?_⟩, by simp [hi, hj.symm]⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
      · refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h4).2.2, ?_⟩, by simp [hi, hj]⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
      · refine ⟨_, mem_basesIn.2 ⟨isB_double hi hj h1 hd, ?_⟩, by simp⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto

/-- Two rows which meet, each with a further nonzero entry, and which differ. -/
theorem excess_of_rows {B : Matrix ι ι ℚ}
    (hall : ∀ S, Closed B S → S.Nonempty → S = Finset.univ) {i i' y₁ y₂ y₃ : ι} (hi : i ≠ i')
    (h12 : y₁ ≠ y₂) (h13 : y₁ ≠ y₃) (h23 : y₂ ≠ y₃) (h1 : B i y₁ ≠ 0) (h2 : B i y₂ ≠ 0)
    (h3 : B i' y₁ ≠ 0) (h4 : B i' y₃ ≠ 0) (h0 : B i' y₂ = 0) :
    Fintype.card ι ^ 2 + 2 ≤
      (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card := by
  refine excess hall (o := Sum.inl i)
    (S₀ := {Sum.inl i, Sum.inl i', Sum.inr y₁, Sum.inr y₂, Sum.inr y₃})
    ⟨by simp, subset_rfl, fun _ _ h => h, ?_, ?_⟩
  · intro y hy _
    simp only [Finset.mem_insert, Finset.mem_singleton] at hy
    rcases hy with rfl | rfl | rfl | rfl | rfl
    · exact ⟨Sum.inr y₁, by simp, Or.inl (swap_of_ne_zero h1)⟩
    · exact ⟨Sum.inr y₁, by simp, Or.inl (swap_of_ne_zero h3)⟩
    · exact ⟨Sum.inl i, by simp, Or.inr (swap_of_ne_zero h1)⟩
    · exact ⟨Sum.inl i, by simp, Or.inr (swap_of_ne_zero h2)⟩
    · exact ⟨Sum.inl i', by simp, Or.inr (swap_of_ne_zero h4)⟩
  · have e1 : (({Sum.inl i, Sum.inl i', Sum.inr y₁, Sum.inr y₂, Sum.inr y₃} : Finset (ι ⊕ ι)) ∩
        base₀ ι) = {Sum.inl i, Sum.inl i'} := by ext c; rcases c with c | c <;> simp
    have e2 : (({Sum.inl i, Sum.inl i', Sum.inr y₁, Sum.inr y₂, Sum.inr y₃} : Finset (ι ⊕ ι)) \
        base₀ ι) = {Sum.inr y₁, Sum.inr y₂, Sum.inr y₃} := by
      ext c; rcases c with c | c <;> simp
    have e3 : ({Sum.inr y₁, Sum.inr y₂, Sum.inr y₃} : Finset (ι ⊕ ι)).card = 3 := by
      rw [Finset.card_eq_three]
      exact ⟨_, _, _, by simpa using h12, by simpa using h13, by simpa using h23, rfl⟩
    rw [e1, e2, e3, Finset.card_pair (by simpa using hi)]
    let ψ : Finset (ι ⊕ ι) → Bool × Bool × Bool × Bool × Bool := fun A =>
      (decide (Sum.inl i ∈ A), decide (Sum.inl i' ∈ A), decide (Sum.inr y₁ ∈ A),
        decide (Sum.inr y₂ ∈ A), decide (Sum.inr y₃ ∈ A))
    let F := basesIn (colVec B) (Fintype.card ι) (base₀ ι)
      {Sum.inl i, Sum.inl i', Sum.inr y₁, Sum.inr y₂, Sum.inr y₃}
    have a0 : ∃ A ∈ F, ψ A = (true, true, false, false, false) :=
      ⟨_, mem_basesIn.2 ⟨isB_base₀ B, fun _ _ => Iff.rfl⟩, by simp [ψ]⟩
    have a1 : ∃ A ∈ F, ψ A = (false, true, true, false, false) := by
      refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h1).2.2, ?_⟩, by
        simp [ψ, hi.symm, h12.symm, h13.symm]⟩
      intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
    have a2 : ∃ A ∈ F, ψ A = (false, true, false, true, false) := by
      refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h2).2.2, ?_⟩, by
        simp [ψ, hi.symm, h12, h23.symm]⟩
      intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
    have a3 : ∃ A ∈ F, ψ A = (true, false, true, false, false) := by
      refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h3).2.2, ?_⟩, by
        simp [ψ, hi, h12.symm, h13.symm]⟩
      intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
    have a4 : ∃ A ∈ F, ψ A = (true, false, false, false, true) := by
      refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h4).2.2, ?_⟩, by simp [ψ, hi, h13, h23]⟩
      intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
    have a5 : ∃ A ∈ F, ψ A = (false, false, true, true, false) := by
      refine ⟨_, mem_basesIn.2 ⟨isB_double hi h12.symm h2 (by
        rw [h0, mul_zero]; exact mul_ne_zero h2 h3), ?_⟩, by simp [ψ, h13.symm, h23.symm]⟩
      intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
    have a6 : ∃ A ∈ F, ψ A = (false, false, false, true, true) := by
      refine ⟨_, mem_basesIn.2 ⟨isB_double hi h23 h2 (by
        rw [h0, mul_zero]; exact mul_ne_zero h2 h4), ?_⟩, by simp [ψ, h12, h13]⟩
      intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
    by_cases h5 : B i y₃ = 0
    · have a7 : ∃ A ∈ F, ψ A = (false, false, true, false, true) := by
        refine ⟨_, mem_basesIn.2 ⟨isB_double hi h13 h1 (by
          rw [h5, zero_mul]; exact mul_ne_zero h1 h4), ?_⟩, by simp [ψ, h12.symm, h23]⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
      refine le_trans (le_of_eq ?_) (card_le_of_forall_exists F ψ
        {(true, true, false, false, false), (false, true, true, false, false),
          (false, true, false, true, false), (true, false, true, false, false),
          (true, false, false, false, true), (false, false, true, true, false),
          (false, false, false, true, true), (false, false, true, false, true)} ?_)
      · decide
      · intro v hv
        simp only [Finset.mem_insert, Finset.mem_singleton] at hv
        rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> assumption
    · have a7 : ∃ A ∈ F, ψ A = (false, true, false, false, true) := by
        refine ⟨_, mem_basesIn.2 ⟨(swap_of_ne_zero h5).2.2, ?_⟩, by simp [ψ, hi.symm, h13, h23]⟩
        intro c hc; rcases c with c | c <;> simp at hc ⊢ <;> tauto
      refine le_trans (le_of_eq ?_) (card_le_of_forall_exists F ψ
        {(true, true, false, false, false), (false, true, true, false, false),
          (false, true, false, true, false), (true, false, true, false, false),
          (true, false, false, false, true), (false, false, true, true, false),
          (false, false, false, true, true), (false, true, false, false, true)} ?_)
      · decide
      · intro v hv
        simp only [Finset.mem_insert, Finset.mem_singleton] at hv
        rcases hv with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> assumption

/-- **At most `n² + 1` nonzero minors**: a star, or rank one without zeros. -/
theorem star_or_rank_one [Nontrivial ι] {B : Matrix ι ι ℚ} (hB : B.IsSymm)
    (hconn : ∀ A : Finset ι, (∀ i ∈ A, ∀ j, B i j ≠ 0 → j ∈ A) → A = ∅ ∨ A = Finset.univ)
    (hN : (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card ≤
      Fintype.card ι ^ 2 + 1) :
    (∃ o, ∀ k, k ≠ o → B k o ≠ 0 ∧ ∀ j, j ≠ o → B k j = 0) ∨
      ((∀ i j, B i j ≠ 0) ∧ ∀ i i' j j', B i j * B i' j' = B i j' * B i' j) := by
  have hsymm : ∀ i j, B i j ≠ 0 → B j i ≠ 0 := fun i j h => by rwa [hB.apply]
  -- no row vanishes, and a row has an entry off the diagonal
  have hrow : ∀ k, ∃ j, j ≠ k ∧ B k j ≠ 0 := by
    intro k
    by_contra! h
    rcases hconn {k} (by
      intro i hi j hij
      rw [Finset.mem_singleton] at hi ⊢
      subst hi
      by_contra hj
      exact hij (h j hj)) with h | h
    · simp at h
    · obtain ⟨l, hl⟩ := exists_ne k
      have : l ∈ ({k} : Finset ι) := by rw [h]; exact Finset.mem_univ l
      exact hl (by simpa using this)
  have star : ∀ o, (∀ k, k ≠ o → ∀ j, B k j ≠ 0 → j = o) →
      ∃ o, ∀ k, k ≠ o → B k o ≠ 0 ∧ ∀ j, j ≠ o → B k j = 0 := by
    intro o h
    refine ⟨o, fun k hk => ⟨?_, fun j hj => by_contra fun h' => hj (h k hk j h')⟩⟩
    obtain ⟨j, -, hj⟩ := hrow k
    rw [← h k hk j hj]; exact hj
  rcases component_dichotomy hB hconn with
    ⟨hall, -⟩ | ⟨S, T, hS, hT, hST, h1, ⟨i₀, hi₀⟩, ⟨j₀, hj₀⟩, hc⟩
  · -- the exchange graph is connected
    let supp : ι → Finset ι := fun i => Finset.univ.filter fun j => B i j ≠ 0
    have hsupp : ∀ i j, j ∈ supp i ↔ B i j ≠ 0 := fun i j => by simp [supp]
    -- rows which meet are equal or one of them has a single entry
    have key : ∀ i i' y₁ y₂ y₃, y₁ ≠ y₃ → B i y₁ ≠ 0 → B i y₂ ≠ 0 → B i' y₁ ≠ 0 → B i' y₃ ≠ 0 →
        B i' y₂ ≠ 0 := by
      intro i i' y₁ y₂ y₃ h13 a1 a2 a3 a4 h0
      have hii : i ≠ i' := by rintro rfl; exact a2 h0
      have h12 : y₁ ≠ y₂ := by rintro rfl; exact a3 h0
      have h23 : y₂ ≠ y₃ := by rintro rfl; exact a4 h0
      have := excess_of_rows hall hii h12 h13 h23 a1 a2 a3 a4 h0
      omega
    -- a row with the largest support has no zeros
    obtain ⟨x, -, hmax⟩ := Finset.exists_max_image Finset.univ (fun i => (supp i).card)
      Finset.univ_nonempty
    have hsub : ∀ i y₁, B x y₁ ≠ 0 → B i y₁ ≠ 0 → ∀ y₃, B i y₃ ≠ 0 → B x y₃ ≠ 0 := by
      intro i y₁ a1 a2 y₃ a3 h0
      have hy : y₁ ≠ y₃ := by rintro rfl; exact a1 h0
      have hle : supp x ⊆ supp i := by
        intro y₂ hy2
        rw [hsupp] at hy2 ⊢
        exact key x i y₁ y₂ y₃ hy a1 hy2 a2 a3
      have hlt : supp x ⊂ supp i := by
        refine Finset.ssubset_iff_subset_ne.2 ⟨hle, fun e => ?_⟩
        have : y₃ ∈ supp x := by rw [e, hsupp]; exact a3
        exact (hsupp _ _).1 this h0
      have := Finset.card_lt_card hlt
      have := hmax i (Finset.mem_univ i)
      omega
    have hxfull : ∀ j, B x j ≠ 0 := by
      classical
      have hcl : Closed B (Finset.univ.filter fun c : ι ⊕ ι =>
          Sum.elim (fun i => ∃ y, B x y ≠ 0 ∧ B i y ≠ 0) (fun j => B x j ≠ 0) c) := by
        constructor
        · intro i j h hi
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Sum.elim_inl,
            Sum.elim_inr] at hi ⊢
          obtain ⟨y, h1, h2⟩ := hi
          exact hsub i y h1 h2 j h
        · intro i j h hj
          simp only [Finset.mem_filter, Finset.mem_univ, true_and, Sum.elim_inl,
            Sum.elim_inr] at hj ⊢
          exact ⟨j, hj, h⟩
      obtain ⟨j, -, hj⟩ := hrow x
      have := hall _ hcl ⟨Sum.inr j, by simpa using hj⟩
      intro k
      have hk : (Sum.inr k : ι ⊕ ι) ∈ Finset.univ.filter fun c : ι ⊕ ι =>
          Sum.elim (fun i => ∃ y, B x y ≠ 0 ∧ B i y ≠ 0) (fun j => B x j ≠ 0) c := by
        rw [this]; exact Finset.mem_univ _
      simpa using hk
    by_cases hfull : ∀ i j, B i j ≠ 0
    · refine Or.inr ⟨hfull, fun i i' j j' => ?_⟩
      by_cases hi : i = i'
      · subst hi; ring
      by_cases hj : j = j'
      · subst hj; ring
      by_contra hd
      have := excess_of_block hall hi hj (hfull _ _) (hfull _ _) (hfull _ _) (hfull _ _) hd
      omega
    · left
      push Not at hfull
      obtain ⟨i₁, j₁, h11⟩ := hfull
      -- a row with a zero has a single entry, in column `x`
      have hsing : ∀ i j, B i j = 0 → ∀ k, B i k ≠ 0 → k = x := by
        intro i j h0 k hk
        by_contra hkx
        exact key x i k j x hkx (hxfull k) (hxfull j) hk (hsymm _ _ (hxfull i)) h0
      refine star x fun k hk j hj => ?_
      by_cases hz : ∃ l, B k l = 0
      · obtain ⟨l, hl⟩ := hz
        exact hsing k l hl j hj
      · push Not at hz
        exact absurd (hsing i₁ j₁ h11 k (hsymm _ _ (hz i₁))) hk
  · -- two components: one of the parts has a single element
    left
    have hadd := card_add_card h1
    have hsmall : (Finset.univ.filter fun i => Sum.inl i ∈ S).card = 1 ∨
        (Finset.univ.filter fun i => Sum.inr i ∈ S).card = 1 := by
      have ha1 := Finset.card_pos.2 ⟨i₀, (Finset.mem_filter.2 ⟨Finset.mem_univ i₀, hi₀⟩ :
        i₀ ∈ Finset.univ.filter fun i => Sum.inl i ∈ S)⟩
      have hb1 := Finset.card_pos.2 ⟨j₀, (Finset.mem_filter.2 ⟨Finset.mem_univ j₀, hj₀⟩ :
        j₀ ∈ Finset.univ.filter fun i => Sum.inr i ∈ S)⟩
      have h := hc.trans hN
      rw [← hadd] at h
      generalize (Finset.univ.filter fun i => Sum.inl i ∈ S).card = a at *
      generalize (Finset.univ.filter fun i => Sum.inr i ∈ S).card = b at *
      by_contra! hne
      obtain ⟨a', rfl⟩ := Nat.exists_eq_add_of_le (show 2 ≤ a by omega)
      obtain ⟨b', rfl⟩ := Nat.exists_eq_add_of_le (show 2 ≤ b by omega)
      have h5 : 2 + a' + (2 + b') + 1 ≤ (2 + a') * (2 + b') + 1 := by
        nlinarith [Nat.zero_le (a' * b')]
      have h6 := Nat.pow_le_pow_left h5 2
      nlinarith
    rcases hsmall with h | h
    · obtain ⟨o, ho⟩ := Finset.card_eq_one.1 h
      have hmem : ∀ i, Sum.inl i ∈ S → i = o := fun i hi => by
        have : i ∈ Finset.univ.filter fun i => Sum.inl i ∈ S := by simpa using hi
        rw [ho] at this; simpa using this
      refine star o fun k hk j hj => ?_
      have h2 : Sum.inr k ∈ S := (h1 k).2 fun h => hk (hmem k h)
      exact hmem j (hS.r j k (hsymm _ _ hj) h2)
    · obtain ⟨o, ho⟩ := Finset.card_eq_one.1 h
      have hmem : ∀ i, Sum.inr i ∈ S → i = o := fun i hi => by
        have : i ∈ Finset.univ.filter fun i => Sum.inr i ∈ S := by simpa using hi
        rw [ho] at this; simpa using this
      refine star o fun k hk j hj => ?_
      have h2 : Sum.inl k ∈ S := by
        by_contra h; exact hk (hmem k ((h1 k).2 h))
      exact hmem j (hS.l k j hj h2)

end NarainLattice
