import NarainLattice.Reduction

/-!
# One of the two reductions is indecomposable (Lemma `n5l3` of Section 7.2)

`Lv_indecomposable_or`: if `v, v' ∈ U_j` are independent, then `L_v` or `L_{v'}` is indecomposable.

The proof does not use ranks.  If `L_v` splits across `A ⊔ A'` and `L_{v'}` across `B ⊔ B'`, then
each of the four pieces contains a vector outside `N = L ∩ V'` (`exists_mem_Lv_not_Nsub`); from the
two pieces of `L_{v'}` one builds a vector of `N` whose part on `A` is again in `N`
(`restrict_mem_of_split`), and likewise with the roles exchanged.  These two vectors of `N` have
nonzero pairing, which contradicts the isotropy of `L`.
-/

open Module

namespace NarainLattice

section general

variable {κ : Type*} [Fintype κ]

open Classical in
theorem omega_restrict_left (A : Set κ) (x y : κ → ℤ × ℤ) :
    omega (restrict A x) y = omega x (restrict A y) := by
  simp only [omega]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h : i ∈ A <;> simp [restrict, h]

omit [Fintype κ] in
/-- Split across `A` iff split across the complement. -/
theorem SplitAcross.compl {L : Submodule ℤ (κ → ℤ × ℤ)} {A : Set κ} (h : SplitAcross L A) :
    SplitAcross L Aᶜ := by
  classical
  rw [splitAcross_iff] at h ⊢
  intro x hx
  convert L.sub_mem hx (h x hx) using 1
  funext i
  by_cases hi : i ∈ A <;> simp [restrict, hi]

