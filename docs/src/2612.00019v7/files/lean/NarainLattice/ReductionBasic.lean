import NarainLattice.Covol

/-!
# Basic facts on the reductions `L_v` and on `N = L ∩ V'`

`L` is an indecomposable primitive Lagrangian, `j` a torus, `V' = ⨁_{i ≠ j} U_i`.

* `exists_pr_ne_zero` (F2): the projection of `L` to `U_j` has rank two.
* `Lv_isPrimLagrangian`: `L_v` is a primitive Lagrangian of `V'` (`v ≠ 0`).
* `finrank_Lker`: `{l ∈ L : π_j l ∥ v}` has rank `n - 1`, and it projects injectively into `L_v`.
* `not_Lv_le_Nsub`: `L_v ⊄ N`.
* `exists_mem_Lv_supported_not_mem_Nsub` (F1): if `L_v` splits across `A`, some vector of `L_v`
  supported on `A` is not in `N`.
-/

open Module Matrix

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [Fintype ι] in
theorem ext_zero_left (j : ι) (c : ℤ × ℤ) : ext j 0 c = Pi.single j c := by
  funext i
  by_cases h : i = j
  · subst h; simp
  · simp [ext, h]

omit [Fintype ι] in
theorem sub_ext_drop (j : ι) (l : ι → ℤ × ℤ) : l - ext j (drop j l) 0 = Pi.single j (l j) := by
  funext i
  by_cases h : i = j
  · subst h; simp
  · simp [ext, h, drop]

