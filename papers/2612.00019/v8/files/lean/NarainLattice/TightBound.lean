import NarainLattice.Lemma4

/-!
# Lemma `n5l4` for a tight set of tori

Let `a` be a set of tori and `N_a = L ⊓ supportedOn a`.  The set `a` is *tight* if `N_a` has rank
`|a| - 1`.

* `exists_isB_colQ`, `card_bases_le_gramG_det`, `exists_ne_zero_of_not_swap` : the column matroid
  of a basis matrix of any sublattice `M` of `κ → ℤ × ℤ` (rank, bases and the Gram determinant,
  elements which cannot be exchanged).
* `tight_covolSq_ge_or_lines` : for a tight `a`, either `covol(N_a)² ≥ 2 |a| - 2`, or on every
  torus `i ∈ a` the components of the vectors of `N_a` lie on one line.
* `related_of_tight_lines` : in the second case any two tori of `a` are related.
* `tight_covolSq_ge_or_related` : both together.
-/

open Module Matrix

namespace NarainLattice

/-! ### The column matroid of a basis matrix -/

section Columns

variable {κ ρ : Type*} [Fintype ρ] [DecidableEq ρ] {M : Submodule ℤ (κ → ℤ × ℤ)}

theorem eq_zero_of_coordL_eq_zero (z : κ → ℤ × ℤ) (hz : ∀ c, coordL c z = 0) : z = 0 := by
  funext i
  ext
  · simpa using hz (i, true)
  · simpa using hz (i, false)

/-- The columns of a basis matrix have rank `card ρ`: there is a base. -/
theorem exists_isB_colQ [Fintype κ] [DecidableEq κ] (b : Basis ρ ℤ M) :
    ∃ B₀ : Finset (κ × Bool), IsB (colQ fun r => (b r : κ → ℤ × ℤ)) (Fintype.card ρ) B₀ := by
  classical
  set w : κ × Bool → ρ → ℚ := colQ fun r => (b r : κ → ℤ × ℤ) with hw
  obtain ⟨A, hA, hmax⟩ := Finset.exists_max_image
    (Finset.univ.filter fun A : Finset (κ × Bool) =>
      LinearIndepOn ℚ w (A : Set (κ × Bool))) Finset.card ⟨∅, by simp⟩
  have hA : LinearIndepOn ℚ w (A : Set (κ × Bool)) := (Finset.mem_filter.1 hA).2
  have hspan : ∀ e, w e ∈ Submodule.span ℚ (w '' (A : Set (κ × Bool))) := by
    intro e
    by_cases he : e ∈ A
    · exact Submodule.subset_span ⟨e, he, rfl⟩
    · by_contra hne
      have hins : LinearIndepOn ℚ w ((insert e A : Finset _) : Set (κ × Bool)) := by
        rw [Finset.coe_insert, linearIndepOn_insert (by exact_mod_cast he)]
        exact ⟨hA, hne⟩
      have := hmax (insert e A) (Finset.mem_filter.2 ⟨Finset.mem_univ _, hins⟩)
      rw [Finset.card_insert_of_notMem he] at this
      omega
  have htop : Submodule.span ℚ (w '' (A : Set (κ × Bool))) = ⊤ := by
    by_contra hne
    obtain ⟨z, hz, hz0, hzc⟩ :=
      exists_ne_zero_coordL_eq_zero b _ hne Set.univ (fun c _ => hspan c)
    exact hz0 (eq_zero_of_coordL_eq_zero z fun c => hzc c (Set.mem_univ c))
  refine ⟨A, ?_, hA⟩
  have := finrank_span_of_indep hA
  rw [htop, finrank_top, Module.finrank_fintype_fun_eq_card] at this
  exact this.symm

