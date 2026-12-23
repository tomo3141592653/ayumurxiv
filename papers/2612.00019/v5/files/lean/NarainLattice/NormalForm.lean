import NarainLattice.Lattice
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.GCDMonoid.Nat
import Mathlib.RingTheory.PrincipalIdealDomain

/-!
# The normal form of a primitive Lagrangian

`exists_normalForm`: if `L` is an indecomposable primitive Lagrangian and one torus `o` is related
to every other torus (`L ∩ (U_o ⊕ U_k) ≠ 0`), then for some markings `(u_j, v_j)`

  `L = ℤ (∑ (g h_j u_j + b_j v_j)) ⊕ {∑ y_j v_j : h · y = 0}`,  `h` primitive, `h_j ≠ 0`, `g ≥ 1`.

`exists_normalForm_three`: for three tori the hypothesis on `o` holds automatically.
-/

open Module

namespace NarainLattice

/-! ### One torus -/

theorem exists_marking (x : ℤ × ℤ) (hx : x ≠ 0) :
    ∃ (u v : ℤ × ℤ) (c : ℤ), pr u v = 1 ∧ c ≠ 0 ∧ x = c • v := by
  obtain ⟨a, b⟩ := x
  have hd : (Int.gcd a b : ℤ) ≠ 0 := by
    intro h
    have : Int.gcd a b = 0 := by exact_mod_cast h
    rw [Int.gcd_eq_zero_iff] at this
    exact hx (by simp [this.1, this.2])
  obtain ⟨a', ha⟩ := Int.gcd_dvd_left (a := a) (b := b)
  obtain ⟨b', hb⟩ := Int.gcd_dvd_right (a := a) (b := b)
  have hbez := Int.gcd_eq_gcd_ab a b
  refine ⟨(Int.gcdB a b, -Int.gcdA a b), (a', b'), Int.gcd a b, ?_, hd, ?_⟩
  · apply mul_left_cancel₀ hd
    simp only [pr]
    linear_combination -hbez - Int.gcdA a b * ha - Int.gcdB a b * hb
  · ext
    · simpa using ha
    · simpa using hb

/-- Coordinates in a marking. -/
theorem eq_of_marking {u v : ℤ × ℤ} (h : pr u v = 1) (y : ℤ × ℤ) :
    y = pr y v • u + pr u y • v := by
  simp only [pr] at *
  ext
  · simp; linear_combination (-y.1) * h
  · simp; linear_combination (-y.2) * h

theorem pr_eq_zero_of_parallel {a b c : ℤ × ℤ} (ha : a ≠ 0) (hb : pr a b = 0) (hc : pr a c = 0) :
    pr b c = 0 := by
  simp only [pr] at *
  by_contra h
  apply ha
  have h1 : a.1 * (b.1 * c.2 - b.2 * c.1) = 0 := by linear_combination b.1 * hc - c.1 * hb
  have h2 : a.2 * (b.1 * c.2 - b.2 * c.1) = 0 := by linear_combination b.2 * hc - c.2 * hb
  ext
  · exact (mul_eq_zero.1 h1).resolve_right h
  · exact (mul_eq_zero.1 h2).resolve_right h

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem omega_single_left (j : ι) (a : ℤ × ℤ) (y : ι → ℤ × ℤ) :
    omega (Pi.single j a) y = pr a (y j) := by
  rw [omega, Finset.sum_eq_single j]
  · simp
  · intro k _ hk; simp [Pi.single_eq_of_ne hk]
  · simp

theorem omega_single_right (j : ι) (a : ℤ × ℤ) (y : ι → ℤ × ℤ) :
    omega y (Pi.single j a) = pr (y j) a := by
  rw [omega_comm, omega_single_left, ← pr_comm]

