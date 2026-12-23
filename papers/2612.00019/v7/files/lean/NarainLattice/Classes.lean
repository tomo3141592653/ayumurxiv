import NarainLattice.NormalForm

/-!
# Classes of related tori

Two tori are *related* in `L` if `L ∩ (U_i ⊕ U_k) ≠ 0`.

* `Related.symm`, `Related.trans` : for an indecomposable primitive Lagrangian, being related is
  symmetric and transitive (Lemma R).  The tori fall into classes.
* `exists_class_hyperplane` : inside a set `a` of pairwise related tori (at least two, not all the
  tori) the lattice `L ∩ V_a` is a hyperplane `{∑ y_i v_i : h · y = 0}` in the lattice spanned by
  one primitive vector `v_i` on each torus of `a`, and the pairings `⟨l_i, v_i⟩`, `i ∈ a`, of any
  `l ∈ L` are an integer multiple `g(l) h` of `h` (Lemma P).
-/

open Module

namespace NarainLattice

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [Fintype ι] [DecidableEq ι] in
theorem Related.symm {L : Submodule ℤ (ι → ℤ × ℤ)} {i k : ι} (h : Related L i k) :
    Related L k i := by
  obtain ⟨x, hx, hx0, hs⟩ := h
  exact ⟨x, hx, hx0, fun j h1 h2 => hs j h2 h1⟩

/-- A relation between two different tori has nonzero components on both. -/
theorem Related.exists_pair [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) {i k : ι} (hik : i ≠ k)
    (h : Related L i k) :
    ∃ x ∈ L, x i ≠ 0 ∧ x k ≠ 0 ∧ x = Pi.single i (x i) + Pi.single k (x k) := by
  have hsing := hL.eq_zero_of_single_mem hi
  obtain ⟨x, hx, hx0, hs⟩ := h
  have e : x = Pi.single i (x i) + Pi.single k (x k) := by
    funext j
    by_cases h1 : j = i
    · subst h1; simp [Pi.single_eq_of_ne hik]
    · by_cases h2 : j = k
      · subst h2; simp [Pi.single_eq_of_ne (Ne.symm hik)]
      · simp [h1, h2, hs j h1 h2]
  refine ⟨x, hx, fun h => ?_, fun h => ?_, e⟩
  · rw [h, Pi.single_zero, zero_add] at e
    have : x k = 0 := hsing k _ (e ▸ hx)
    rw [this, Pi.single_zero] at e; exact hx0 e
  · rw [h, Pi.single_zero, add_zero] at e
    have : x i = 0 := hsing i _ (e ▸ hx)
    rw [this, Pi.single_zero] at e; exact hx0 e

/-- **Lemma R.**  Being related is transitive. -/
theorem Related.trans {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) {i k l : ι} (hik : i ≠ k) (hkl : k ≠ l) (hil : i ≠ l)
    (h1 : Related L i k) (h2 : Related L k l) : Related L i l := by
  have : Nontrivial ι := nontrivial_of_ne i k hik
  obtain ⟨x, hx, hxi, hxk, ex⟩ := h1.exists_pair hL hi hik
  obtain ⟨y, hy, hyk, hyl, ey⟩ := h2.exists_pair hL hi hkl
  have hxj : ∀ j, j ≠ i → j ≠ k → x j = 0 := by
    intro j h1 h2; rw [ex]; simp [h1, h2]
  have hyj : ∀ j, j ≠ k → j ≠ l → y j = 0 := by
    intro j h1 h2; rw [ey]; simp [h1, h2]
  -- the components on `U_k` are parallel
  have hpar : pr (x k) (y k) = 0 := by
    have h := hL.isotropic x hx y hy
    rw [omega, Finset.sum_eq_single k] at h
    · exact h
    · intro j _ hj
      by_cases hji : j = i
      · rw [hyj j hj (by rw [hji]; exact hil)]; simp
      · rw [hxj j hji hj]; simp
    · simp
  obtain ⟨u, v, c, huv, hc, hv⟩ := exists_marking (y k) hyk
  have h3 := eq_of_marking huv (x k)
  have h4 : pr (x k) v = 0 := by
    rw [hv, pr_smul_right] at hpar
    exact (mul_eq_zero.1 hpar).resolve_left hc
  rw [h4, zero_smul, zero_add] at h3
  refine ⟨c • x - pr u (x k) • y, L.sub_mem (L.smul_mem _ hx) (L.smul_mem _ hy), ?_, ?_⟩
  · intro h0
    have := congrFun h0 i
    simp only [Pi.sub_apply, Pi.smul_apply, Pi.zero_apply, hyj i hik hil, smul_zero,
      sub_zero] at this
    exact hxi ((smul_eq_zero.1 this).resolve_left hc)
  · intro j hji hjl
    by_cases hjk : j = k
    · subst hjk
      simp only [Pi.sub_apply, Pi.smul_apply]
      have : c • x j = pr u (x j) • y j := by
        rw [hv, smul_smul, mul_comm, ← smul_smul, ← h3]
      rw [this, sub_self]
    · simp [hxj j hji hjk, hyj j hjk hjl]