/-- The Gram determinant of a basis is at least the number of bases of the column matroid. -/
theorem card_bases_le_gramG_det [Fintype κ] [DecidableEq κ] (b : Basis ρ ℤ M)
    (B₀ : Finset (κ × Bool)) :
    ((basesIn (colQ fun r => (b r : κ → ℤ × ℤ)) (Fintype.card ρ) B₀ Finset.univ).card : ℤ) ≤
      (gramG fun r => (b r : κ → ℤ × ℤ)).det := by
  classical
  set β : ρ → κ → ℤ × ℤ := fun r => (b r : κ → ℤ × ℤ) with hβ
  set w : κ × Bool → ρ → ℚ := colQ β with hw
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
        have hRW : ((rMat β).submatrix id fun r => ((e r : A) : κ × Bool)).map
            (Int.castRingHom ℚ) = W := by
          ext r k
          simp [W, hw, colQ, rMat]
        intro h0
        have h1 := congrArg Matrix.det hRW
        rw [← RingHom.mapMatrix_apply, ← RingHom.map_det, h0, map_zero] at h1
        exact hW.ne_zero h1.symm)
  rw [← gramG_eq_rMat] at hCB
  exact hCB

/-- If `x ∈ B₀` cannot be exchanged with any column of `C`, some nonzero vector of the lattice has
zero coordinates in `C`. -/
theorem exists_ne_zero_of_not_swap [DecidableEq κ] (b : Basis ρ ℤ M) {B₀ : Finset (κ × Bool)}
    (hB₀ : IsB (colQ fun r => (b r : κ → ℤ × ℤ)) (Fintype.card ρ) B₀) {x : κ × Bool}
    (hx : x ∈ B₀) (C : Set (κ × Bool))
    (hC : ∀ c ∈ C, c ≠ x ∧
      ¬ Swap (colQ fun r => (b r : κ → ℤ × ℤ)) (Fintype.card ρ) B₀ x c) :
    ∃ z ∈ M, z ≠ 0 ∧ ∀ c ∈ C, coordL c z = 0 := by
  have hWne : Submodule.span ℚ ((colQ fun r => (b r : κ → ℤ × ℤ)) ''
      ((B₀.erase x : Finset _) : Set (κ × Bool))) ≠ ⊤ := by
    intro htop
    have := finrank_span_of_indep (A := B₀.erase x)
      (hB₀.2.mono (by exact_mod_cast Finset.erase_subset x B₀))
    rw [htop, finrank_top, Module.finrank_fintype_fun_eq_card, Finset.card_erase_of_mem hx,
      hB₀.1] at this
    have := Finset.card_pos.2 ⟨x, hx⟩
    have := hB₀.1
    omega
  exact exists_ne_zero_coordL_eq_zero b _ hWne C (fun c hc => by
    by_cases hcB : c ∈ B₀
    · exact Submodule.subset_span
        ⟨c, by exact_mod_cast Finset.mem_erase.2 ⟨(hC c hc).1, hcB⟩, rfl⟩
    · exact not_swap_span hB₀ hx hcB (hC c hc).2)

/-- A zero column: the coordinate vanishes on the lattice. -/
theorem coordL_eq_zero_of_colQ_eq_zero (b : Basis ρ ℤ M) (e : κ × Bool)
    (h : colQ (fun r => (b r : κ → ℤ × ℤ)) e = 0) (x : κ → ℤ × ℤ) (hx : x ∈ M) :
    coordL e x = 0 := by
  have h0 : ∀ r, coordL e (b r : κ → ℤ × ℤ) = 0 := fun r => by
    have := congrFun h r
    simpa [colQ] using this
  have hlin : (coordL e).comp M.subtype = 0 := b.ext fun r => h0 r
  exact congrArg (fun f : M →ₗ[ℤ] ℤ => f ⟨x, hx⟩) hlin

omit [Fintype ρ] [DecidableEq ρ] in
/-- A zero coordinate: the components on that torus lie on `ℤ e` or `ℤ f`. -/
theorem exists_line_of_coordL_eq_zero (M : Submodule ℤ (κ → ℤ × ℤ)) (i : κ) (s : Bool)
    (h : ∀ x ∈ M, coordL (i, s) x = 0) : ∃ v : ℤ × ℤ, v ≠ 0 ∧ ∀ x ∈ M, pr v (x i) = 0 := by
  cases s
  · refine ⟨(1, 0), by simp, fun x hx => ?_⟩
    have := h x hx
    rw [coordL_false] at this
    simp [pr, this]
  · refine ⟨(0, 1), by simp, fun x hx => ?_⟩
    have := h x hx
    rw [coordL_true] at this
    simp [pr, this]

