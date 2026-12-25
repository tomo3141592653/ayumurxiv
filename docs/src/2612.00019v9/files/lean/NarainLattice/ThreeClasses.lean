import NarainLattice.NoSingle
import NarainLattice.TightBound
import NarainLattice.CutGram
import NarainLattice.Ineq
import NarainLattice.ReductionBasic

/-!
# Three or more classes, one of them with at least two tori (Theorem C2(a))

`three_classes`: let `a` be a class with `s ≥ 2` tori and let two tori of `b = aᶜ` be unrelated
(`m = |b|`).  Then `m ≥ 3` and `H(L)² ≥ s² m² + 4 s (m - 1)`; `three_classes_gt`: this is
`> (2n - 3)²`.

* `satur M` : the primitive closure of a sublattice.
* `related_of_line_part` : if `l ∈ L` lies on the lines `ℤ v_i` on a class `a` with
  `∑ h_i β_i ≠ 0`, and outside `a` it is supported on one torus `i₁`, then `i₁` is related to a
  torus of `a`.
* `sq_card_le_covolSq_sup_span` : `m² ≤ covol(N_b ⊕ ℤ π_b(l₀))²` for `b = aᶜ` tight: the primitive
  closure of `N_b ⊕ ℤ π_b(l₀)` is a primitive Lagrangian on `b` with no vector in a single torus
  (`NoSingle.lean`).
* `compl_tight_of_class`, `compl_bounds` : `b` is tight, `m ≥ 3`, `covol(N_b)² ≥ 2m - 2`.
* `exists_adapted_cut_pair` : `L = N_a ⊕ N_b ⊕ ℤ l₀ ⊕ ℤ w₂` with `g(l₀) = 0`, `g(w₂) = γ ≠ 0`.
* `normSq_cut_ge` : with `A_a(l₀) = c t` (`t` real) and `A_a(w₂) = c q`, the cut formula of
  `CutGram.lean` gives `H² ≥ |c|² ((Im q)² |A_b(l₀)|² - 2 (Im q) t Im(A_b(w₂) conj A_b(l₀)))`.
  Here `Im q = γ S_a`, `|c|² = X_a²`, `|A_b(l₀)|² = covol(N_b ⊕ ℤ π_b(l₀))²` and the last
  imaginary part is `-covol(N_b)² γ t`.  (The paper expands `det(P_a + P_b)`; the formula
  `covol(N_a)² = X_a² S_a` is not needed, only `X_a² S_a ≥ s` and `X_a² S_a² ≥ s²`.)
-/

open Module

namespace NarainLattice

/-! ### The primitive closure -/

section satur

variable {κ : Type*}