/-- **Lemma P** (the hyperplane inside a class).  Let `a` be a set of at least two pairwise related
tori, not all the tori.  There are a primitive vector `v_i` on each torus and a primitive integer
vector `h` on `a` without zeros such that, for every `l ∈ L`, the pairings `⟨l_i, v_i⟩` (`i ∈ a`) are
`g(l) h_i` for an integer `g(l)`, some `w ∈ L` has `g(w) ≠ 0`, and
`L ∩ V_a = {∑_{i ∈ a} y_i v_i : h · y = 0}`. -/
theorem exists_class_hyperplane {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (a : Finset ι) (ha2 : 2 ≤ a.card) (hne : a ≠ Finset.univ)
    (hrel : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k) :
    ∃ (u v : ι → ℤ × ℤ) (h : ι → ℤ), (∀ i, pr (u i) (v i) = 1) ∧ (∀ i ∈ a, h i ≠ 0) ∧
      a.gcd h = 1 ∧
      (∀ l ∈ L, ∃ g : ℤ, ∀ i ∈ a, pr (l i) (v i) = g * h i) ∧
      (∃ w ∈ L, ∃ g : ℤ, g ≠ 0 ∧ ∀ i ∈ a, pr (w i) (v i) = g * h i) ∧
      ∀ x, x ∈ L ⊓ supportedOn (a : Set ι) ↔ ∃ y : ι → ℤ, (∀ i ∉ a, y i = 0) ∧
        ∑ i ∈ a, h i * y i = 0 ∧ x = fun i => y i • v i := by
  classical
  obtain ⟨o, ho, k₀, hk₀, hok⟩ := Finset.one_lt_card.1 ha2
  have : Nontrivial ι := nontrivial_of_ne o k₀ hok
  have hsing := hL.eq_zero_of_single_mem hi
  -- the relations between `o` and the other tori of `a`
  have H : ∀ k, ∃ x ∈ L, k ∈ a → k ≠ o → x o ≠ 0 ∧ x k ≠ 0 ∧
      x = Pi.single o (x o) + Pi.single k (x k) := by
    intro k
    by_cases hk : k ∈ a ∧ k ≠ o
    · obtain ⟨x, hx, h1, h2, h3⟩ :=
        (hrel o ho k hk.1 (Ne.symm hk.2)).exists_pair hL hi (Ne.symm hk.2)
      exact ⟨x, hx, fun _ _ => ⟨h1, h2, h3⟩⟩
    · exact ⟨0, L.zero_mem, fun h1 h2 => absurd ⟨h1, h2⟩ hk⟩
  choose l hlL hl using H
  have hsup : ∀ k ∈ a, k ≠ o → ∀ j, j ≠ o → j ≠ k → l k j = 0 := by
    intro k hka hk j h1 h2
    rw [(hl k hka hk).2.2]; simp [h1, h2]
  -- the directions `v_j`
  have ht : ∀ j, (if j ∈ a then (if j = o then l k₀ o else l j j) else ((0 : ℤ), (1 : ℤ))) ≠ 0 := by
    intro j
    by_cases hja : j ∈ a
    · by_cases hj : j = o
      · rw [if_pos hja, if_pos hj]; exact (hl k₀ hk₀ (Ne.symm hok)).1
      · rw [if_pos hja, if_neg hj]; exact (hl j hja hj).2.1
    · rw [if_neg hja]; simp
  choose u v c huv hc hv using fun j => exists_marking _ (ht j)
  have hv0 : ∀ j, v j ≠ 0 := by
    intro j h; have := huv j; rw [h, pr_zero_right] at this; exact zero_ne_one this
  have hvo : l k₀ o = c o • v o := by
    have := hv o; rwa [if_pos ho, if_pos rfl] at this
  have hvk : ∀ k ∈ a, k ≠ o → l k k = c k • v k := by
    intro k hka hk; have := hv k; rwa [if_pos hka, if_neg hk] at this
  have hab : ∀ k ∈ a, k ≠ o → ∃ α β : ℤ, α ≠ 0 ∧ β ≠ 0 ∧ l k o = α • v o ∧ l k k = β • v k := by
    intro k hka hk
    have h1 : pr (l k o) (v o) = 0 := by
      have : pr (l k o) (l k₀ o) = 0 := by
        by_cases hkk : k = k₀
        · rw [hkk]; simp
        · have h := hL.isotropic _ (hlL k) _ (hlL k₀)
          rw [omega, Finset.sum_eq_single o] at h
          · exact h
          · intro j _ hj
            by_cases hjk : j = k
            · rw [hsup k₀ hk₀ (Ne.symm hok) j hj (by rw [hjk]; exact hkk)]; simp
            · rw [hsup k hka hk j hj hjk]; simp
          · simp
      rw [hvo, pr_smul_right] at this
      exact (mul_eq_zero.1 this).resolve_left (hc o)
    have h3 := eq_of_marking (huv o) (l k o)
    rw [h1, zero_smul, zero_add] at h3
    refine ⟨_, _, ?_, hc k, h3, hvk k hka hk⟩
    intro h; rw [h, zero_smul] at h3; exact (hl k hka hk).1 h3
  have hne' : ∀ j, ¬ ∀ x ∈ L, pr (x j) (v j) = 0 := by
    intro j h
    refine hv0 j (hsing j (v j) ((hL.mem_iff _).2 fun y hy => ?_))
    rw [omega_single_left, pr_comm, h y hy, neg_zero]
  have hstar : ∀ x ∈ L, pr (x o) (v o) = 0 → ∀ k ∈ a, pr (x k) (v k) = 0 := by
    intro x hx h k hka
    by_cases hk : k = o
    · rw [hk]; exact h
    obtain ⟨α, β, -, hβ, h1, h2⟩ := hab k hka hk
    have e := hL.isotropic x hx _ (hlL k)
    rw [(hl k hka hk).2.2, omega_add_right, omega_single_right, omega_single_right, h1, h2,
      pr_smul_right, pr_smul_right, h, mul_zero, zero_add] at e
    exact (mul_eq_zero.1 e).resolve_left hβ
  have hstar' : ∀ x ∈ L, ∀ k ∈ a, pr (x k) (v k) = 0 → pr (x o) (v o) = 0 := by
    intro x hx k hka h
    by_cases hk : k = o
    · rw [← hk]; exact h
    obtain ⟨α, β, hα, -, h1, h2⟩ := hab k hka hk
    have e := hL.isotropic x hx _ (hlL k)
    rw [(hl k hka hk).2.2, omega_add_right, omega_single_right, omega_single_right, h1, h2,
      pr_smul_right, pr_smul_right, h, mul_zero, add_zero] at e
    exact (mul_eq_zero.1 e).resolve_left hα
  -- a vector `w` of `L` whose pairing with `v_o` generates all the pairings
  let φ : (ι → ℤ × ℤ) →ₗ[ℤ] ℤ :=
    { toFun := fun x => pr (x o) (v o)
      map_add' := fun x y => by simp [pr_add_left]
      map_smul' := fun k x => pr_smul_left k (x o) (v o) }
  obtain ⟨d, hd⟩ := (IsPrincipalIdealRing.principal (L.map φ)).principal
  obtain ⟨w, hwL, hwd⟩ : d ∈ L.map φ := by
    rw [hd]; exact Submodule.mem_span_singleton_self d
  have hgen : ∀ x ∈ L, ∃ m : ℤ, ∀ j ∈ a, pr (x j) (v j) = m * pr (w j) (v j) := by
    intro x hx
    have : φ x ∈ L.map φ := ⟨x, hx, rfl⟩
    rw [hd] at this
    obtain ⟨m, hm⟩ := Submodule.mem_span_singleton.1 this
    refine ⟨m, fun j hj => ?_⟩
    have h0 : pr ((x - m • w) o) (v o) = 0 := by
      change φ (x - m • w) = 0
      rw [map_sub, map_smul, hwd, hm, sub_self]
    have := hstar _ (L.sub_mem hx (L.smul_mem m hwL)) h0 j hj
    rw [sub_eq_add_neg, ← neg_smul] at this
    simp only [Pi.add_apply, Pi.smul_apply, pr_add_left, pr_smul_left] at this
    linarith
  have hw0 : ∀ j ∈ a, pr (w j) (v j) ≠ 0 := by
    intro j hj h
    have h1 := hstar w hwL (hstar' w hwL j hj h)
    refine hne' j fun x hx => ?_
    obtain ⟨m, hm⟩ := hgen x hx
    rw [hm j hj, h, mul_zero]
  obtain ⟨h, hh, hh1⟩ := Finset.extract_gcd (s := a) (fun j => pr (w j) (v j)) ⟨o, ho⟩
  set g := a.gcd fun j => pr (w j) (v j) with hg
  have hg0 : g ≠ 0 := by
    intro h'
    exact hw0 o ho (by rw [hh o ho, h', zero_mul])
  have hh' : ∀ j ∈ a, pr (w j) (v j) = g * h j := hh
  have hgl : ∀ x ∈ L, ∃ m : ℤ, ∀ j ∈ a, pr (x j) (v j) = m * h j := by
    intro x hx
    obtain ⟨m, hm⟩ := hgen x hx
    exact ⟨m * g, fun j hj => by rw [hm j hj, hh' j hj]; ring⟩
  have hhne : ∀ j ∈ a, h j ≠ 0 := by
    intro j hj h'; exact hw0 j hj (by rw [hh' j hj, h', mul_zero])
  refine ⟨u, v, h, huv, hhne, hh1, hgl, ⟨w, hwL, g, hg0, hh'⟩, fun x => ⟨?_, ?_⟩⟩
  · rintro ⟨hx, hxs⟩
    have hxs' : ∀ j, j ∉ a → x j = 0 := fun j hj => hxs j (by simpa using hj)
    obtain ⟨gx, hgx⟩ := hgl x hx
    -- `g(x) = 0`: otherwise `L` is split across `a`
    have hgx0 : gx = 0 := by
      by_contra hne0
      obtain ⟨p, hp⟩ : ∃ p, p ∉ a := by
        by_contra hc'
        push_neg at hc'
        exact hne (Finset.eq_univ_iff_forall.2 hc')
      refine hi (a : Set ι) ⟨o, ho⟩ ⟨p, by simpa using hp⟩
        ((splitAcross_iff _ _).2 fun l' hl' => ?_)
      suffices hs : (fun i => if i ∈ a then l' i else 0) ∈ L by
        convert hs using 1
        funext i
        by_cases hia : i ∈ a <;> simp [restrict, hia]
      obtain ⟨gl, hgl'⟩ := hgl l' hl'
      set t := gx • l' - gl • x with ht'
      have htL : t ∈ L := L.sub_mem (L.smul_mem _ hl') (L.smul_mem _ hx)
      have hpar : ∀ i ∈ a, pr (t i) (v i) = 0 := by
        intro i hia
        have e0 : t i = gx • l' i + (-gl) • x i := by
          rw [ht', neg_smul, ← sub_eq_add_neg]; rfl
        rw [e0, pr_add_left, pr_smul_left, pr_smul_left, hgl' i hia, hgx i hia]
        ring
      have hform : ∀ i ∈ a, t i = pr (u i) (t i) • v i := by
        intro i hia
        have h1 := eq_of_marking (huv i) (t i)
        rw [hpar i hia, zero_smul, zero_add] at h1
        exact h1
      have hsum : ∑ i ∈ a, h i * pr (u i) (t i) = 0 := by
        have e := hL.isotropic x hx _ htL
        have e2 : omega x t = gx * ∑ i ∈ a, h i * pr (u i) (t i) := by
          rw [omega, Finset.mul_sum, ← Finset.sum_subset (Finset.subset_univ a)]
          · refine Finset.sum_congr rfl fun i hia => ?_
            have : pr (x i) (t i) = pr (u i) (t i) * pr (x i) (v i) := by
              conv_lhs => rw [hform i hia, pr_smul_right]
            rw [this, hgx i hia]; ring
          · intro j _ hja; rw [hxs' j hja]; simp
        rw [e2] at e
        exact (mul_eq_zero.1 e).resolve_left hne0
      have hres : (fun i => if i ∈ a then t i else 0) ∈ L := by
        rw [hL.mem_iff]
        intro z hz
        obtain ⟨gz, hgz⟩ := hgl z hz
        have : omega (fun i => if i ∈ a then t i else 0) z =
            -gz * ∑ i ∈ a, h i * pr (u i) (t i) := by
          rw [omega, Finset.mul_sum, ← Finset.sum_subset (Finset.subset_univ a)]
          · refine Finset.sum_congr rfl fun i hia => ?_
            have : pr (t i) (z i) = pr (u i) (t i) * pr (v i) (z i) := by
              conv_lhs => rw [hform i hia, pr_smul_left]
            rw [if_pos hia, this, pr_comm (v i), hgz i hia]; ring
          · intro j _ hja; rw [if_neg hja]; simp
        rw [this, hsum, mul_zero]
      have hrx : (fun i => if i ∈ a then t i else 0) + gl • x =
          gx • fun i => if i ∈ a then l' i else 0 := by
        funext i
        by_cases hia : i ∈ a
        · simp only [Pi.add_apply, Pi.smul_apply, if_pos hia, ht', Pi.sub_apply, sub_add_cancel]
        · simp only [Pi.add_apply, Pi.smul_apply, if_neg hia, hxs' i hia, smul_zero, add_zero]
      have := L.add_mem hres (L.smul_mem gl hx)
      rw [hrx] at this
      exact hL.saturated gx _ hne0 this
    have hform : ∀ i ∈ a, x i = pr (u i) (x i) • v i := by
      intro i hia
      have h1 := eq_of_marking (huv i) (x i)
      rw [hgx i hia, hgx0, zero_mul, zero_smul, zero_add] at h1
      exact h1
    refine ⟨fun i => if i ∈ a then pr (u i) (x i) else 0, fun i hia => by simp [hia], ?_, ?_⟩
    · have e := hL.isotropic w hwL x hx
      rw [omega, ← Finset.sum_subset (Finset.subset_univ a)
        (fun j _ hja => by rw [hxs' j hja]; simp)] at e
      have e' : g * ∑ i ∈ a, h i * (if i ∈ a then pr (u i) (x i) else 0) =
          ∑ i ∈ a, pr (w i) (x i) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i hia => ?_
        have : pr (w i) (x i) = pr (u i) (x i) * pr (w i) (v i) := by
          conv_lhs => rw [hform i hia, pr_smul_right]
        rw [if_pos hia, this, hh' i hia]; ring
      rw [e] at e'
      exact (mul_eq_zero.1 e').resolve_left hg0
    · funext i
      by_cases hia : i ∈ a
      · simp only [if_pos hia]; exact hform i hia
      · simp [hia, hxs' i hia]
  · rintro ⟨y, hy0, hys, rfl⟩
    refine ⟨(hL.mem_iff _).2 fun z hz => ?_, fun i hi' => ?_⟩
    · obtain ⟨gz, hgz⟩ := hgl z hz
      have : omega (fun j => y j • v j) z = -gz * ∑ i ∈ a, h i * y i := by
        rw [omega, Finset.mul_sum, ← Finset.sum_subset (Finset.subset_univ a)]
        · refine Finset.sum_congr rfl fun i hia => ?_
          rw [pr_smul_left, pr_comm, hgz i hia]; ring
        · intro j _ hja; simp [hy0 j hja]
      rw [this, hys, mul_zero]
    · simp [hy0 i (by simpa using hi')]

end NarainLattice