end Columns

/-! ### Tight sets of tori -/

section Tight

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem omega_restrict_supp (A : Set ι) (inst : DecidablePred (· ∈ A))
    (x b : ι → ℤ × ℤ) (hb : b ∈ supportedOn A) : omega (@restrict ι A inst x) b = omega x b := by
  simp only [omega]
  refine Finset.sum_congr rfl fun k _ => ?_
  by_cases hk : k ∈ A
  · simp [restrict, hk]
  · rw [hb k hk]; simp

/-- If `L` contains a lattice on the tori of `A` of rank `|A|`, then `L` is split across `A`. -/
theorem restrict_mem_of_card_lt_finrank {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (A : Finset ι) (N' : Submodule ℤ (ι → ℤ × ℤ)) (hN'L : N' ≤ L)
    (hN'A : N' ≤ supportedOn (A : Set ι)) (hrk : A.card < finrank ℤ N' + 1)
    (inst : DecidablePred (· ∈ (A : Set ι))) (l : ι → ℤ × ℤ) (hl : l ∈ L) :
    @restrict ι (A : Set ι) inst l ∈ L := by
  by_contra hy
  set y := @restrict ι (A : Set ι) inst l with hydef
  have hyA : y ∈ supportedOn (A : Set ι) := fun k hk => by simp [hydef, restrict, hk]
  have hy0 : y ≠ 0 := by
    intro h; rw [h] at hy; exact hy L.zero_mem
  have hd : N' ⊓ Submodule.span ℤ {y} = ⊥ := by
    rw [eq_bot_iff]
    rintro z ⟨hz, hz'⟩
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hz'
    by_cases hk : k = 0
    · simp [hk]
    · exact absurd (hL.saturated k y hk (hN'L hz)) hy
  have h1 := finrank_sup_of_disjoint _ _ hd
  rw [← (LinearEquiv.toSpanNonzeroSingleton ℤ _ y hy0).finrank_eq, finrank_self] at h1
  have h2 := finrank_le_card_of_isotropic_of_le_supportedOn A
    (N' ⊔ Submodule.span ℤ {y})
    (sup_le hN'A ((Submodule.span_singleton_le_iff_mem _ _).2 hyA)) (by
      intro a' ha' b' hb'
      obtain ⟨a, ha, _, hk, rfl⟩ := Submodule.mem_sup.1 ha'
      obtain ⟨b, hb, _, hm, rfl⟩ := Submodule.mem_sup.1 hb'
      obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hk
      obtain ⟨m, rfl⟩ := Submodule.mem_span_singleton.1 hm
      have e1 : omega y b = 0 := by
        rw [hydef, omega_restrict_supp _ _ _ _ (hN'A hb)]
        exact hL.isotropic _ hl _ (hN'L hb)
      have e2 : omega y a = 0 := by
        rw [hydef, omega_restrict_supp _ _ _ _ (hN'A ha)]
        exact hL.isotropic _ hl _ (hN'L ha)
      rw [omega_add_left, omega_add_right, omega_add_right, omega_smul_left, omega_smul_right,
        omega_smul_left, omega_smul_right, omega_self, e1, omega_comm a y, e2,
        hL.isotropic a (hN'L ha) b (hN'L hb)]
      simp)
  omega

/-- For a tight `a` with at least two tori, `N_a` is not zero on any torus of `a`. -/
theorem exists_inf_supportedOn_apply_ne_zero {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) (h2 : 2 ≤ a.card) (i : ι)
    (hia : i ∈ a) : ∃ x ∈ L ⊓ supportedOn (a : Set ι), x i ≠ 0 := by
  classical
  by_contra! hc
  have hAcard : (a.erase i).card + 1 = a.card := by
    rw [Finset.card_erase_of_mem hia]; omega
  obtain ⟨k₀, hk₀⟩ : (a.erase i).Nonempty := Finset.card_pos.1 (by omega)
  have hsupp : L ⊓ supportedOn (a : Set ι) ≤ supportedOn ((a.erase i : Finset ι) : Set ι) := by
    intro x hx k hk
    by_cases hki : k = i
    · rw [hki]; exact hc x hx
    · exact hx.2 k (fun hka => hk
        (Finset.mem_coe.2 (Finset.mem_erase.2 ⟨hki, Finset.mem_coe.1 hka⟩)))
  refine hi ((a.erase i : Finset ι) : Set ι) ⟨k₀, hk₀⟩ ⟨i, by simp⟩
    ((splitAcross_iff _ _).2 fun l hl => ?_)
  exact restrict_mem_of_card_lt_finrank hL _ _ inf_le_left hsupp (by omega) _ l hl

private theorem bool_third' (t s s' : Bool) (h1 : t ≠ s) (h2 : s ≠ s') : t = s' := by
  cases t <;> cases s <;> cases s' <;> simp_all

/-- For any basis of `N_a`, `a` tight: the Gram determinant is at least `2 |a| - 2`, or on every
torus of `a` the components of the vectors of `N_a` lie on one of the lines `ℤ e_i`, `ℤ f_i`. -/
theorem tight_gramG_ge_or_lines {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) {ρ : Type*} [Fintype ρ] [DecidableEq ρ]
    (b : Basis ρ ℤ ↥(L ⊓ supportedOn (a : Set ι))) (ht : Fintype.card ρ + 1 = a.card) :
    2 * (a.card : ℤ) - 2 ≤ (gramG fun r => (b r : ι → ℤ × ℤ)).det ∨
      ∀ i ∈ a, ∃ v : ℤ × ℤ, v ≠ 0 ∧ ∀ x ∈ L ⊓ supportedOn (a : Set ι), pr v (x i) = 0 := by
  classical
  by_cases h1 : a.card ≤ 1
  · left
    have hpos := gramG_det_pos (fun r => (b r : ι → ℤ × ℤ))
      (b.linearIndependent.map' (Submodule.subtype _) (Submodule.ker_subtype _))
    have : (a.card : ℤ) ≤ 1 := by exact_mod_cast h1
    linarith
  have h2 : 2 ≤ a.card := by omega
  have : Nontrivial ι :=
    Fintype.one_lt_card_iff_nontrivial.1 (lt_of_lt_of_le h2 (Finset.card_le_univ a))
  have htf : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card := by
    rw [Module.finrank_eq_card_basis b]; exact ht
  obtain ⟨B₀, hB₀⟩ := exists_isB_colQ b
  have hsingle : ∀ z ∈ L ⊓ supportedOn (a : Set ι), ∀ i₀, (∀ k, k ≠ i₀ → z k = 0) → z = 0 := by
    intro z hz i₀ h
    have e : z = Pi.single i₀ (z i₀) := by
      funext k
      by_cases hk : k = i₀
      · rw [hk, Pi.single_eq_same]
      · rw [h k hk, Pi.single_eq_of_ne hk]
    have h0 := hL.eq_zero_of_single_mem hi i₀ (z i₀) (by rw [← e]; exact hz.1)
    rw [e, h0, Pi.single_zero]
  have hco : ∀ x ∈ B₀, ∃ y,
      Swap (colQ fun r => (b r : ι → ℤ × ℤ)) (Fintype.card ρ) B₀ x y := by
    intro x hx
    by_contra! hns
    obtain ⟨z, hz, hz0, hzc⟩ :=
      exists_ne_zero_of_not_swap b hB₀ hx {c | c ≠ x} (fun c hc => ⟨hc, hns c⟩)
    refine hz0 (hsingle z hz x.1 fun k hk => ?_)
    ext
    · simpa using hzc (k, true) (fun h => hk (congrArg Prod.fst h))
    · simpa using hzc (k, false) (fun h => hk (congrArg Prod.fst h))
  rcases two_mul_le_card_bases_or hB₀ hco with hbig | ⟨S, hScard, hSz⟩
  · left
    have hCB := card_bases_le_gramG_det b B₀
    have h2' : (2 * Fintype.card ρ : ℤ) ≤ ((basesIn (colQ fun r => (b r : ι → ℤ × ℤ))
        (Fintype.card ρ) B₀ Finset.univ).card : ℤ) := by exact_mod_cast hbig
    have h3 : (Fintype.card ρ : ℤ) + 1 = a.card := by exact_mod_cast ht
    linarith
  · right
    have hzero : ∀ e ∉ S, ∀ x ∈ L ⊓ supportedOn (a : Set ι), coordL e x = 0 :=
      fun e he x hx => coordL_eq_zero_of_colQ_eq_zero b e (hSz e he) x hx
    have hinj : Set.InjOn Prod.fst
        ((Sᶜ.filter fun e => e.1 ∈ a : Finset (ι × Bool)) : Set (ι × Bool)) := by
      rintro ⟨i, s⟩ he ⟨i', s'⟩ he' hfst
      by_contra hne
      have he := Finset.mem_filter.1 (Finset.mem_coe.1 he)
      have he' := Finset.mem_filter.1 (Finset.mem_coe.1 he')
      have hS1 : (i, s) ∉ S := by simpa using he.1
      have hS2 : (i', s') ∉ S := by simpa using he'.1
      have hfst : i = i' := hfst
      subst hfst
      have hss : s ≠ s' := fun h => hne (by rw [h])
      obtain ⟨x, hx, hxi⟩ := exists_inf_supportedOn_apply_ne_zero hL hi a htf h2 i he.2
      have k1 := hzero _ hS1 x hx
      have k2 := hzero _ hS2 x hx
      have key : ∀ t, coordL (i, t) x = 0 := by
        intro t
        by_cases ht' : t = s
        · rw [ht']; exact k1
        · rw [bool_third' t s s' ht' hss]; exact k2
      apply hxi
      ext
      · simpa using key true
      · simpa using key false
    have hZ : a.card ≤ (Sᶜ.filter fun e => e.1 ∈ a).card := by
      have hsplit := Finset.card_filter_add_card_filter_not (s := Sᶜ)
        (fun e : ι × Bool => e.1 ∈ a)
      have hsub : (Sᶜ.filter fun e => ¬ e.1 ∈ a) ⊆ aᶜ ×ˢ (Finset.univ : Finset Bool) := by
        intro e he
        have := (Finset.mem_filter.1 he).2
        simp [this]
      have hc := Finset.card_le_card hsub
      rw [Finset.card_product, Finset.card_compl, Finset.card_univ, Fintype.card_bool] at hc
      have hSc : (Sᶜ).card = Fintype.card ι * 2 - S.card := by
        rw [Finset.card_compl, Fintype.card_prod, Fintype.card_bool]
      have := Finset.card_le_univ a
      omega
    have himg : (Sᶜ.filter fun e => e.1 ∈ a).image Prod.fst = a := by
      apply Finset.eq_of_subset_of_card_le
      · intro i hi'
        obtain ⟨e, he, rfl⟩ := Finset.mem_image.1 hi'
        exact (Finset.mem_filter.1 he).2
      · rw [Finset.card_image_of_injOn hinj]; exact hZ
    intro i hia
    have hi' : i ∈ (Sᶜ.filter fun e => e.1 ∈ a).image Prod.fst := by rw [himg]; exact hia
    obtain ⟨⟨i', s⟩, he, hii⟩ := Finset.mem_image.1 hi'
    have hii : i' = i := hii
    subst hii
    have he : (i', s) ∉ S := by simpa using (Finset.mem_filter.1 he).1
    exact exists_line_of_coordL_eq_zero _ i' s (hzero _ he)

/-- **Lemma `n5l4` for a tight set.**  If `N_a = L ∩ V_a` has rank `|a| - 1`, then
`covol(N_a)² ≥ 2 |a| - 2`, or on every torus of `a` the components of the vectors of `N_a` lie on
one line. -/
theorem tight_covolSq_ge_or_lines {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) :
    2 * (a.card : ℤ) - 2 ≤ covolSq (L ⊓ supportedOn (a : Set ι)) ∨
      ∀ i ∈ a, ∃ v : ℤ × ℤ, v ≠ 0 ∧ ∀ x ∈ L ⊓ supportedOn (a : Set ι), pr v (x i) = 0 := by
  classical
  rw [covolSq_eq (Module.Free.chooseBasis ℤ ↥(L ⊓ supportedOn (a : Set ι)))]
  refine tight_gramG_ge_or_lines hL hi a _ ?_
  rw [← Module.finrank_eq_card_chooseBasisIndex]
  exact ht

private theorem eq_zero_of_pr_of_inner' {v u : ℤ × ℤ} (hv : v ≠ 0) (h1 : pr v u = 0)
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

/-- If `a` is tight and on every torus of `a` the components of the vectors of `N_a` lie on one
line, then any two tori of `a` are related in `L`. -/
theorem related_of_tight_lines {L : Submodule ℤ (ι → ℤ × ℤ)} (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    (h : ∀ i ∈ a, ∃ v : ℤ × ℤ, v ≠ 0 ∧ ∀ x ∈ L ⊓ supportedOn (a : Set ι), pr v (x i) = 0)
    (i : ι) (hia : i ∈ a) (k : ι) (hka : k ∈ a) (hik : i ≠ k) : Related L i k := by
  classical
  choose! v hv hvN using h
  let φ : ↥(L ⊓ supportedOn (a : Set ι)) →ₗ[ℤ] ({t // t ∈ (a.erase i).erase k} → ℤ) :=
    { toFun := fun x t => (v t.1).1 * (x.1 t.1).1 + (v t.1).2 * (x.1 t.1).2
      map_add' := fun x y => by
        funext t
        simp only [Submodule.coe_add, Pi.add_apply, Prod.fst_add, Prod.snd_add]
        ring
      map_smul' := fun c x => by
        funext t
        simp only [Submodule.coe_smul, Pi.smul_apply, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
          RingHom.id_apply]
        ring }
  have hrn := LinearMap.finrank_range_add_finrank_ker φ
  have hK : Fintype.card {t // t ∈ (a.erase i).erase k} + 2 = a.card := by
    have h2 : k ∈ a.erase i := Finset.mem_erase.2 ⟨Ne.symm hik, hka⟩
    rw [Fintype.card_coe, Finset.card_erase_of_mem h2, Finset.card_erase_of_mem hia]
    have := Finset.card_pos.2 ⟨k, h2⟩
    rw [Finset.card_erase_of_mem hia] at this
    omega
  have hr : finrank ℤ (LinearMap.range φ) ≤ Fintype.card {t // t ∈ (a.erase i).erase k} := by
    have := Submodule.finrank_le (LinearMap.range φ)
    rwa [Module.finrank_fintype_fun_eq_card] at this
  have hker : LinearMap.ker φ ≠ ⊥ := by
    intro hb
    rw [hb, finrank_bot] at hrn
    omega
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hker
  have hφ : ∀ t : {t // t ∈ (a.erase i).erase k},
      (v t.1).1 * (x.1 t.1).1 + (v t.1).2 * (x.1 t.1).2 = 0 :=
    fun t => congrFun (LinearMap.mem_ker.1 hx) t
  refine ⟨x.1, x.2.1, fun h0 => hx0 (Subtype.ext h0), fun t hti htk => ?_⟩
  by_cases hta : t ∈ a
  · exact eq_zero_of_pr_of_inner' (hv t hta) (hvN t hta x.1 x.2)
      (hφ ⟨t, Finset.mem_erase.2 ⟨htk, Finset.mem_erase.2 ⟨hti, hta⟩⟩⟩)
  · exact x.2.2 t (fun h => hta (Finset.mem_coe.1 h))

/-- **Lemma `n5l4` for a tight set**, with the relations: `covol(N_a)² ≥ 2 |a| - 2`, or any two
tori of `a` are related in `L`. -/
theorem tight_covolSq_ge_or_related {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card) :
    2 * (a.card : ℤ) - 2 ≤ covolSq (L ⊓ supportedOn (a : Set ι)) ∨
      ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k := by
  rcases tight_covolSq_ge_or_lines hL hi a ht with h | h
  · exact Or.inl h
  · exact Or.inr fun i hia k hka hik => related_of_tight_lines a ht h i hia k hka hik

end Tight

end NarainLattice