theorem card_ne (j : ι) : Fintype.card {i // i ≠ j} = Fintype.card ι - 1 := by
  rw [Fintype.card_subtype_compl, Fintype.card_subtype_eq]

/-- `drop j` as a linear map. -/
def dropL (j : ι) : (ι → ℤ × ℤ) →ₗ[ℤ] ({i // i ≠ j} → ℤ × ℤ) where
  toFun := drop j
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

omit [Fintype ι] [DecidableEq ι] in
@[simp] theorem dropL_apply (j : ι) (x : ι → ℤ × ℤ) : dropL j x = drop j x := rfl

/-- `x ↦ ⟨π_j x, v⟩`. -/
def prL (j : ι) (v : ℤ × ℤ) : (ι → ℤ × ℤ) →ₗ[ℤ] ℤ where
  toFun x := pr (x j) v
  map_add' x y := by simp only [Pi.add_apply, pr_add_left]
  map_smul' k x := by simp only [Pi.smul_apply, pr_smul_left, RingHom.id_apply, smul_eq_mul]

omit [Fintype ι] [DecidableEq ι] in
@[simp] theorem prL_apply (j : ι) (v : ℤ × ℤ) (x : ι → ℤ × ℤ) : prL j v x = pr (x j) v := rfl

/-- The vectors of `L` whose component in `U_j` is parallel to `v`. -/
def Lker (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) (v : ℤ × ℤ) : Submodule ℤ (ι → ℤ × ℤ) :=
  L ⊓ LinearMap.ker (prL j v)

omit [Fintype ι] [DecidableEq ι] in
theorem mem_Lker {L : Submodule ℤ (ι → ℤ × ℤ)} {j : ι} {v : ℤ × ℤ} {x : ι → ℤ × ℤ} :
    x ∈ Lker L j v ↔ x ∈ L ∧ pr (x j) v = 0 := by
  rw [Lker, Submodule.mem_inf, LinearMap.mem_ker, prL_apply]

omit [Fintype ι] in
/-- The projection to `V'` of a vector of `L` whose `U_j`-component is parallel to `v` lies in
`L_v`. -/
theorem drop_mem_Lv {L : Submodule ℤ (ι → ℤ × ℤ)} {j : ι} {v : ℤ × ℤ} (hv : v ≠ 0)
    {x : ι → ℤ × ℤ} (hx : x ∈ Lker L j v) : drop j x ∈ Lv L j v := by
  obtain ⟨hxL, hp⟩ := mem_Lker.1 hx
  rw [pr] at hp
  by_cases ha : v.1 = 0
  · have hb : v.2 ≠ 0 := by
      intro hb; exact hv (Prod.ext ha hb)
    refine ⟨v.2, hb, (x j).2, ?_⟩
    have e : v.2 • x j = (x j).2 • v := by
      ext
      · simp only [Prod.smul_fst, smul_eq_mul]; rw [ha] at hp ⊢; linarith
      · simp only [Prod.smul_snd, smul_eq_mul]; ring
    rw [← e, ext_smul, ext_drop]
    exact L.smul_mem _ hxL
  · refine ⟨v.1, ha, (x j).1, ?_⟩
    have e : v.1 • x j = (x j).1 • v := by
      ext
      · simp only [Prod.smul_fst, smul_eq_mul]; ring
      · simp only [Prod.smul_snd, smul_eq_mul]; linarith
    rw [← e, ext_smul, ext_drop]
    exact L.smul_mem _ hxL

/-- The projection to `V'` is injective on `L`. -/
theorem eq_zero_of_drop_eq_zero [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) {j : ι} {x : ι → ℤ × ℤ} (hx : x ∈ L)
    (h : drop j x = 0) : x = 0 := by
  have e : x = Pi.single j (x j) := by
    rw [← ext_zero_left, ← h, ext_drop]
  have := hL.eq_zero_of_single_mem hi j (x j) (e ▸ hx)
  rw [e, this, Pi.single_zero]

/-- (F2) The projection of `L` to `U_j` has rank two. -/
theorem exists_pr_ne_zero {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) :
    ∃ w₁ ∈ L, ∃ w₂ ∈ L, pr (w₁ j) (w₂ j) ≠ 0 := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 hn
  by_contra hcon
  push Not at hcon
  have h0 : ∀ w ∈ L, w j = 0 := by
    intro w hw
    apply hL.eq_zero_of_single_mem hi j
    rw [hL.mem_iff]
    intro y hy
    rw [omega_single_left]
    exact hcon w hw y hy
  have h1 : ((1, 0) : ℤ × ℤ) = 0 := by
    apply hL.eq_zero_of_single_mem hi j
    rw [hL.mem_iff]
    intro y hy
    rw [omega_single_left, h0 y hy, pr_zero_right]
  simp at h1

/-- Some vector of `L` has a component in `U_j` not parallel to `v`. -/
theorem exists_prL_ne_zero {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0) :
    ∃ w ∈ L, pr (w j) v ≠ 0 := by
  obtain ⟨w₁, hw₁, w₂, hw₂, hne⟩ := exists_pr_ne_zero hL hi hn j
  by_contra hcon
  push Not at hcon
  apply hne
  refine pr_eq_zero_of_parallel hv ?_ ?_
  · rw [pr_comm, hcon w₁ hw₁, neg_zero]
  · rw [pr_comm, hcon w₂ hw₂, neg_zero]

theorem Lv_isotropic {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : ∀ x ∈ L, ∀ y ∈ L, omega x y = 0)
    (j : ι) (v : ℤ × ℤ) : ∀ x ∈ Lv L j v, ∀ y ∈ Lv L j v, omega x y = 0 := by
  rintro x ⟨k, hk, c, hc⟩ y ⟨k', hk', c', hc'⟩
  have := hL _ hc _ hc'
  rw [omega_ext, omega_smul_left, omega_smul_right, pr_smul_left, pr_smul_right, pr_self,
    mul_zero, mul_zero, add_zero] at this
  exact (mul_eq_zero.1 ((mul_eq_zero.1 this).resolve_left hk)).resolve_left hk'

omit [Fintype ι] in
theorem Lv_saturated (L : Submodule ℤ (ι → ℤ × ℤ)) (j : ι) (v : ℤ × ℤ) (t : ℤ)
    (x : {i // i ≠ j} → ℤ × ℤ) (ht : t ≠ 0) (hx : t • x ∈ Lv L j v) : x ∈ Lv L j v := by
  obtain ⟨k, hk, c, hc⟩ := hx
  refine ⟨k * t, mul_ne_zero hk ht, c, ?_⟩
  rwa [← smul_smul]

/-- The ranks of `{l ∈ L : π_j l ∥ v}` and of `L_v` are `n - 1`. -/
theorem finrank_Lker_and_Lv {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0) :
    finrank ℤ (Lker L j v) = Fintype.card {i // i ≠ j} ∧
      finrank ℤ (Lv L j v) = Fintype.card {i // i ≠ j} := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 hn
  let g : L →ₗ[ℤ] ℤ := (prL j v).comp L.subtype
  have h1 := LinearMap.finrank_range_add_finrank_ker g
  have h2 : finrank ℤ (LinearMap.range g) ≤ 1 := by
    simpa using Submodule.finrank_le (LinearMap.range g)
  let i1 : LinearMap.ker g →ₗ[ℤ] Lker L j v :=
    LinearMap.codRestrict (Lker L j v) (L.subtype.comp (LinearMap.ker g).subtype)
      (fun x => mem_Lker.2 ⟨x.1.2, LinearMap.mem_ker.1 x.2⟩)
  have hi1 : Function.Injective i1 := by
    intro a b h
    have := congrArg Subtype.val h
    exact Subtype.ext (Subtype.ext this)
  let i2 : Lker L j v →ₗ[ℤ] Lv L j v :=
    LinearMap.codRestrict (Lv L j v) ((dropL j).comp (Lker L j v).subtype)
      (fun x => drop_mem_Lv hv x.2)
  have hi2 : Function.Injective i2 := by
    rw [injective_iff_map_eq_zero]
    intro a ha
    have : drop j (a : ι → ℤ × ℤ) = 0 := congrArg Subtype.val ha
    exact Subtype.ext (eq_zero_of_drop_eq_zero hL hi (mem_Lker.1 a.2).1 this)
  have h3 := LinearMap.finrank_le_finrank_of_injective hi1
  have h4 := LinearMap.finrank_le_finrank_of_injective hi2
  have h5 := finrank_le_of_isotropic (Lv L j v) (Lv_isotropic hL.isotropic j v)
  have h6 := card_ne j
  have h7 := hL.finrank_eq
  constructor <;> omega

theorem finrank_Lker {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0) :
    finrank ℤ (Lker L j v) = Fintype.card {i // i ≠ j} :=
  (finrank_Lker_and_Lv hL hi hn j hv).1

/-- **`L_v` is a primitive Lagrangian of `V'`.** -/
theorem Lv_isPrimLagrangian {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0) :
    IsPrimLagrangian (Lv L j v) where
  isotropic := Lv_isotropic hL.isotropic j v
  saturated := Lv_saturated L j v
  finrank_eq := (finrank_Lker_and_Lv hL hi hn j hv).2

/-- `L_v` is not contained in `N` (version with `L_v` primitive Lagrangian as a hypothesis). -/
theorem not_Lv_le_Nsub_of {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ}
    (hLv : IsPrimLagrangian (Lv L j v)) : ¬ (Lv L j v ≤ Nsub L j) := by
  have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 hn
  intro hle
  obtain ⟨w₁, hw₁, w₂, hw₂, hne⟩ := exists_pr_ne_zero hL hi hn j
  have h0 : ∀ l ∈ L, l j = 0 := by
    intro l hl
    have hd : drop j l ∈ Lv L j v := by
      rw [hLv.mem_iff]
      intro y hy
      have hyN : ext j y 0 ∈ L := hle hy
      have h1 := hL.isotropic l hl _ hyN
      have e := omega_ext j (drop j l) y (l j) 0
      rw [ext_drop] at e
      rw [e, pr_zero_right, add_zero] at h1
      exact h1
    have hN : ext j (drop j l) 0 ∈ L := hle hd
    have h2 := L.sub_mem hl hN
    rw [sub_ext_drop] at h2
    exact hL.eq_zero_of_single_mem hi j _ h2
  exact hne (by rw [h0 w₁ hw₁, pr_zero_left])

/-- **`L_v` is not contained in `N`.** -/
theorem not_Lv_le_Nsub {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι) {v : ℤ × ℤ} (hv : v ≠ 0) :
    ¬ (Lv L j v ≤ Nsub L j) :=
  not_Lv_le_Nsub_of hL hi hn j (Lv_isPrimLagrangian hL hi hn j hv)

omit [DecidableEq ι] in
theorem omega_restrict (A : Set ι) [DecidablePred (· ∈ A)] (x y : ι → ℤ × ℤ) :
    omega (restrict A x) y = omega x (restrict A y) := by
  simp only [omega]
  refine Finset.sum_congr rfl fun i _ => ?_
  by_cases h : i ∈ A <;> simp [restrict, h]

open Classical in
/-- (F1) If `L_v` splits across a nonempty set `A` of tori, then some vector of `L_v` supported
on `A` is not in `N`.  (`L_v` primitive Lagrangian is a hypothesis; it holds for `v ≠ 0`.) -/
theorem exists_mem_Lv_supported_not_mem_Nsub_of {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (j : ι) {v : ℤ × ℤ}
    (hLv : IsPrimLagrangian (Lv L j v)) (A : Set {i // i ≠ j}) (hA : A.Nonempty)
    (hs : SplitAcross (Lv L j v) A) :
    ∃ x ∈ Lv L j v, (∀ i ∉ A, x i = 0) ∧ x ∉ Nsub L j := by
  by_contra hcon
  push Not at hcon
  have hs' := (splitAcross_iff _ _).1 hs
  obtain ⟨a, ha⟩ := hA
  let A' : Set ι := {i | ∃ h : i ≠ j, (⟨i, h⟩ : {i // i ≠ j}) ∈ A}
  have hjA : j ∈ A'ᶜ := by
    show j ∉ A'
    rintro ⟨h, _⟩
    exact h rfl
  refine hi A' ⟨a.1, a.2, ha⟩ ⟨j, hjA⟩ ((splitAcross_iff _ _).2 fun l hl => ?_)
  have hmem : restrict A (drop j l) ∈ Lv L j v := by
    rw [hLv.mem_iff]
    intro y hy
    rw [omega_restrict]
    have hyN : ext j (restrict A y) 0 ∈ L :=
      hcon _ (hs' y hy) (fun i hi => by simp [restrict, hi])
    have h1 := hL.isotropic l hl _ hyN
    have e := omega_ext j (drop j l) (restrict A y) (l j) 0
    rw [ext_drop] at e
    rw [e, pr_zero_right, add_zero] at h1
    exact h1
  have hN : ext j (restrict A (drop j l)) 0 ∈ L :=
    hcon _ hmem (fun i hi => by simp [restrict, hi])
  convert hN using 1
  funext i
  by_cases h : i = j
  · subst h
    have : i ∉ A' := hjA
    simp [restrict, this]
  · have hiff : i ∈ A' ↔ (⟨i, h⟩ : {i // i ≠ j}) ∈ A :=
      ⟨fun ⟨_, h'⟩ => h', fun h' => ⟨h, h'⟩⟩
    by_cases hm : (⟨i, h⟩ : {i // i ≠ j}) ∈ A
    · simp [restrict, ext, h, drop, hm, hiff.2 hm]
    · have : i ∉ A' := fun h' => hm (hiff.1 h')
      simp [restrict, ext, h, hm, this]

open Classical in
/-- **(F1)** If `L_v` splits across a nonempty set `A` of tori, then some vector of `L_v` supported
on `A` is not in `N`. -/
theorem exists_mem_Lv_supported_not_mem_Nsub {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (hn : 2 ≤ Fintype.card ι) (j : ι)
    {v : ℤ × ℤ} (hv : v ≠ 0) (A : Set {i // i ≠ j}) (hA : A.Nonempty)
    (hs : SplitAcross (Lv L j v) A) :
    ∃ x ∈ Lv L j v, (∀ i ∉ A, x i = 0) ∧ x ∉ Nsub L j :=
  exists_mem_Lv_supported_not_mem_Nsub_of hL hi j (Lv_isPrimLagrangian hL hi hn j hv) A hA hs

end NarainLattice