/-- The primitive closure of a sublattice. -/
def satur (M : Submodule ℤ (κ → ℤ × ℤ)) : Submodule ℤ (κ → ℤ × ℤ) where
  carrier := {x | ∃ k : ℤ, k ≠ 0 ∧ k • x ∈ M}
  add_mem' := by
    rintro x y ⟨k, hk, hx⟩ ⟨k', hk', hy⟩
    refine ⟨k * k', mul_ne_zero hk hk', ?_⟩
    have := M.add_mem (M.smul_mem k' hx) (M.smul_mem k hy)
    have e : (k * k') • (x + y) = k' • (k • x) + k • (k' • y) := by
      rw [smul_add, smul_smul, smul_smul, mul_comm k' k]
    rw [e]; exact this
  zero_mem' := ⟨1, one_ne_zero, by simp⟩
  smul_mem' := by
    rintro c x ⟨k, hk, hx⟩
    refine ⟨k, hk, ?_⟩
    rw [smul_comm]; exact M.smul_mem c hx

theorem mem_satur {M : Submodule ℤ (κ → ℤ × ℤ)} {x : κ → ℤ × ℤ} :
    x ∈ satur M ↔ ∃ k : ℤ, k ≠ 0 ∧ k • x ∈ M := Iff.rfl

theorem le_satur (M : Submodule ℤ (κ → ℤ × ℤ)) : M ≤ satur M :=
  fun x hx => ⟨1, one_ne_zero, by rwa [one_smul]⟩

theorem satur_saturated (M : Submodule ℤ (κ → ℤ × ℤ)) (k : ℤ) (x : κ → ℤ × ℤ) (hk : k ≠ 0)
    (hx : k • x ∈ satur M) : x ∈ satur M := by
  obtain ⟨c, hc, h⟩ := hx
  exact ⟨c * k, mul_ne_zero hc hk, by rwa [mul_smul]⟩

theorem satur_le_supportedOn {M : Submodule ℤ (κ → ℤ × ℤ)} {A : Set κ} (h : M ≤ supportedOn A) :
    satur M ≤ supportedOn A := by
  rintro x ⟨k, hk, hx⟩ i hi
  have h1 : k • x i = 0 := h hx i hi
  exact (smul_eq_zero.1 h1).resolve_left hk

theorem satur_isotropic [Fintype κ] {M : Submodule ℤ (κ → ℤ × ℤ)}
    (h : ∀ x ∈ M, ∀ y ∈ M, omega x y = 0) : ∀ x ∈ satur M, ∀ y ∈ satur M, omega x y = 0 := by
  rintro x ⟨k, hk, hx⟩ y ⟨k', hk', hy⟩
  have := h _ hx _ hy
  rw [omega_smul_left, omega_smul_right] at this
  exact (mul_eq_zero.1 ((mul_eq_zero.1 this).resolve_left hk)).resolve_left hk'

end satur

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### A vector on the lines of a class, supported on one more torus -/

omit [Fintype ι] in
/-- Let `{∑ y_i v_i : h · y = 0} ⊂ L` on the tori of `a`.  If `l ∈ L` lies on the lines `ℤ v_i`
on `a`, with `∑ h_i β_i ≠ 0`, and outside `a` it is supported on the torus `i₁`, then `i₁` is
related to `k₀ ∈ a`. -/
theorem related_of_line_part {L : Submodule ℤ (ι → ℤ × ℤ)} (a : Finset ι) (v : ι → ℤ × ℤ)
    (h : ι → ℤ) (k₀ : ι) (hk₀a : k₀ ∈ a) (hv : v k₀ ≠ 0)
    (hP : ∀ y : ι → ℤ, (∀ i ∉ a, y i = 0) → ∑ i ∈ a, h i * y i = 0 → (fun i => y i • v i) ∈ L)
    {l : ι → ℤ × ℤ} (hl : l ∈ L) (β : ι → ℤ) (hβ : ∀ i ∈ a, l i = β i • v i)
    (hT : ∑ i ∈ a, h i * β i ≠ 0) (i₁ : ι) (hsup : ∀ k, k ∉ a → k ≠ i₁ → l k = 0) :
    Related L k₀ i₁ := by
  classical
  set T := ∑ i ∈ a, h i * β i with hTdef
  let y : ι → ℤ := fun i => if i ∈ a then h k₀ * β i - (if i = k₀ then T else 0) else 0
  have hy0 : ∀ i ∉ a, y i = 0 := fun i hi => by simp [y, hi]
  have hys : ∑ i ∈ a, h i * y i = 0 := by
    have e : ∀ i ∈ a, h i * y i = h k₀ * (h i * β i) - (if i = k₀ then h k₀ * T else 0) := by
      intro i hia
      simp only [y, hia, ↓reduceIte]
      split_ifs with e
      · rw [e]; ring
      · ring
    rw [Finset.sum_congr rfl e, Finset.sum_sub_distrib, ← Finset.mul_sum]
    simp [hk₀a, hTdef]
  have hz := L.sub_mem (L.smul_mem (h k₀) hl) (hP y hy0 hys)
  refine ⟨_, hz, ?_, ?_⟩
  · intro h0
    have h1 := congrFun h0 k₀
    have e : (h k₀ • l - fun i => y i • v i) k₀ = T • v k₀ := by
      show h k₀ • l k₀ - y k₀ • v k₀ = _
      rw [hβ k₀ hk₀a, smul_smul, ← sub_smul]
      congr 1
      simp [y, hk₀a]
    rw [e] at h1
    exact smul_ne_zero hT hv h1
  · intro j hj1 hj2
    show h k₀ • l j - y j • v j = 0
    by_cases hja : j ∈ a
    · rw [hβ j hja, smul_smul, ← sub_smul]
      have : h k₀ * β j - y j = 0 := by simp [y, hja, hj1]
      rw [this, zero_smul]
    · rw [hsup j hja hj2, hy0 j hja, smul_zero, zero_smul, sub_zero]

/-! ### The lattice `N_b ⊕ ℤ π_b(l₀)` -/

omit [Fintype ι] [DecidableEq ι] in
theorem card_subtype_coe_set (s : Finset ι) [Fintype {i // i ∈ (s : Set ι)}] :
    Fintype.card {i // i ∈ (s : Set ι)} = s.card :=
  (Fintype.card_congr (Equiv.subtypeEquivRight fun _ => Finset.mem_coe)).trans
    (Fintype.card_coe s)

omit [DecidableEq ι] in
private theorem omega_restrict_of_mem (A : Set ι) [DecidablePred (· ∈ A)]
    (x y : ι → ℤ × ℤ) (hy : y ∈ supportedOn A) : omega (restrict A x) y = omega x y := by
  simp only [omega]
  refine Finset.sum_congr rfl fun k _ => ?_
  by_cases hk : k ∈ A
  · simp [restrict, hk]
  · rw [hy k hk]; simp

/-- **`H(L'_b) ≥ m`.**  Let `b = aᶜ` be tight (`m = |b|`), let `{∑ y_i v_i : h · y = 0} ⊂ L` on
the tori of `a`, let no torus outside `a` be related to `k₀ ∈ a`, and let `l₀ ∈ L` lie on the
lines `ℤ v_i` on `a` with `∑ h_i β_i ≠ 0`.  Then `m² ≤ covol(N_b ⊕ ℤ π_b(l₀))²`. -/
theorem sq_card_le_covolSq_sup_span {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card)
    (v : ι → ℤ × ℤ) (h : ι → ℤ) (k₀ : ι) (hk₀a : k₀ ∈ a) (hv : v k₀ ≠ 0)
    (hP : ∀ y : ι → ℤ, (∀ i ∉ a, y i = 0) → ∑ i ∈ a, h i * y i = 0 → (fun i => y i • v i) ∈ L)
    (hnr : ∀ i ∉ a, ¬ Related L k₀ i)
    (l₀ : ι → ℤ × ℤ) (hl₀ : l₀ ∈ L) (β₀ : ι → ℤ) (hβ₀ : ∀ i ∈ a, l₀ i = β₀ i • v i)
    (ht₀ : ∑ i ∈ a, h i * β₀ i ≠ 0) :
    (aᶜ.card : ℤ) ^ 2 ≤ covolSq ((L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) ⊔
        Submodule.span ℤ {restrict ((aᶜ : Finset ι) : Set ι) l₀}) := by
  classical
  set B : Set ι := ((aᶜ : Finset ι) : Set ι) with hBdef
  have hB : ∀ i, i ∈ B ↔ i ∉ a := fun i => by simp [hBdef]
  set Nb := L ⊓ supportedOn B with hNb
  set p := restrict B l₀ with hp
  have hpB : p ∈ supportedOn B := fun k hk => by simp [hp, restrict, hk]
  have hpk : ∀ k, k ∉ a → p k = l₀ k := fun k hk => by
    simp [hp, restrict, (hB k).2 hk]
  obtain ⟨i₁, hi₁⟩ : (aᶜ : Finset ι).Nonempty := Finset.card_pos.1 (by omega)
  have hi₁a : i₁ ∉ a := by simpa using hi₁
  have : Nontrivial ι := nontrivial_of_ne k₀ i₁ (fun e => hi₁a (e ▸ hk₀a))
  -- no `ν + c₀ π_b(l₀)`, `c₀ ≠ 0`, is supported on a single torus
  have F : ∀ ν ∈ Nb, ∀ c₀ : ℤ, c₀ ≠ 0 → ∀ i', i' ∉ a →
      (∀ k, k ∉ a → k ≠ i' → (ν + c₀ • p) k = 0) → False := by
    intro ν hν c₀ hc₀ i' hi' hs
    refine hnr i' hi' (related_of_line_part a v h k₀ hk₀a hv hP (l := ν + c₀ • l₀)
      (L.add_mem hν.1 (L.smul_mem _ hl₀)) (fun i => c₀ * β₀ i) ?_ ?_ i' ?_)
    · intro i hia
      have h0 : ν i = 0 := hν.2 i (fun hiB => (hB i).1 hiB hia)
      show ν i + c₀ • l₀ i = (c₀ * β₀ i) • v i
      rw [h0, zero_add, hβ₀ i hia, smul_smul]
    · have e : ∑ i ∈ a, h i * (c₀ * β₀ i) = c₀ * ∑ i ∈ a, h i * β₀ i := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring
      rw [e]; exact mul_ne_zero hc₀ ht₀
    · intro k hk hki
      have h1 : ν k + c₀ • p k = 0 := hs k hk hki
      rw [hpk k hk] at h1
      exact h1
  have hkp : ∀ k : ℤ, k ≠ 0 → k • p ∉ Nb := by
    intro k hk hmem
    refine F (k • p) hmem (-k) (neg_ne_zero.2 hk) i₁ hi₁a fun j _ _ => ?_
    rw [neg_smul, add_neg_cancel]; rfl
  have hp0 : p ≠ 0 := by
    intro h0
    exact hkp 1 one_ne_zero (by rw [h0, smul_zero]; exact Nb.zero_mem)
  set M := Nb ⊔ Submodule.span ℤ {p} with hM
  have hMB : M ≤ supportedOn B :=
    sup_le inf_le_right ((Submodule.span_singleton_le_iff_mem _ _).2 hpB)
  -- the rank of `M`
  have hd : Nb ⊓ Submodule.span ℤ {p} = ⊥ := by
    rw [eq_bot_iff]
    rintro z ⟨hz, hz'⟩
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hz'
    by_cases hk : k = 0
    · simp [hk]
    · exact absurd hz (hkp k hk)
  have hrM : finrank ℤ M = aᶜ.card := by
    have h1 := finrank_sup_of_disjoint _ _ hd
    rw [← (LinearEquiv.toSpanNonzeroSingleton ℤ _ p hp0).finrank_eq, finrank_self] at h1
    rw [hM, h1]; exact ht
  -- `M` is isotropic
  have hMiso : ∀ x ∈ M, ∀ y ∈ M, omega x y = 0 := by
    intro x' hx' y' hy'
    obtain ⟨x, hx, _, hk, rfl⟩ := Submodule.mem_sup.1 hx'
    obtain ⟨y, hy, _, hm, rfl⟩ := Submodule.mem_sup.1 hy'
    obtain ⟨k, rfl⟩ := Submodule.mem_span_singleton.1 hk
    obtain ⟨m, rfl⟩ := Submodule.mem_span_singleton.1 hm
    have e1 : omega p y = 0 := by
      rw [hp, omega_restrict_of_mem _ _ _ hy.2]
      exact hL.isotropic _ hl₀ _ hy.1
    have e2 : omega p x = 0 := by
      rw [hp, omega_restrict_of_mem _ _ _ hx.2]
      exact hL.isotropic _ hl₀ _ hx.1
    rw [omega_add_left, omega_add_right, omega_add_right, omega_smul_left, omega_smul_right,
      omega_smul_left, omega_smul_right, omega_self, e1, omega_comm x p, e2,
      hL.isotropic x hx.1 y hy.1]
    simp
  -- the primitive closure
  have hKB : satur M ≤ supportedOn B := satur_le_supportedOn hMB
  have hKiso := satur_isotropic hMiso
  have hrK : finrank ℤ ↥(satur M) = aᶜ.card := by
    have h1 := finrank_le_card_of_isotropic_of_le_supportedOn (aᶜ : Finset ι) (satur M) hKB hKiso
    have h2 := Submodule.finrank_mono (le_satur M)
    rw [hrM] at h2
    omega
  have hcard : ∀ inst : Fintype {i // i ∈ B}, @Fintype.card {i // i ∈ B} inst = aᶜ.card :=
    fun inst => @card_subtype_coe_set ι (aᶜ : Finset ι) inst
  -- no vector of `K` in a single torus
  have hns : NoSingle (satur M) := by
    intro i x hx hsing
    obtain ⟨c, hc, hcx⟩ := hx
    obtain ⟨ν, hν, z, hz, hsum⟩ := Submodule.mem_sup.1 hcx
    obtain ⟨c₀, rfl⟩ := Submodule.mem_span_singleton.1 hz
    have hxB : x ∈ supportedOn B := hKB ⟨c, hc, hcx⟩
    by_cases hc₀ : c₀ = 0
    · have hxL : x ∈ L := by
        refine hL.saturated c x hc ?_
        rw [← hsum, hc₀, zero_smul, add_zero]; exact hν.1
      have hx1 : x = Pi.single i (x i) := by
        funext k
        by_cases hk : k = i
        · subst hk; simp
        · rw [hsing k hk, Pi.single_eq_of_ne hk]
      have h0 := hL.eq_zero_of_single_mem hi i (x i) (hx1 ▸ hxL)
      rw [hx1, h0, Pi.single_zero]
    · by_cases hia : i ∈ a
      · funext k
        by_cases hk : k = i
        · rw [hk]; exact hxB i (fun hiB => (hB i).1 hiB hia)
        · exact hsing k hk
      · exfalso
        refine F ν hν c₀ hc₀ i hia fun k _ hki => ?_
        rw [hsum]
        show c • x k = 0
        rw [hsing k hki, smul_zero]
  have h1 := card_sq_le_covolSq_of_noSingle_of_le_supportedOn B (satur M) hKB hKiso
    (satur_saturated M) (hrK.trans (hcard _).symm) hns
  rw [hcard] at h1
  exact le_trans h1 (covolSq_le_of_le (le_satur M) (by rw [hrM, hrK]))

/-! ### The complement of a class -/

/-- **The complement of a class is tight.**  If on the tori of `a` the pairings `⟨l_i, v_i⟩` of the
vectors of `L` are `g(l) h_i` (Lemma P), then `N_b = L ∩ V_b`, `b = aᶜ`, has rank `|b| - 1`. -/
theorem compl_tight_of_class {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) (hne : a ≠ Finset.univ) (u v : ι → ℤ × ℤ)
    (h : ι → ℤ) (huv : ∀ i, pr (u i) (v i) = 1) (k₀ : ι) (hk₀a : k₀ ∈ a) (hk₀ : h k₀ ≠ 0)
    (hg : ∀ l ∈ L, ∃ g : ℤ, ∀ i ∈ a, pr (l i) (v i) = g * h i) :
    finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card := by
  classical
  set B : Set ι := ((aᶜ : Finset ι) : Set ι) with hBdef
  have hB : ∀ i, i ∈ B ↔ i ∉ a := fun i => by simp [hBdef]
  let ψ : L →ₗ[ℤ] ℤ × ({i // i ∈ a} → ℤ) :=
    { toFun := fun l => (pr ((l : ι → ℤ × ℤ) k₀) (v k₀),
        fun i : {i // i ∈ a} => pr (u i) ((l : ι → ℤ × ℤ) i))
      map_add' := by
        intro x y
        refine Prod.ext ?_ (funext fun i => ?_)
        · exact pr_add_left _ _ _
        · exact pr_add_right _ _ _
      map_smul' := by
        intro c x
        refine Prod.ext ?_ (funext fun i => ?_)
        · exact pr_smul_left _ _ _
        · exact pr_smul_right _ _ _ }
  have h1 := LinearMap.finrank_range_add_finrank_ker ψ
  have h2 : finrank ℤ (LinearMap.range ψ) ≤ 1 + a.card := by
    have := Submodule.finrank_le (LinearMap.range ψ)
    simpa [Module.finrank_prod, Module.finrank_pi] using this
  have hker : ∀ x : LinearMap.ker ψ, ((x : L) : ι → ℤ × ℤ) ∈ L ⊓ supportedOn B := by
    intro x
    refine ⟨x.1.2, fun i hiB => ?_⟩
    have hia : i ∈ a := by
      by_contra hia; exact hiB ((hB i).2 hia)
    have hx := LinearMap.mem_ker.1 x.2
    have hx1 : pr (((x : L) : ι → ℤ × ℤ) k₀) (v k₀) = 0 := congrArg Prod.fst hx
    have hx2 : pr (u i) (((x : L) : ι → ℤ × ℤ) i) = 0 :=
      congrFun (congrArg Prod.snd hx) ⟨i, hia⟩
    obtain ⟨g, hg⟩ := hg _ x.1.2
    have hg0 : g = 0 := by
      have := hg k₀ hk₀a
      rw [hx1] at this
      exact (mul_eq_zero.1 this.symm).resolve_right hk₀
    have hx3 : pr (((x : L) : ι → ℤ × ℤ) i) (v i) = 0 := by rw [hg i hia, hg0, zero_mul]
    rw [eq_of_marking (huv i) (((x : L) : ι → ℤ × ℤ) i), hx3, hx2, zero_smul, zero_smul, add_zero]
  let i1 : LinearMap.ker ψ →ₗ[ℤ] ↥(L ⊓ supportedOn B) :=
    LinearMap.codRestrict (L ⊓ supportedOn B) (L.subtype.comp (LinearMap.ker ψ).subtype) hker
  have hi1 : Function.Injective i1 := by
    intro x y hxy
    have := congrArg Subtype.val hxy
    exact Subtype.ext (Subtype.ext this)
  have h3 := LinearMap.finrank_le_finrank_of_injective hi1
  have h4 := hL.finrank_eq
  have h5 : aᶜ.card + a.card = Fintype.card ι := by
    rw [Finset.card_compl]
    have := Finset.card_le_univ a
    omega
  have h6 : finrank ℤ ↥(L ⊓ supportedOn B) < aᶜ.card := by
    by_contra hge
    obtain ⟨i₁, hi₁⟩ : ∃ i, i ∉ a := by
      by_contra hall
      push Not at hall
      exact hne (Finset.eq_univ_iff_forall.2 hall)
    refine hi B ⟨i₁, (hB i₁).2 hi₁⟩ ⟨k₀, fun hk => (hB k₀).1 hk hk₀a⟩
      ((splitAcross_iff _ _).2 fun l hl => ?_)
    exact restrict_mem_of_card_lt_finrank hL (aᶜ : Finset ι) (L ⊓ supportedOn B) inf_le_left inf_le_right
      (by omega) _ l hl
  omega

/-- If `b = aᶜ` is tight and two of its tori are not related, then `|b| ≥ 3` and
`covol(N_b)² ≥ 2 |b| - 2`. -/
theorem compl_bounds {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι)
    (ht : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card)
    (hnb : ∃ i ∈ aᶜ, ∃ k ∈ aᶜ, i ≠ k ∧ ¬ Related L i k) :
    3 ≤ aᶜ.card ∧ 2 * (aᶜ.card : ℤ) - 2 ≤ covolSq (L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) := by
  classical
  obtain ⟨i, hib, k, hkb, hik, hnr⟩ := hnb
  constructor
  · have h2 : 2 ≤ aᶜ.card := Finset.one_lt_card.2 ⟨i, hib, k, hkb, hik⟩
    by_contra h3
    have hc : aᶜ.card = 2 := by omega
    have hpair : ({i, k} : Finset ι) = aᶜ := by
      apply Finset.eq_of_subset_of_card_le
      · intro j hj
        rcases Finset.mem_insert.1 hj with rfl | hj
        · exact hib
        · rw [Finset.mem_singleton.1 hj]; exact hkb
      · rw [hc, Finset.card_pair hik]
    have hpos : 0 < finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) := by omega
    obtain ⟨x, hx⟩ := Module.finrank_pos_iff_exists_ne_zero.1 hpos
    refine hnr ⟨x, x.2.1, fun h0 => hx (Subtype.ext h0), fun j hji hjk => x.2.2 j fun hj => ?_⟩
    rw [← hpair] at hj
    simp only [Finset.coe_insert, Finset.coe_singleton, Set.mem_insert_iff,
      Set.mem_singleton_iff] at hj
    rcases hj with hj | hj
    · exact hji hj
    · exact hjk hj
  · rcases tight_covolSq_ge_or_related hL hi (aᶜ : Finset ι) ht with h | h
    · exact h
    · exact absurd (h i hib k hkb hik) hnr

/-! ### The inequalities -/

/-- The cut formula with `A_a(w₁) = c t` (`t` real) and `A_a(w₂) = c q`: dropping the square
`|t z₂ - Re(q) z₁|²`. -/
theorem normSq_cut_ge (c z₁ z₂ q : ℂ) (t : ℝ) :
    Complex.normSq c * (q.im ^ 2 * Complex.normSq z₁ -
        2 * q.im * t * (z₂ * (starRingEnd ℂ) z₁).im) ≤
      Complex.normSq (c * t * z₂ - c * q * z₁) := by
  have e : c * t * z₂ - c * q * z₁ = c * (t * z₂ - q * z₁) := by ring
  rw [e, Complex.normSq_mul]
  refine mul_le_mul_of_nonneg_left ?_ (Complex.normSq_nonneg c)
  simp only [Complex.normSq_apply, Complex.sub_re, Complex.sub_im, Complex.mul_re, Complex.mul_im,
    Complex.ofReal_re, Complex.ofReal_im, Complex.conj_re, Complex.conj_im]
  nlinarith [sq_nonneg (t * z₂.re - q.re * z₁.re), sq_nonneg (t * z₂.im - q.re * z₁.im)]

theorem toC_div_im (x v : ℤ × ℤ) :
    (toC x / toC v).im = (pr x v : ℝ) / Complex.normSq (toC v) := by
  rw [Complex.div_im]
  simp only [toC, pr]
  push_cast
  ring

/-- Bezout: a nonzero pair of integers is `d (p₁, p₂)` with `p₁ X + p₂ Y = 1`. -/
theorem exists_bezout_pair (g₁ g₂ : ℤ) (h : ¬ (g₁ = 0 ∧ g₂ = 0)) :
    ∃ d X Y p₁ p₂ : ℤ, d ≠ 0 ∧ g₁ = d * p₁ ∧ g₂ = d * p₂ ∧ p₁ * X + p₂ * Y = 1 := by
  have hd0 : ((Int.gcd g₁ g₂ : ℕ) : ℤ) ≠ 0 := by
    intro h0
    exact h (Int.gcd_eq_zero_iff.1 (by exact_mod_cast h0))
  obtain ⟨p₁, hp₁⟩ : ((Int.gcd g₁ g₂ : ℕ) : ℤ) ∣ g₁ := Int.gcd_dvd_left ..
  obtain ⟨p₂, hp₂⟩ : ((Int.gcd g₁ g₂ : ℕ) : ℤ) ∣ g₂ := Int.gcd_dvd_right ..
  have hbez := Int.gcd_eq_gcd_ab g₁ g₂
  refine ⟨_, Int.gcdA g₁ g₂, Int.gcdB g₁ g₂, p₁, p₂, hd0, hp₁, hp₂, ?_⟩
  apply mul_left_cancel₀ hd0
  linear_combination -hbez - Int.gcdA g₁ g₂ * hp₁ - Int.gcdB g₁ g₂ * hp₂

theorem bezout_smul₁ {M : Type*} [AddCommGroup M] (p₁ p₂ X Y : ℤ) (h : p₁ * X + p₂ * Y = 1)
    (x y : M) : Y • (p₂ • x - p₁ • y) + p₁ • (X • x + Y • y) = x := by
  have e : Y • (p₂ • x - p₁ • y) + p₁ • (X • x + Y • y) = (p₁ * X + p₂ * Y) • x := by module
  rw [e, h, one_smul]

theorem bezout_smul₂ {M : Type*} [AddCommGroup M] (p₁ p₂ X Y : ℤ) (h : p₁ * X + p₂ * Y = 1)
    (x y : M) : (-X) • (p₂ • x - p₁ • y) + p₂ • (X • x + Y • y) = y := by
  have e : (-X) • (p₂ • x - p₁ • y) + p₂ • (X • x + Y • y) = (p₁ * X + p₂ * Y) • y := by module
  rw [e, h, one_smul]

/-- The final arithmetic of Theorem C2(a): with `X²S ≥ s`, `X²S² ≥ s²`, `ν_b² ≥ 2m - 2`,
`covol(N_b ⊕ ℤ π_b l₀)² ≥ m²`, `γ², t² ≥ 1`. -/
theorem three_classes_real (s m X2 S Nb Kc γ t : ℝ) (hs : 0 ≤ s) (hm : 3 ≤ m)
    (h1 : s ≤ X2 * S) (h2 : s ^ 2 ≤ X2 * S ^ 2) (hNb : 2 * m - 2 ≤ Nb) (hK : m ^ 2 ≤ Kc)
    (hγ : 1 ≤ γ ^ 2) (ht : 1 ≤ t ^ 2) :
    s ^ 2 * m ^ 2 + 4 * s * (m - 1) ≤
      γ ^ 2 * (X2 * S ^ 2 * Kc) + 2 * (γ ^ 2 * t ^ 2) * (X2 * S * Nb) := by
  have hNb0 : 0 ≤ Nb := by linarith
  have hXS : 0 ≤ X2 * S := le_trans hs h1
  have hXS2 : 0 ≤ X2 * S ^ 2 := le_trans (sq_nonneg s) h2
  have hK0 : 0 ≤ Kc := le_trans (sq_nonneg m) hK
  have e1 : s ^ 2 * m ^ 2 ≤ X2 * S ^ 2 * Kc := mul_le_mul h2 hK (sq_nonneg m) hXS2
  have e2 : X2 * S ^ 2 * Kc ≤ γ ^ 2 * (X2 * S ^ 2 * Kc) :=
    le_mul_of_one_le_left (mul_nonneg hXS2 hK0) hγ
  have e3 : s * (2 * m - 2) ≤ X2 * S * Nb := mul_le_mul h1 hNb (by linarith) hXS
  have e4 : X2 * S * Nb ≤ (γ ^ 2 * t ^ 2) * (X2 * S * Nb) :=
    le_mul_of_one_le_left (mul_nonneg hXS hNb0) (one_le_mul_of_one_le_of_one_le hγ ht)
  linarith

/-- `s² m² + 4 s (m - 1) > (s m + 1)²` for `s ≥ 2`, `m ≥ 3`. -/
theorem sq_lt_three_classes (s m : ℤ) (hs : 2 ≤ s) (hm : 3 ≤ m) :
    (s * m + 1) ^ 2 < s ^ 2 * m ^ 2 + 4 * s * (m - 1) := by
  nlinarith [mul_le_mul hs hm (by norm_num) (by linarith)]

/-- `(s m + 1)² ≥ (2 (s + m) - 3)²` for `s, m ≥ 2`. -/
theorem sq_le_three_classes (s m : ℤ) (hs : 2 ≤ s) (hm : 2 ≤ m) :
    (2 * (s + m) - 3) ^ 2 ≤ (s * m + 1) ^ 2 := by
  have h1 : 2 * (s + m) - 3 ≤ s * m + 1 := by
    nlinarith [mul_nonneg (sub_nonneg.2 hs) (sub_nonneg.2 hm)]
  exact pow_le_pow_left₀ (by linarith) h1 2

/-! ### Theorem C2(a) -/

private theorem restrict_compl_eq (a : Finset ι) (x : ι → ℤ × ℤ) :
    restrict ((aᶜ : Finset ι) : Set ι) x = fun i => if i ∈ aᶜ then x i else 0 := by
  funext i
  show (if i ∈ ((aᶜ : Finset ι) : Set ι) then x i else 0) = if i ∈ aᶜ then x i else 0
  by_cases hi : i ∈ aᶜ
  · rw [if_pos hi, if_pos (show i ∈ ((aᶜ : Finset ι) : Set ι) from hi)]
  · rw [if_neg hi, if_neg (show i ∉ ((aᶜ : Finset ι) : Set ι) from hi)]

/-- A pair `l₀, w₂` adapted to a class: `L = N_a ⊕ N_b ⊕ ℤ l₀ ⊕ ℤ w₂` with `g(l₀) = 0`,
`g(w₂) ≠ 0`. -/
theorem exists_adapted_cut_pair {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (a : Finset ι)
    (hta : finrank ℤ ↥(L ⊓ supportedOn (a : Set ι)) + 1 = a.card)
    (htb : finrank ℤ ↥(L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) + 1 = aᶜ.card)
    (v : ι → ℤ × ℤ) (h : ι → ℤ) (k₀ : ι) (hk₀a : k₀ ∈ a) (hk₀ : h k₀ ≠ 0)
    (hg : ∀ l ∈ L, ∃ g : ℤ, ∀ i ∈ a, pr (l i) (v i) = g * h i)
    (hw : ∃ w ∈ L, ∃ g : ℤ, g ≠ 0 ∧ ∀ i ∈ a, pr (w i) (v i) = g * h i)
    (hN : ∀ x, x ∈ L ⊓ supportedOn (a : Set ι) ↔ ∃ y : ι → ℤ, (∀ i ∉ a, y i = 0) ∧
        ∑ i ∈ a, h i * y i = 0 ∧ x = fun i => y i • v i) :
    ∃ l₀ ∈ L, ∃ w₂ ∈ L, ∃ γ : ℤ,
      L ≤ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ⊔
        Submodule.span ℤ {l₀, w₂} ∧
      (∀ i ∈ a, pr (l₀ i) (v i) = 0) ∧ γ ≠ 0 ∧ ∀ i ∈ a, pr (w₂ i) (v i) = γ * h i := by
  have hG0 : ∀ x ∈ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι),
      pr (x k₀) (v k₀) = 0 := by
    intro x hx
    obtain ⟨xa, hxa, xb, hxb, rfl⟩ := Submodule.mem_sup.1 hx
    obtain ⟨y, -, -, rfl⟩ := (hN xa).1 hxa
    have h0 : xb k₀ = 0 := hxb.2 k₀ (by simpa using hk₀a)
    show pr (y k₀ • v k₀ + xb k₀) (v k₀) = 0
    rw [h0, add_zero, pr_smul_left, pr_self, mul_zero]
  obtain ⟨w₁, hw₁, w₂, hw₂, hspan⟩ := exists_cut_pair hL a hta htb
  obtain ⟨g₁, hg₁⟩ := hg w₁ hw₁
  obtain ⟨g₂, hg₂⟩ := hg w₂ hw₂
  have hgne : ¬ (g₁ = 0 ∧ g₂ = 0) := by
    rintro ⟨h1, h2⟩
    obtain ⟨w, hwL, gw, hgw0, hgw⟩ := hw
    have hker : L ≤ LinearMap.ker (prL k₀ (v k₀)) := by
      refine hspan.trans (sup_le ?_ ?_)
      · intro x hx; exact LinearMap.mem_ker.2 (hG0 x hx)
      · rw [Submodule.span_le]
        intro x hx
        rcases Set.mem_insert_iff.1 hx with hx1 | hx2
        · rw [hx1]
          exact LinearMap.mem_ker.2 (by rw [prL_apply, hg₁ k₀ hk₀a, h1, zero_mul])
        · rw [Set.mem_singleton_iff.1 hx2]
          exact LinearMap.mem_ker.2 (by rw [prL_apply, hg₂ k₀ hk₀a, h2, zero_mul])
    have h0 := LinearMap.mem_ker.1 (hker hwL)
    rw [prL_apply, hgw k₀ hk₀a] at h0
    exact mul_ne_zero hgw0 hk₀ h0
  obtain ⟨d, X, Y, p₁, p₂, hd0, hp₁, hp₂, hb1⟩ := exists_bezout_pair g₁ g₂ hgne
  have hl₀ : p₂ • w₁ - p₁ • w₂ ∈ L := L.sub_mem (L.smul_mem _ hw₁) (L.smul_mem _ hw₂)
  have hw' : X • w₁ + Y • w₂ ∈ L := L.add_mem (L.smul_mem _ hw₁) (L.smul_mem _ hw₂)
  have hl₀G : pr ((p₂ • w₁ - p₁ • w₂) k₀) (v k₀) = 0 := by
    show pr (p₂ • w₁ k₀ - p₁ • w₂ k₀) (v k₀) = 0
    rw [sub_eq_add_neg, pr_add_left, ← neg_smul, pr_smul_left, pr_smul_left, hg₁ k₀ hk₀a,
      hg₂ k₀ hk₀a, hp₁, hp₂]
    ring
  have hw'G : pr ((X • w₁ + Y • w₂) k₀) (v k₀) = d * h k₀ := by
    show pr (X • w₁ k₀ + Y • w₂ k₀) (v k₀) = d * h k₀
    rw [pr_add_left, pr_smul_left, pr_smul_left, hg₁ k₀ hk₀a, hg₂ k₀ hk₀a, hp₁, hp₂]
    linear_combination (d * h k₀) * hb1
  obtain ⟨g0, hg0⟩ := hg _ hl₀
  obtain ⟨γ, hγ⟩ := hg _ hw'
  have hg00 : g0 = 0 := by
    have := hg0 k₀ hk₀a
    rw [hl₀G] at this
    exact (mul_eq_zero.1 this.symm).resolve_right hk₀
  have hγd : γ = d := by
    have := hγ k₀ hk₀a
    rw [hw'G] at this
    exact (mul_right_cancel₀ hk₀ this).symm
  refine ⟨_, hl₀, _, hw', γ, ?_, fun i hia => by rw [hg0 i hia, hg00, zero_mul],
    by rw [hγd]; exact hd0, hγ⟩
  refine hspan.trans (sup_le le_sup_left (le_sup_of_le_right ?_))
  rw [Submodule.span_le]
  intro x hx
  rcases Set.mem_insert_iff.1 hx with hx1 | hx2
  · rw [hx1]
    exact Submodule.mem_span_pair.2 ⟨Y, p₁, bezout_smul₁ p₁ p₂ X Y hb1 _ _⟩
  · rw [Set.mem_singleton_iff.1 hx2]
    exact Submodule.mem_span_pair.2 ⟨-X, p₂, bezout_smul₂ p₁ p₂ X Y hb1 _ _⟩

/-- **Theorem C2(a).**  Let `a` be a class with `s ≥ 2` tori (pairwise related, not related to
the tori outside), and let two tori of `b = aᶜ` be unrelated (`m = |b|`).  Then `m ≥ 3` and
`H(L)² ≥ s² m² + 4 s (m - 1)`. -/
theorem three_classes {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) (ha2 : 2 ≤ a.card)
    (hrel : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k)
    (hnr : ∀ k ∈ a, ∀ i ∉ a, ¬ Related L k i)
    (hnb : ∃ i ∈ aᶜ, ∃ k ∈ aᶜ, i ≠ k ∧ ¬ Related L i k) :
    3 ≤ aᶜ.card ∧
      (a.card : ℤ) ^ 2 * (aᶜ.card : ℤ) ^ 2 + 4 * (a.card : ℤ) * ((aᶜ.card : ℤ) - 1) ≤
        covolSq L := by
  classical
  have hne : a ≠ Finset.univ := by
    obtain ⟨i, hib, -⟩ := hnb
    intro h0
    rw [h0] at hib
    simp at hib
  obtain ⟨u, v, h, huv, hh, hgcd, hg, hw, hN⟩ := exists_class_hyperplane hL hi a ha2 hne hrel
  obtain ⟨k₀, hk₀a⟩ : a.Nonempty := Finset.card_pos.1 (by omega)
  have hv0 : ∀ j, v j ≠ 0 := by
    intro j h0
    have := huv j
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  have hta := finrank_add_one_of_related hL hi a ha2 hne hrel
  have htb := compl_tight_of_class hL hi a hne u v h huv k₀ hk₀a (hh k₀ hk₀a) hg
  obtain ⟨hm3, hNb⟩ := compl_bounds hL hi a htb hnb
  refine ⟨hm3, ?_⟩
  obtain ⟨l₀, hl₀, w₂, hw₂, γ, hspan, hl₀g, hγ0, hγ⟩ :=
    exists_adapted_cut_pair hL a hta htb v h k₀ hk₀a (hh k₀ hk₀a) hg hw hN
  have hP : ∀ y : ι → ℤ, (∀ i ∉ a, y i = 0) → ∑ i ∈ a, h i * y i = 0 →
      (fun i => y i • v i) ∈ L :=
    fun y hy0 hys => ((hN _).2 ⟨y, hy0, hys, rfl⟩).1
  obtain ⟨β, hβ⟩ : ∃ β : ι → ℤ, ∀ i ∈ a, l₀ i = β i • v i := by
    refine ⟨fun i => pr (u i) (l₀ i), fun i hia => ?_⟩
    have := eq_of_marking (huv i) (l₀ i)
    rw [hl₀g i hia, zero_smul, zero_add] at this
    exact this
  -- `l₀` is not in `N_a ⊕ N_b`
  have hl₀sup : l₀ ∉ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
    intro hmem
    have := cut_pair_indep hL hta htb hl₀ hw₂ hspan 1 0 (by simpa using hmem)
    exact one_ne_zero this.1
  have ht₀ : ∑ i ∈ a, h i * β i ≠ 0 := by
    intro h0
    apply hl₀sup
    have hxa : (fun i => (if i ∈ a then β i else 0) • v i) ∈ L ⊓ supportedOn (a : Set ι) := by
      refine (hN _).2 ⟨fun i => if i ∈ a then β i else 0, fun i hi => if_neg hi, ?_, rfl⟩
      show ∑ i ∈ a, h i * (if i ∈ a then β i else 0) = 0
      have e : ∑ i ∈ a, h i * (if i ∈ a then β i else 0) = ∑ i ∈ a, h i * β i :=
        Finset.sum_congr rfl fun i hia => by rw [if_pos hia]
      rw [e]; exact h0
    have hxb : l₀ - (fun i => (if i ∈ a then β i else 0) • v i) ∈
        L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
      refine ⟨L.sub_mem hl₀ hxa.1, fun i hi => ?_⟩
      have hia : i ∈ a := by simpa using hi
      show l₀ i - (if i ∈ a then β i else 0) • v i = 0
      rw [if_pos hia, hβ i hia, sub_self]
    have := Submodule.add_mem_sup hxa hxb
    rwa [add_sub_cancel] at this
  have hπb : (fun i => if i ∈ aᶜ then l₀ i else 0) ∉ L := by
    intro hmem
    apply hl₀sup
    have hxb : (fun i => if i ∈ aᶜ then l₀ i else 0) ∈
        L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) :=
      ⟨hmem, fun i hi => if_neg hi⟩
    have hxa : l₀ - (fun i => if i ∈ aᶜ then l₀ i else 0) ∈ L ⊓ supportedOn (a : Set ι) := by
      refine ⟨L.sub_mem hl₀ hmem, fun i hi => ?_⟩
      have hib : i ∈ aᶜ := by simpa using hi
      show l₀ i - (if i ∈ aᶜ then l₀ i else 0) = 0
      rw [if_pos hib, sub_self]
    have := Submodule.add_mem_sup hxa hxb
    rwa [sub_add_cancel] at this
  obtain ⟨T, hTdef⟩ : ∃ T : ℤ, ∑ i ∈ a, h i * β i = T := ⟨_, rfl⟩
  have hT0 : T ≠ 0 := hTdef ▸ ht₀
  -- `H(L'_b) ≥ m`
  have hK := sq_card_le_covolSq_sup_span hL hi a htb v h k₀ hk₀a (hv0 k₀) hP (hnr k₀ hk₀a) l₀ hl₀
    β hβ ht₀
  rw [restrict_compl_eq] at hK
  have hz₁ := normSq_cutDet hL htb hl₀ hπb
  -- the determinant on the class
  obtain ⟨ε, hε, hA⟩ := cutDet_class hv0 hgcd hN hta
  have hAl₀ : cutDet L a l₀ = (ε * ∏ i ∈ a, toC (v i)) * (((T : ℤ) : ℝ) : ℂ) := by
    rw [hA, ← hTdef]
    congr 1
    push_cast
    refine Finset.sum_congr rfl fun i hia => ?_
    rw [hβ i hia, toC_smul, mul_div_assoc, div_self (toC_ne_zero (hv0 i)), mul_one]
  have hqim : (∑ i ∈ a, (h i : ℂ) * (toC (w₂ i) / toC (v i))).im =
      (γ : ℝ) * ∑ i ∈ a, (h i : ℝ) ^ 2 / Complex.normSq (toC (v i)) := by
    rw [Complex.im_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun i hia => ?_
    rw [Complex.mul_im, Complex.intCast_re, Complex.intCast_im, zero_mul, add_zero, toC_div_im,
      hγ i hia]
    push_cast
    ring
  have hnc : Complex.normSq ((ε : ℂ) * ∏ i ∈ a, toC (v i)) =
      ∏ i ∈ a, Complex.normSq (toC (v i)) := by
    rw [Complex.normSq_mul, map_prod, ← Complex.ofReal_intCast, Complex.normSq_ofReal]
    have : (ε : ℝ) * (ε : ℝ) = 1 := by exact_mod_cast hε
    rw [this, one_mul]
  -- the cross term
  have hIm := cutDet_mul_conj_im hL htb hw₂ hl₀
  have hsumb : ∑ i ∈ aᶜ, pr (w₂ i) (l₀ i) = -(γ * T) := by
    rw [← hTdef]
    have h0 := hL.isotropic _ hw₂ _ hl₀
    rw [omega, ← Finset.sum_add_sum_compl a] at h0
    have h1 : ∑ i ∈ a, pr (w₂ i) (l₀ i) = γ * ∑ i ∈ a, h i * β i := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i hia => ?_
      rw [hβ i hia, pr_smul_right, hγ i hia]
      ring
    linarith
  have hsumbR : ((∑ i ∈ aᶜ, pr (w₂ i) (l₀ i) : ℤ) : ℝ) = -((γ : ℝ) * (T : ℝ)) := by
    rw [hsumb]; push_cast; ring
  rw [hsumbR] at hIm
  -- the cut formula
  have hcut := covolSq_eq_normSq_cutDet hL hta htb hl₀ hw₂ hspan
  rw [hAl₀, hA w₂] at hcut
  have key := normSq_cut_ge ((ε : ℂ) * ∏ i ∈ a, toC (v i)) (cutDet L aᶜ l₀) (cutDet L aᶜ w₂)
    (∑ i ∈ a, (h i : ℂ) * (toC (w₂ i) / toC (v i))) ((T : ℤ) : ℝ)
  rw [← hcut, hnc, hqim, hz₁, hIm] at key
  -- the real inequalities
  have hN1 : ∀ i ∈ a, (1 : ℝ) ≤ Complex.normSq (toC (v i)) := fun i _ => one_le_normSq_toC (hv0 i)
  have hX0 : (0 : ℝ) ≤ ∏ i ∈ a, Complex.normSq (toC (v i)) :=
    Finset.prod_nonneg fun i _ => Complex.normSq_nonneg _
  have hle : ∑ i ∈ a, 1 / Complex.normSq (toC (v i)) ≤
      ∑ i ∈ a, (h i : ℝ) ^ 2 / Complex.normSq (toC (v i)) := by
    refine Finset.sum_le_sum fun i hia => ?_
    have h1 : (1 : ℝ) ≤ (h i : ℝ) ^ 2 := by
      have h2 : (1 : ℤ) ≤ h i ^ 2 := by
        have := pow_pos (abs_pos.2 (hh i hia)) 2
        rw [sq_abs] at this
        omega
      exact_mod_cast h2
    exact div_le_div_of_nonneg_right h1 (Complex.normSq_nonneg _)
  have hS0 : (0 : ℝ) ≤ ∑ i ∈ a, 1 / Complex.normSq (toC (v i)) :=
    Finset.sum_nonneg fun i _ => div_nonneg zero_le_one (Complex.normSq_nonneg _)
  have h1 : (a.card : ℝ) ≤ (∏ i ∈ a, Complex.normSq (toC (v i))) *
      ∑ i ∈ a, (h i : ℝ) ^ 2 / Complex.normSq (toC (v i)) :=
    le_trans (prod_mul_sum_inv_ge a _ hN1) (mul_le_mul_of_nonneg_left hle hX0)
  have h2 : (a.card : ℝ) ^ 2 ≤ (∏ i ∈ a, Complex.normSq (toC (v i))) *
      (∑ i ∈ a, (h i : ℝ) ^ 2 / Complex.normSq (toC (v i))) ^ 2 :=
    le_trans (prod_mul_sq_sum_inv_ge a _ hN1 ha2)
      (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hS0 hle 2) hX0)
  have hγ1 : (1 : ℝ) ≤ (γ : ℝ) ^ 2 := by
    have h3 : (1 : ℤ) ≤ γ ^ 2 := by
      have := pow_pos (abs_pos.2 hγ0) 2
      rw [sq_abs] at this
      omega
    exact_mod_cast h3
  have ht1 : (1 : ℝ) ≤ ((T : ℤ) : ℝ) ^ 2 := by
    have h3 : (1 : ℤ) ≤ T ^ 2 := by
      have := pow_pos (abs_pos.2 hT0) 2
      rw [sq_abs] at this
      omega
    exact_mod_cast h3
  have hNbR : 2 * (aᶜ.card : ℝ) - 2 ≤
      (covolSq (L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι)) : ℝ) := by exact_mod_cast hNb
  have hKR : (aᶜ.card : ℝ) ^ 2 ≤ (covolSq (L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) ⊔
      Submodule.span ℤ {fun i => if i ∈ aᶜ then l₀ i else 0}) : ℝ) := by exact_mod_cast hK
  have hm3R : (3 : ℝ) ≤ aᶜ.card := by exact_mod_cast hm3
  have hfinal := three_classes_real _ _ _ _ _ _ _ _ (Nat.cast_nonneg a.card) hm3R h1 h2 hNbR hKR
    hγ1 ht1
  have hres : (a.card : ℝ) ^ 2 * (aᶜ.card : ℝ) ^ 2 + 4 * (a.card : ℝ) * ((aᶜ.card : ℝ) - 1) ≤
      (covolSq L : ℝ) := by
    refine le_trans hfinal (le_trans (le_of_eq ?_) key)
    ring
  exact_mod_cast hres

/-- The bound of Theorem C2(a) is larger than `(2n - 3)²`. -/
theorem sq_lt_of_three_classes (a : Finset ι) (ha2 : 2 ≤ a.card) (hm3 : 3 ≤ aᶜ.card) (c : ℤ)
    (hc : (a.card : ℤ) ^ 2 * (aᶜ.card : ℤ) ^ 2 + 4 * (a.card : ℤ) * ((aᶜ.card : ℤ) - 1) ≤ c) :
    (2 * (Fintype.card ι : ℤ) - 3) ^ 2 < c := by
  have hs : (2 : ℤ) ≤ a.card := by exact_mod_cast ha2
  have hm : (3 : ℤ) ≤ aᶜ.card := by exact_mod_cast hm3
  have hn : (Fintype.card ι : ℤ) = a.card + aᶜ.card := by
    have := Finset.card_add_card_compl a
    exact_mod_cast this.symm
  have e1 := sq_le_three_classes _ _ hs (by linarith : (2 : ℤ) ≤ aᶜ.card)
  have e2 := sq_lt_three_classes _ _ hs hm
  rw [hn]
  linarith

/-- **Theorem C2(a), in terms of `n`**: under the same hypotheses, `H(L)² > (2n - 3)²`. -/
theorem three_classes_gt {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) (ha2 : 2 ≤ a.card)
    (hrel : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k)
    (hnr : ∀ k ∈ a, ∀ i ∉ a, ¬ Related L k i)
    (hnb : ∃ i ∈ aᶜ, ∃ k ∈ aᶜ, i ≠ k ∧ ¬ Related L i k) :
    (2 * (Fintype.card ι : ℤ) - 3) ^ 2 < covolSq L := by
  obtain ⟨hm3, hc⟩ := three_classes hL hi a ha2 hrel hnr hnb
  exact sq_lt_of_three_classes a ha2 hm3 _ hc

end NarainLattice