end general

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- (F1) If `L_v` is split across `A`, the part of `L_v` on `A` is not contained in `N`: there is
a vector of `L` whose part on `V'` lies on the tori of `A` and whose component in `U_j` is a
nonzero multiple of `v`. -/
theorem exists_mem_Lv_not_Nsub {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (j : ι) (v : ℤ × ℤ) (hLv : IsPrimLagrangian (Lv L j v))
    (A : Set {i // i ≠ j}) (hA : A.Nonempty) (hs : SplitAcross (Lv L j v) A) :
    ∃ (x : {i // i ≠ j} → ℤ × ℤ) (c : ℤ), ext j x (c • v) ∈ L ∧ (∀ i ∉ A, x i = 0) ∧ c ≠ 0 := by
  classical
  by_contra hc
  push Not at hc
  -- every vector of `L_v` on `A` is in `N`
  have hN : ∀ x ∈ Lv L j v, (∀ i ∉ A, x i = 0) → ext j x 0 ∈ L := by
    rintro x ⟨k, hk, c, hx⟩ hsup
    have h0 := hc (k • x) c hx (fun i hi => by simp [hsup i hi])
    rw [h0, zero_smul] at hx
    refine hL.saturated k _ hk ?_
    rw [← ext_smul, smul_zero]
    exact hx
  rw [splitAcross_iff] at hs
  obtain ⟨a, ha⟩ := hA
  refine hi {i | ∃ h : i ≠ j, (⟨i, h⟩ : {i // i ≠ j}) ∈ A} ⟨a, a.2, ha⟩ ⟨j, by simp⟩
    ((splitAcross_iff _ _).2 fun l hl => ?_)
  suffices hsuf : ext j (restrict A (drop j l)) 0 ∈ L by
    convert hsuf using 1
    funext i
    by_cases h : i = j
    · subst h; simp [restrict]
    · by_cases h' : (⟨i, h⟩ : {i // i ≠ j}) ∈ A
      · simp [restrict, ext, h, h', drop]
      · simp [restrict, ext, h, h']
  refine hN _ ((hLv.mem_iff _).2 fun z hz => ?_) (fun i hi => by simp [restrict, hi])
  rw [omega_restrict_left]
  have h1 : omega (ext j (drop j l) (l j)) (ext j (restrict A z) 0) = 0 := by
    rw [ext_drop]
    exact hL.isotropic l hl _ (hN _ (hs z hz) (fun i hi => by simp [restrict, hi]))
  rw [omega_ext, pr_zero_right, add_zero] at h1
  exact h1

open Classical in
/-- If `L_v` is split across `A`, and `y`, `y'` come from vectors of `L` with components
`d v'`, `d' v'` in `U_j` (`v'` independent of `v`) and lie on `B` and off `B`, then the part on
`A` of `d y' - d' y ∈ N` is again in `N`. -/
theorem restrict_mem_of_split {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L) (j : ι)
    (v v' : ℤ × ℤ) (hvv : pr v v' ≠ 0) (A B : Set {i // i ≠ j})
    (hs : SplitAcross (Lv L j v) A) (y y' : {i // i ≠ j} → ℤ × ℤ) (d d' : ℤ)
    (hy : ext j y (d • v') ∈ L) (hy' : ext j y' (d' • v') ∈ L)
    (hsy : ∀ i ∉ B, y i = 0) (hsy' : ∀ i ∈ B, y' i = 0) (hd : d ≠ 0) :
    ext j (restrict A (d • y' - d' • y)) 0 ∈ L := by
  have hn : ext j (d • y' - d' • y) 0 ∈ L := by
    have := L.sub_mem (L.smul_mem d hy') (L.smul_mem d' hy)
    convert this using 1
    funext i
    by_cases h : i = j
    · subst h
      simp only [ext_self, Pi.sub_apply, Pi.smul_apply, smul_smul, mul_comm d d', sub_self]
    · simp [ext, h]
  rw [splitAcross_iff] at hs
  obtain ⟨k, hk, c, hc⟩ := hs _ (Nsub_le_Lv L j v hn)
  have h0 : omega (restrict A (d • y' - d' • y)) y = 0 := by
    simp only [omega]
    refine Finset.sum_eq_zero fun i _ => ?_
    by_cases hA : i ∈ A
    · by_cases hB : i ∈ B
      · simp [restrict, hA, hsy' i hB, pr]; ring
      · simp [restrict, hA, hsy i hB]
    · simp [restrict, hA]
  have h1 := hL.isotropic _ hc _ hy
  rw [omega_ext, omega_smul_left, h0, mul_zero, zero_add, pr_smul_left, pr_smul_right] at h1
  have hc0 : c = 0 := by
    rcases mul_eq_zero.1 h1 with h | h
    · exact h
    · exact absurd ((mul_eq_zero.1 h).resolve_left hd) hvv
  rw [hc0, zero_smul] at hc
  refine hL.saturated k _ hk ?_
  rw [← ext_smul, smul_zero]
  exact hc

/-- **Lemma `n5l3`**: if `v, v'` are independent, then `L_v` or `L_{v'}` is indecomposable. -/
theorem Lv_indecomposable_or {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (j : ι) (v v' : ℤ × ℤ) (hvv : pr v v' ≠ 0)
    (hLv : IsPrimLagrangian (Lv L j v)) (hLv' : IsPrimLagrangian (Lv L j v')) :
    Indecomposable (Lv L j v) ∨ Indecomposable (Lv L j v') := by
  classical
  by_contra hcon
  rw [not_or] at hcon
  obtain ⟨h1, h2⟩ := hcon
  simp only [Indecomposable, not_forall, not_not] at h1 h2
  obtain ⟨A, hA, hA', hsA⟩ := h1
  obtain ⟨B, hB, hB', hsB⟩ := h2
  obtain ⟨x, c, hx, hxs, hc⟩ := exists_mem_Lv_not_Nsub hL hi j v hLv A hA hsA
  obtain ⟨x', c', hx', hxs', hc'⟩ := exists_mem_Lv_not_Nsub hL hi j v hLv Aᶜ hA' hsA.compl
  obtain ⟨y, d, hy, hys, hd⟩ := exists_mem_Lv_not_Nsub hL hi j v' hLv' B hB hsB
  obtain ⟨y', d', hy', hys', hd'⟩ := exists_mem_Lv_not_Nsub hL hi j v' hLv' Bᶜ hB' hsB.compl
  have hxs'' : ∀ i ∈ A, x' i = 0 := fun i hi => hxs' i (by simpa using hi)
  have hys'' : ∀ i ∈ B, y' i = 0 := fun i hi => hys' i (by simpa using hi)
  have hvv' : pr v' v ≠ 0 := by rw [pr_comm]; exact neg_ne_zero.2 hvv
  have a12 := restrict_mem_of_split hL j v v' hvv A B hsA y y' d d' hy hy' hys hys'' hd
  have a13 := restrict_mem_of_split hL j v' v hvv' B A hsB x x' c c' hx hx' hxs hxs'' hc
  have e := hL.isotropic _ a12 _ a13
  rw [omega_ext, pr_zero_right, add_zero] at e
  have e2 : omega (restrict A (d • y' - d' • y)) (restrict B (c • x' - c' • x)) =
      d' * c' * omega y x := by
    simp only [omega, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    by_cases hiA : i ∈ A
    · by_cases hiB : i ∈ B
      · simp [restrict, hiA, hiB, hys'' i hiB, hxs'' i hiA, pr]; ring
      · simp [restrict, hiA, hiB, hys i hiB]
    · simp [restrict, hiA, hxs i hiA]
  have e3 := hL.isotropic _ hy _ hx
  rw [omega_ext, pr_smul_left, pr_smul_right] at e3
  rw [e2] at e
  have : d' * c' * (d * (c * pr v' v)) = 0 := by
    linear_combination -e + d' * c' * e3
  exact mul_ne_zero (mul_ne_zero hd' hc') (mul_ne_zero hd (mul_ne_zero hc hvv')) this

end NarainLattice