/-- No nonzero vector of an indecomposable `L` lies in a single torus. -/
theorem IsPrimLagrangian.eq_zero_of_single_mem [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (j : ι) (a : ℤ × ℤ)
    (ha : Pi.single j a ∈ L) : a = 0 := by
  classical
  by_contra h0
  have hp : ∀ y ∈ L, pr a (y j) = 0 := by
    intro y hy
    rw [← omega_single_left]; exact hL.isotropic _ ha y hy
  obtain ⟨k, hk⟩ := exists_ne j
  refine hi {j} ⟨j, rfl⟩ ⟨k, by simpa using hk⟩ ((splitAcross_iff _ _).2 fun x hx => ?_)
  rw [hL.mem_iff]
  intro y hy
  have e : omega (Pi.single j (x j)) y = 0 := by
    rw [omega_single_left]
    exact pr_eq_zero_of_parallel h0 (hp x hx) (hp y hy)
  convert e using 2
  funext i
  by_cases hij : i = j
  · subst hij; simp [restrict]
  · simp [restrict, hij]

/-! ### The normal form -/

/-- `{∑ y_j v_j : h · y = 0}`. -/
def fibrePart (v : ι → ℤ × ℤ) (h : ι → ℤ) : Submodule ℤ (ι → ℤ × ℤ) where
  carrier := {x | ∃ y : ι → ℤ, ∑ j, h j * y j = 0 ∧ x = fun j => y j • v j}
  add_mem' := by
    rintro _ _ ⟨y, hy, rfl⟩ ⟨z, hz, rfl⟩
    refine ⟨y + z, ?_, ?_⟩
    · simp [mul_add, Finset.sum_add_distrib, hy, hz]
    · funext j; simp [add_smul]
  zero_mem' := ⟨0, by simp, by funext j; simp⟩
  smul_mem' := by
    rintro c _ ⟨y, hy, rfl⟩
    refine ⟨c • y, ?_, ?_⟩
    · have : ∑ j, h j * (c • y) j = c * ∑ j, h j * y j := by
        rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun j _ => by simp; ring
      rw [this, hy, mul_zero]
    · funext j; simp [mul_smul]

/-- The first generator `∑ (g h_j u_j + b_j v_j)`. -/
def sectionVec (u v : ι → ℤ × ℤ) (g : ℤ) (h b : ι → ℤ) : ι → ℤ × ℤ :=
  fun j => (g * h j) • u j + b j • v j

/-- The lattice `ℤ (∑ (g h_j u_j + b_j v_j)) + {∑ y_j v_j : h · y = 0}`. -/
def normalForm (u v : ι → ℤ × ℤ) (g : ℤ) (h b : ι → ℤ) : Submodule ℤ (ι → ℤ × ℤ) :=
  Submodule.span ℤ {sectionVec u v g h b} ⊔ fibrePart v h

omit [DecidableEq ι] in
theorem mem_normalForm {u v : ι → ℤ × ℤ} {g : ℤ} {h b : ι → ℤ} {x : ι → ℤ × ℤ} :
    x ∈ normalForm u v g h b ↔ ∃ (m : ℤ) (y : ι → ℤ), ∑ j, h j * y j = 0 ∧
      x = m • sectionVec u v g h b + fun j => y j • v j := by
  rw [normalForm, Submodule.mem_sup]
  constructor
  · rintro ⟨a, ha, _, ⟨y, hy, rfl⟩, rfl⟩
    obtain ⟨m, rfl⟩ := Submodule.mem_span_singleton.1 ha
    exact ⟨m, y, hy, rfl⟩
  · rintro ⟨m, y, hy, rfl⟩
    exact ⟨_, Submodule.mem_span_singleton.2 ⟨m, rfl⟩, _, ⟨y, hy, rfl⟩, rfl⟩

/-- Two tori are related in `L` if `L ∩ (U_i ⊕ U_k) ≠ 0`. -/
def Related (L : Submodule ℤ (ι → ℤ × ℤ)) (i k : ι) : Prop :=
  ∃ x ∈ L, x ≠ 0 ∧ ∀ j, j ≠ i → j ≠ k → x j = 0

/-- The normal form, starting from given relations `l k ∈ L ∩ (U_o ⊕ U_k)`: the direction `v_k`
is the direction of the component of `l k` in `U_k`, and `v_o` that of the components in `U_o`. -/
theorem exists_normalForm_of [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (o : ι) (l : ι → ι → ℤ × ℤ)
    (hlL : ∀ k, l k ∈ L) (hl : ∀ k, k ≠ o → l k o ≠ 0 ∧ l k k ≠ 0 ∧
      l k = Pi.single o (l k o) + Pi.single k (l k k)) :
    ∃ (u v : ι → ℤ × ℤ) (g : ℤ) (h b : ι → ℤ), (∀ j, pr (u j) (v j) = 1) ∧ (∀ j, h j ≠ 0) ∧
      1 ≤ g ∧ Finset.univ.gcd h = 1 ∧ L = normalForm u v g h b ∧
      ∀ k, k ≠ o → (∃ c : ℤ, l k k = c • v k) ∧ ∃ c : ℤ, l k o = c • v o := by
  have hsing := hL.eq_zero_of_single_mem hi
  obtain ⟨k₀, hk₀⟩ := exists_ne o
  have hsup : ∀ k, k ≠ o → ∀ j, j ≠ o → j ≠ k → l k j = 0 := by
    intro k hk j h1 h2
    rw [(hl k hk).2.2]; simp [h1, h2]
  -- the directions `v_j`
  have ht : ∀ j, (if j = o then l k₀ o else l j j) ≠ 0 := by
    intro j
    by_cases hj : j = o
    · simpa [hj] using (hl k₀ hk₀).1
    · simpa [hj] using (hl j hj).2.1
  choose u v c huv hc hv using fun j => exists_marking _ (ht j)
  have hv0 : ∀ j, v j ≠ 0 := by
    intro j h; have := huv j; rw [h, pr_zero_right] at this; exact zero_ne_one this
  -- each relation is a combination of `v_o` and `v_k`
  have hab : ∀ k, k ≠ o → ∃ α β : ℤ, α ≠ 0 ∧ β ≠ 0 ∧ l k o = α • v o ∧ l k k = β • v k := by
    intro k hk
    have h2 : l k k = c k • v k := by have := hv k; simpa [hk] using this
    have h1 : pr (l k o) (v o) = 0 := by
      have e0 : l k₀ o = c o • v o := by have := hv o; simpa using this
      have : pr (l k o) (l k₀ o) = 0 := by
        by_cases hkk : k = k₀
        · rw [hkk]; simp
        · have h := hL.isotropic _ (hlL k) _ (hlL k₀)
          rw [omega, Finset.sum_eq_single o] at h
          · exact h
          · intro j _ hj
            by_cases hjk : j = k
            · rw [hsup k₀ hk₀ j hj (by rw [hjk]; exact hkk)]; simp
            · rw [hsup k hk j hj hjk]; simp
          · simp
      rw [e0, pr_smul_right] at this
      exact (mul_eq_zero.1 this).resolve_left (hc o)
    have h3 := eq_of_marking (huv o) (l k o)
    rw [h1, zero_smul, zero_add] at h3
    refine ⟨_, _, ?_, hc k, h3, h2⟩
    intro h; rw [h, zero_smul] at h3; exact (hl k hk).1 h3
  -- if `⟨x, v_j⟩ = 0` for all `x ∈ L`, then `v_j ∈ L`
  have hne : ∀ j, ¬ ∀ x ∈ L, pr (x j) (v j) = 0 := by
    intro j h
    refine hv0 j (hsing j (v j) ((hL.mem_iff _).2 fun y hy => ?_))
    rw [omega_single_left, pr_comm, h y hy, neg_zero]
  -- `⟨x, v_o⟩ = 0` forces all `⟨x, v_k⟩ = 0`
  have hstar : ∀ x ∈ L, pr (x o) (v o) = 0 → ∀ k, pr (x k) (v k) = 0 := by
    intro x hx h k
    by_cases hk : k = o
    · rw [hk]; exact h
    obtain ⟨α, β, -, hβ, h1, h2⟩ := hab k hk
    have e := hL.isotropic x hx _ (hlL k)
    rw [(hl k hk).2.2, omega_add_right, omega_single_right, omega_single_right, h1, h2,
      pr_smul_right, pr_smul_right, h, mul_zero, zero_add] at e
    exact (mul_eq_zero.1 e).resolve_left hβ
  have hstar' : ∀ x ∈ L, ∀ k, pr (x k) (v k) = 0 → pr (x o) (v o) = 0 := by
    intro x hx k h
    by_cases hk : k = o
    · rw [← hk]; exact h
    obtain ⟨α, β, hα, -, h1, h2⟩ := hab k hk
    have e := hL.isotropic x hx _ (hlL k)
    rw [(hl k hk).2.2, omega_add_right, omega_single_right, omega_single_right, h1, h2,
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
  have hgen : ∀ x ∈ L, ∃ m : ℤ, ∀ j, pr (x j) (v j) = m * pr (w j) (v j) := by
    intro x hx
    have : φ x ∈ L.map φ := ⟨x, hx, rfl⟩
    rw [hd] at this
    obtain ⟨m, hm⟩ := Submodule.mem_span_singleton.1 this
    refine ⟨m, fun j => ?_⟩
    have h0 : pr ((x - m • w) o) (v o) = 0 := by
      change φ (x - m • w) = 0
      rw [map_sub, map_smul, hwd, hm, sub_self]
    have := hstar _ (L.sub_mem hx (L.smul_mem m hwL)) h0 j
    rw [sub_eq_add_neg, ← neg_smul] at this
    simp only [Pi.add_apply, Pi.smul_apply, pr_add_left, pr_smul_left] at this
    linarith
  have hw0 : ∀ j, pr (w j) (v j) ≠ 0 := by
    intro j h
    have h1 := hstar w hwL (hstar' w hwL j h)
    refine hne j fun x hx => ?_
    obtain ⟨m, hm⟩ := hgen x hx
    rw [hm j, h1 j, mul_zero]
  obtain ⟨h, hh, hh1⟩ := Finset.extract_gcd (s := Finset.univ) (fun j => pr (w j) (v j)) ⟨o, by simp⟩
  set g := Finset.univ.gcd fun j => pr (w j) (v j) with hg
  have hg0 : g ≠ 0 := by
    intro h'
    exact hw0 o (by rw [hh o (by simp), h', zero_mul])
  have hgnn : 0 ≤ g := Int.nonneg_of_normalize_eq_self Finset.normalize_gcd
  have hh' : ∀ j, pr (w j) (v j) = g * h j := fun j => hh j (Finset.mem_univ j)
  have hw : w = sectionVec u v g h fun j => pr (u j) (w j) := by
    funext j
    rw [sectionVec, ← hh' j]; exact eq_of_marking (huv j) (w j)
  refine ⟨u, v, g, h, fun j => pr (u j) (w j), huv, ?_, by omega, hh1, ?_, fun k hk => by
    obtain ⟨α, β, -, -, h1, h2⟩ := hab k hk; exact ⟨⟨β, h2⟩, α, h1⟩⟩
  · intro j h'; exact hw0 j (by rw [hh' j, h', mul_zero])
  ext x
  rw [mem_normalForm, ← hw]
  constructor
  · intro hx
    obtain ⟨m, hm⟩ := hgen x hx
    have hx' := L.sub_mem hx (L.smul_mem m hwL)
    have hy : (x - m • w) = fun j => pr (u j) ((x - m • w) j) • v j := by
      funext j
      have h1 := eq_of_marking (huv j) ((x - m • w) j)
      have h2 : pr ((x - m • w) j) (v j) = 0 := by
        rw [sub_eq_add_neg, ← neg_smul]
        simp only [Pi.add_apply, Pi.smul_apply, pr_add_left, pr_smul_left, hm j]; ring
      rw [h2, zero_smul, zero_add] at h1
      exact h1
    refine ⟨m, fun j => pr (u j) ((x - m • w) j), ?_, ?_⟩
    · have e := hL.isotropic w hwL _ hx'
      rw [hy, omega] at e
      apply mul_left_cancel₀ hg0
      rw [mul_zero, ← e, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [pr_smul_right, hh' j]; ring
    · rw [← hy]; abel
  · rintro ⟨m, y, hy, rfl⟩
    refine L.add_mem (L.smul_mem m hwL) ((hL.mem_iff _).2 fun z hz => ?_)
    obtain ⟨m', hm'⟩ := hgen z hz
    have : omega (fun j => y j • v j) z = -(m' * g) * ∑ j, h j * y j := by
      rw [omega, Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [pr_smul_left, pr_comm, hm' j, hh' j]; ring
    rw [this, hy, mul_zero]

/-- **Normal form.**  One torus related to all the others is enough. -/
theorem exists_normalForm [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (o : ι)
    (hrel : ∀ k, k ≠ o → Related L o k) :
    ∃ (u v : ι → ℤ × ℤ) (g : ℤ) (h b : ι → ℤ), (∀ j, pr (u j) (v j) = 1) ∧ (∀ j, h j ≠ 0) ∧
      1 ≤ g ∧ Finset.univ.gcd h = 1 ∧ L = normalForm u v g h b := by
  have hsing := hL.eq_zero_of_single_mem hi
  -- the relations between `o` and `k`
  have H : ∀ k, ∃ x ∈ L, k ≠ o → x o ≠ 0 ∧ x k ≠ 0 ∧
      x = Pi.single o (x o) + Pi.single k (x k) := by
    intro k
    by_cases hk : k = o
    · exact ⟨0, L.zero_mem, fun h => absurd hk h⟩
    obtain ⟨x, hx, hx0, hs⟩ := hrel k hk
    have e : x = Pi.single o (x o) + Pi.single k (x k) := by
      funext j
      by_cases h1 : j = o
      · subst h1; simp [Pi.single_eq_of_ne (Ne.symm hk)]
      · by_cases h2 : j = k
        · subst h2; simp [Pi.single_eq_of_ne hk]
        · simp [h1, h2, hs j h1 h2]
    refine ⟨x, hx, fun _ => ⟨fun h => ?_, fun h => ?_, e⟩⟩
    · rw [h, Pi.single_zero, zero_add] at e
      have : x k = 0 := hsing k _ (e ▸ hx)
      rw [this, Pi.single_zero] at e; exact hx0 e
    · rw [h, Pi.single_zero, add_zero] at e
      have : x o = 0 := hsing o _ (e ▸ hx)
      rw [this, Pi.single_zero] at e; exact hx0 e
  choose l hlL hl using H
  obtain ⟨u, v, g, h, b, h1, h2, h3, h4, h5, -⟩ := exists_normalForm_of hL hi o l hlL hl
  exact ⟨u, v, g, h, b, h1, h2, h3, h4, h5⟩

omit [DecidableEq ι] in
/-- If the rank `n` exceeds `2`, some nonzero vector of `L` has no component on a given torus. -/
theorem IsPrimLagrangian.exists_vanishing {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hn : 2 < Fintype.card ι) (j : ι) : ∃ x ∈ L, x ≠ 0 ∧ x j = 0 := by
  by_contra! hc
  let f : L →ₗ[ℤ] ℤ × ℤ := (LinearMap.proj j).comp L.subtype
  have hf : Function.Injective f := by
    rw [injective_iff_map_eq_zero]
    intro x hx
    by_contra h
    exact hc x x.2 (by simpa using h) hx
  have := LinearMap.finrank_le_finrank_of_injective hf
  rw [hL.finrank_eq] at this
  simp [Module.finrank_prod] at this
  omega

/-- **Three tori** are pairwise related (here: the first one with the others). -/
theorem related_three {L : Submodule ℤ (Fin 3 → ℤ × ℤ)} (hL : IsPrimLagrangian L) (k : Fin 3)
    (hk : k ≠ 0) : Related L 0 k := by
  obtain ⟨j, hj⟩ : ∃ j : Fin 3, ∀ i, i ≠ 0 → i ≠ k → i = j := by
    revert hk; revert k; decide
  obtain ⟨x, hx, hx0, hxj⟩ := hL.exists_vanishing (by simp) j
  exact ⟨x, hx, hx0, fun i h1 h2 => by rw [hj i h1 h2]; exact hxj⟩

/-- **Three tori**: every indecomposable primitive Lagrangian has the normal form. -/
theorem exists_normalForm_three {L : Submodule ℤ (Fin 3 → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) :
    ∃ (u v : Fin 3 → ℤ × ℤ) (g : ℤ) (h b : Fin 3 → ℤ), (∀ j, pr (u j) (v j) = 1) ∧
      (∀ j, h j ≠ 0) ∧ 1 ≤ g ∧ Finset.univ.gcd h = 1 ∧ L = normalForm u v g h b :=
  exists_normalForm hL hi 0 (related_three hL)

end NarainLattice
