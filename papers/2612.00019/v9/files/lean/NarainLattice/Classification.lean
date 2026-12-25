import NarainLattice.ShortestTerm
import NarainLattice.MinimalCount
import NarainLattice.Converse

/-!
# Theorems 1 and 2: the lattices with `H² = n²` and `H² = n² + 1`

If `H² ≤ n² + 1`, some torus `o` is related to every other torus by a vector whose two components
are multiples of coordinate vectors.  So `L` has a normal form in coordinate frames, where
`H² = (b · h)² + g² (∑ h_j²)²`, and both theorems can be read off.
-/

open Module Matrix

namespace NarainLattice

/-- The oriented frames `(e, f)` and `(f, -e)`: first vector. -/
def frU (t : Bool) : ℤ × ℤ := if t then (0, 1) else (1, 0)
/-- The oriented frames `(e, f)` and `(f, -e)`: second vector. -/
def frV (t : Bool) : ℤ × ℤ := if t then (-1, 0) else (0, 1)

theorem pr_frame (t : Bool) : pr (frU t) (frV t) = 1 := by cases t <;> decide

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### Changing the marking -/

/-- A multiple of a coordinate vector with primitive direction `v`: then `v` is `±` that vector. -/
theorem eq_smul_of_parallel {u v u₀ v₀ : ℤ × ℤ} (h : pr u v = 1) (h₀ : pr u₀ v₀ = 1)
    (hp : pr v v₀ = 0) : (pr u v₀) ^ 2 = 1 ∧ v = pr u v₀ • v₀ := by
  have e1 := eq_of_marking h₀ v
  rw [hp, zero_smul, zero_add] at e1
  have e2 : pr u v₀ * pr u₀ v = 1 := by
    have := h
    rw [e1, pr_smul_right] at this
    linear_combination this
  have h3 : pr u v₀ = pr u₀ v := by
    rcases Int.isUnit_iff.1 (IsUnit.of_mul_eq_one _ e2) with e | e <;> rw [e] at e2 ⊢ <;> omega
  refine ⟨by rw [sq]; nth_rewrite 2 [h3]; exact e2, by rw [h3]; exact e1⟩

omit [DecidableEq ι] in
/-- The normal form in another marking with the same directions. -/
theorem normalForm_reframe {u v u₀ v₀ : ι → ℤ × ℤ} (g : ℤ) (h b : ι → ℤ)
    (huv : ∀ j, pr (u j) (v j) = 1) (h₀ : ∀ j, pr (u₀ j) (v₀ j) = 1)
    (hp : ∀ j, pr (v j) (v₀ j) = 0) :
    normalForm u v g h b = normalForm u₀ v₀ g (fun j => pr (u j) (v₀ j) * h j)
      (fun j => g * h j * pr (u₀ j) (u j) + b j * pr (u j) (v₀ j)) := by
  have H := fun j => eq_smul_of_parallel (huv j) (h₀ j) (hp j)
  rw [normalForm, normalForm]
  congr 1
  · congr 2
    funext j
    have e1 := eq_of_marking (h₀ j) (u j)
    simp only [sectionVec]
    nth_rewrite 1 [e1]
    rw [(H j).2]
    module
  · ext x
    constructor
    · rintro ⟨y, hy, rfl⟩
      refine ⟨fun j => pr (u j) (v₀ j) * y j, ?_, ?_⟩
      · rw [← hy]; refine Finset.sum_congr rfl fun j _ => ?_
        linear_combination (h j * y j) * (H j).1
      · funext j
        nth_rewrite 1 [(H j).2]
        rw [smul_smul, mul_comm]
    · rintro ⟨y, hy, rfl⟩
      refine ⟨fun j => pr (u j) (v₀ j) * y j, ?_, ?_⟩
      · rw [← hy]; exact Finset.sum_congr rfl fun j _ => by ring
      · funext j
        rw [(H j).2]
        rw [smul_smul]; congr 1
        linear_combination (-(y j)) * (H j).1

omit [DecidableEq ι] in
/-- The normal form depends on `b` only through `b · h`. -/
theorem normalForm_congr {u v : ι → ℤ × ℤ} {g : ℤ} {h b b' : ι → ℤ}
    (hb : ∑ j, b j * h j = ∑ j, b' j * h j) : normalForm u v g h b = normalForm u v g h b' := by
  have key : ∀ b b' : ι → ℤ, ∑ j, b j * h j = ∑ j, b' j * h j →
      normalForm u v g h b ≤ normalForm u v g h b' := by
    intro b b' hb x hx
    obtain ⟨m, y, hy, rfl⟩ := mem_normalForm.1 hx
    refine mem_normalForm.2 ⟨m, fun j => y j + m * (b j - b' j), ?_, ?_⟩
    · have : ∀ j, h j * (y j + m * (b j - b' j)) = h j * y j + (m * (b j * h j) -
          m * (b' j * h j)) := fun j => by ring
      simp only [this, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hy, hb]
      ring
    · funext j
      simp only [Pi.add_apply, Pi.smul_apply, sectionVec]
      module
  exact le_antisymm (key b b' hb) (key b' b hb.symm)

/-! ### The height in coordinate frames -/

theorem heightSq_frame [Nonempty ι] {t : ι → Bool} {g : ℤ} {h b : ι → ℤ} (hh : ∀ j, h j ≠ 0)
    (hg : g ≠ 0) (hgcd : Finset.univ.gcd h = 1)
    (β : Basis ι ℤ (normalForm (fun j => frU (t j)) (fun j => frV (t j)) g h b)) :
    heightSq (fun i => (β i : ι → ℤ × ℤ)) =
      (((∑ j, b j * h j) ^ 2 + (g * ∑ j, h j ^ 2) ^ 2 : ℤ) : ℝ) := by
  obtain ⟨z, hz⟩ := Finset.gcd_eq_sum_mul Finset.univ h
  rw [hgcd] at hz
  have hz' : ∑ j, h j * z j = 1 := by rw [hz]
  have huv : ∀ j, pr (frU (t j)) (frV (t j)) = 1 := fun j => pr_frame (t j)
  have hv : ∀ j, frV (t j) ≠ 0 := fun j => by cases t j <;> decide
  rw [heightSq_eq_of_basis β (nfBasis (b := b) huv hh hg hz')]
  simp only [nfBasis_apply]
  rw [heightSq, det_nfBasis hv hz', map_mul, map_prod]
  have h1 : ∀ j, Complex.normSq (toC (frV (t j))) = 1 := by
    intro j; rw [normSq_toC]; cases t j <;> simp [frV]
  have h2 : ∀ j, toC (frU (t j)) / toC (frV (t j)) = Complex.I := by
    intro j
    have h0 : toC (frV (t j)) ≠ 0 := by
      intro h0; have := h1 j; rw [h0] at this; simp at this
    rw [div_eq_iff h0]
    cases t j <;> apply Complex.ext <;> simp [toC, frU, frV]
  simp only [h1, h2, Finset.prod_const_one, one_mul]
  rw [← Finset.sum_mul]
  have e : (∑ j, (b j * h j : ℂ) + g * ((∑ j, (h j : ℂ) ^ 2) * Complex.I)) =
      ⟨((∑ j, b j * h j : ℤ) : ℝ), ((g * ∑ j, h j ^ 2 : ℤ) : ℝ)⟩ := by
    rw [Complex.mk_eq_add_mul_I]; push_cast; ring
  rw [e, Complex.normSq_mk]
  push_cast; ring

/-! ### Short lattices have relations in coordinate directions -/

theorem fp_not (s : Bool) (a : ℤ × ℤ) : fp (!s) a = if s then fq s a else -fq s a := by
  cases s <;> simp [fp, fq]
theorem fq_not (s : Bool) (a : ℤ × ℤ) : fq (!s) a = if s then -fp s a else fp s a := by
  cases s <;> simp [fp, fq]

theorem exists_relations [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (β : Basis ι ℤ L)
    (hH : heightSq (fun i => (β i : ι → ℤ × ℤ)) ≤ (Fintype.card ι : ℝ) ^ 2 + 1) :
    ∃ (o : ι) (t : ι → Bool) (l : ι → ι → ℤ × ℤ), (∀ k, l k ∈ L) ∧ ∀ k, k ≠ o →
      (∀ j, j ≠ o → j ≠ k → l k j = 0) ∧ l k o ≠ 0 ∧ l k k ≠ 0 ∧
      fq (t o) (l k o) = 0 ∧ fq (t k) (l k k) = 0 := by
  obtain ⟨σ, B, hB, hconn, hgraph, ⟨N, hN, hx⟩, hc⟩ := exists_graph hL hi β
  choose x hxL hxp using hx
  have hcard : (basesIn (colVec B) (Fintype.card ι) (base₀ ι) Finset.univ).card ≤
      Fintype.card ι ^ 2 + 1 := by exact_mod_cast hc.trans hH
  have hxq : ∀ k j, (fq (σ j) (x k j) : ℚ) = N * B k j := by
    intro k j
    rw [hgraph _ (hxL k), Finset.sum_eq_single k]
    · rw [hxp]; simp
    · intro i _ hik; rw [hxp]; simp [hik]
    · simp
  have hNq : (N : ℚ) ≠ 0 := by exact_mod_cast hN
  rcases star_or_rank_one hB hconn hcard with ⟨o, ho⟩ | ⟨hne, hrk⟩
  · -- a star
    have hq0 : ∀ k, k ≠ o → ∀ j, j ≠ o → fq (σ j) (x k j) = 0 := by
      intro k hk j hj
      have := hxq k j
      rw [(ho k hk).2 j hj, mul_zero] at this
      exact_mod_cast this
    refine ⟨o, fun j => if j = o then !(σ o) else σ j, x, hxL, fun k hk => ⟨?_, ?_, ?_, ?_, ?_⟩⟩
    · intro j hj hjk
      exact frame_eq_zero (σ j) (by rw [hxp]; simp [hjk]) (hq0 k hk j hj)
    · intro h0
      have := hxq k o
      rw [h0] at this
      have h1 : fq (σ o) (0 : ℤ × ℤ) = 0 := by cases σ o <;> simp [fq]
      rw [h1] at this
      exact mul_ne_zero hNq (ho k hk).1 (by simpa using this.symm)
    · intro h0
      have := hxp k k
      rw [h0] at this
      have h1 : fp (σ k) (0 : ℤ × ℤ) = 0 := by cases σ k <;> simp [fp]
      rw [h1] at this
      exact hN (by simpa using this.symm)
    · have h1 : fp (σ o) (x k o) = 0 := by rw [hxp]; simp [Ne.symm hk]
      simp only [ite_true]
      rw [fq_not, h1]; simp
    · simp only [hk, ite_false]
      exact hq0 k hk k hk
  · -- rank one
    obtain ⟨o⟩ : Nonempty ι := inferInstance
    let l : ι → ι → ℤ × ℤ := fun k => fq (σ o) (x o o) • x k - fq (σ o) (x k o) • x o
    have hlp : ∀ k j, fp (σ j) (l k j) =
        fq (σ o) (x o o) * (if j = k then N else 0) - fq (σ o) (x k o) * (if j = o then N else 0) := by
      intro k j
      rw [← hxp k j, ← hxp o j, ← fp_smul, ← fp_smul]
      simp only [l, sub_eq_add_neg, Pi.add_apply, Pi.neg_apply, Pi.smul_apply, fp_add]
      congr 1
      cases σ j <;> simp [fp]
    have hlq : ∀ k j, fq (σ j) (l k j) = 0 := by
      intro k j
      have e : fq (σ j) (l k j) = fq (σ o) (x o o) * fq (σ j) (x k j) -
          fq (σ o) (x k o) * fq (σ j) (x o j) := by
        rw [← fq_smul, ← fq_smul]
        simp only [l, sub_eq_add_neg, Pi.add_apply, Pi.neg_apply, Pi.smul_apply, fq_add]
        congr 1
        cases σ j <;> simp [fq]
      have e' : (fq (σ j) (l k j) : ℚ) = 0 := by
        rw [e]; push_cast
        rw [hxq, hxq, hxq, hxq]
        linear_combination (N : ℚ) ^ 2 * hrk o k o j
      exact_mod_cast e'
    have hqne : ∀ k, fq (σ o) (x k o) ≠ 0 := by
      intro k h0
      have := hxq k o
      rw [h0] at this
      exact mul_ne_zero hNq (hne k o) (by simpa using this.symm)
    have hz : ∀ j, fp (σ j) (0 : ℤ × ℤ) = 0 := fun j => by cases σ j <;> simp [fp]
    refine ⟨o, σ, l, fun k => L.sub_mem (L.smul_mem _ (hxL k)) (L.smul_mem _ (hxL o)),
      fun k hk => ⟨fun j hj hjk => ?_, fun h0 => ?_, fun h0 => ?_, hlq k o, hlq k k⟩⟩
    · exact frame_eq_zero (σ j) (by rw [hlp]; simp [hj, hjk]) (hlq k j)
    · have := hlp k o
      rw [h0, hz] at this
      simp [Ne.symm hk, hqne k, hN] at this
    · have := hlp k k
      rw [h0, hz] at this
      simp [hk, hqne o, hN] at this

theorem fq_smul_frV (t : Bool) (a : ℤ × ℤ) (h : fq t a = 0) : pr a (frV t) = 0 := by
  cases t <;> simp_all [fq, frV, pr]

/-- A lattice with `H² ≤ n² + 1` has a normal form in coordinate frames with `g = 1`, `h_j = ±1`,
and `H² = n² + (b · h)²`. -/
theorem exists_frame_normalForm [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (β : Basis ι ℤ L)
    (hH : heightSq (fun i => (β i : ι → ℤ × ℤ)) ≤ (Fintype.card ι : ℝ) ^ 2 + 1) :
    ∃ (t : ι → Bool) (s b : ι → ℤ), (∀ j, s j ^ 2 = 1) ∧
      L = normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s b := by
  obtain ⟨o, t, l, hlL, hl⟩ := exists_relations hL hi β hH
  obtain ⟨u, v, g, h, b, huv, hh, hg, hgcd, hLn, hdir⟩ := exists_normalForm_of hL hi o l hlL
    (fun k hk => by
      obtain ⟨h1, h2, h3, -, -⟩ := hl k hk
      refine ⟨h2, h3, funext fun j => ?_⟩
      by_cases hj : j = o
      · subst hj; simp [Pi.single_eq_of_ne (Ne.symm hk)]
      · by_cases hjk : j = k
        · subst hjk; simp [Pi.single_eq_of_ne hj]
        · simp [hj, hjk, h1 j hj hjk])
  -- the directions are coordinate directions
  have hp : ∀ j, pr (v j) (frV (t j)) = 0 := by
    have key : ∀ (a : ℤ × ℤ) (c : ℤ) (j : ι), a ≠ 0 → a = c • v j → fq (t j) a = 0 →
        pr (v j) (frV (t j)) = 0 := by
      intro a c j ha hac hq
      have := fq_smul_frV _ _ hq
      rw [hac, pr_smul_left] at this
      refine (mul_eq_zero.1 this).resolve_left ?_
      rintro rfl
      exact ha (by rw [hac, zero_smul])
    intro j
    by_cases hj : j = o
    · obtain ⟨k, hk⟩ := exists_ne o
      obtain ⟨-, h2, -, h4, -⟩ := hl k hk
      obtain ⟨c, hc⟩ := (hdir k hk).2
      rw [hj]; exact key _ c o h2 hc h4
    · obtain ⟨-, -, h3, -, h5⟩ := hl j hj
      obtain ⟨c, hc⟩ := (hdir j hj).1
      exact key _ c j h3 hc h5
  have hfr : ∀ j, pr (frU (t j)) (frV (t j)) = 1 := fun j => pr_frame _
  have hε := fun j => (eq_smul_of_parallel (huv j) (hfr j) (hp j)).1
  rw [normalForm_reframe g h b huv hfr hp] at hLn
  set h' : ι → ℤ := fun j => pr (u j) (frV (t j)) * h j with hh'
  set b' : ι → ℤ := fun j => g * h j * pr (frU (t j)) (u j) + b j * pr (u j) (frV (t j))
  have hsq : ∀ j, h' j ^ 2 = h j ^ 2 := fun j => by
    rw [hh']; linear_combination (h j ^ 2) * hε j
  have hh0 : ∀ j, h' j ≠ 0 := fun j h0 => hh j (by
    have := hsq j; rw [h0] at this; exact pow_eq_zero_iff (two_ne_zero) |>.1 (by linarith))
  have hgcd' : Finset.univ.gcd h' = 1 := by
    have hd : Finset.univ.gcd h' ∣ 1 := by
      rw [← hgcd]
      refine Finset.dvd_gcd fun j _ => ?_
      have : h j = pr (u j) (frV (t j)) * h' j := by
        rw [hh']; linear_combination (-(h j)) * hε j
      rw [this]
      exact Dvd.dvd.mul_left (Finset.gcd_dvd (Finset.mem_univ j)) _
    exact Int.eq_one_of_dvd_one (Int.nonneg_of_normalize_eq_self Finset.normalize_gcd) hd
  subst hLn
  rw [heightSq_frame hh0 (by omega) hgcd' β] at hH
  have hH' : (∑ j, b' j * h' j) ^ 2 + (g * ∑ j, h' j ^ 2) ^ 2 ≤ (Fintype.card ι : ℤ) ^ 2 + 1 := by
    exact_mod_cast hH
  have hpos : ∀ j, 1 ≤ h' j ^ 2 := fun j => by
    have := hh0 j; have : 0 < h' j ^ 2 := by positivity
    omega
  have hsum : (Fintype.card ι : ℤ) ≤ ∑ j, h' j ^ 2 := by
    have := Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => hpos j
    simpa using this
  have hn : (1 : ℤ) ≤ Fintype.card ι := by exact_mod_cast Fintype.card_pos
  have hle : g * ∑ j, h' j ^ 2 ≤ Fintype.card ι := by
    by_contra! hlt
    nlinarith [sq_nonneg (∑ j, b' j * h' j)]
  have hg1 : g = 1 := by nlinarith
  have hsum' : ∑ j, h' j ^ 2 = Fintype.card ι := by rw [hg1, one_mul] at hle; omega
  have hone : ∀ j, h' j ^ 2 = 1 := by
    have h1 : ∑ j, (h' j ^ 2 - 1) = 0 := by simp [Finset.sum_sub_distrib, hsum']
    have h2 := (Finset.sum_eq_zero_iff_of_nonneg fun j _ => by linarith [hpos j]).1 h1
    intro j; linarith [h2 j (Finset.mem_univ j)]
  exact ⟨t, h', b', hone, by rw [hg1]⟩

/-! ### The two theorems -/

omit [DecidableEq ι] in
theorem gcd_eq_one_of_sq [Nonempty ι] {s : ι → ℤ} (hs : ∀ j, s j ^ 2 = 1) :
    Finset.univ.gcd s = 1 := by
  obtain ⟨o⟩ := ‹Nonempty ι›
  have h1 : Finset.univ.gcd s ∣ 1 :=
    (Finset.gcd_dvd (Finset.mem_univ o)).trans ⟨s o, by rw [← hs o]; ring⟩
  exact Int.eq_one_of_dvd_one (Int.nonneg_of_normalize_eq_self Finset.normalize_gcd) h1

/-- The lattices of Theorems 1 and 2 are indecomposable primitive Lagrangians. -/
theorem frame_isPrimLagrangian [Nonempty ι] (t : ι → Bool) {s : ι → ℤ} (b : ι → ℤ)
    (hs : ∀ j, s j ^ 2 = 1) :
    IsPrimLagrangian (normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s b) ∧
      Indecomposable (normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s b) := by
  have h0 : ∀ j, s j ≠ 0 := fun j h => by have := hs j; rw [h] at this; norm_num at this
  exact ⟨isPrimLagrangian_normalForm (fun j => pr_frame _) h0 one_ne_zero (gcd_eq_one_of_sq hs)
      isCoprime_one_left,
    indecomposable_normalForm (fun j => pr_frame _) h0 one_ne_zero (gcd_eq_one_of_sq hs)
      isCoprime_one_left⟩

/-- Their height: `H² = n² + (b · s)²`. -/
theorem heightSq_of_signs [Nonempty ι] {t : ι → Bool} {s b : ι → ℤ} (hs : ∀ j, s j ^ 2 = 1)
    (β : Basis ι ℤ (normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s b)) :
    heightSq (fun i => (β i : ι → ℤ × ℤ)) =
      (Fintype.card ι : ℝ) ^ 2 + ((∑ j, b j * s j : ℤ) : ℝ) ^ 2 := by
  have h0 : ∀ j, s j ≠ 0 := fun j h => by have := hs j; rw [h] at this; norm_num at this
  rw [heightSq_frame h0 one_ne_zero (gcd_eq_one_of_sq hs) β]
  simp only [hs, Finset.sum_const, Finset.card_univ]
  push_cast; simp; ring

/-- **Theorem 1, equality.**  `H² = n²` exactly for the lattices
`ℤ (∑ s_j u_j) ⊕ {∑ y_j v_j : s · y = 0}` with coordinate frames `(u_j, v_j)` and signs `s_j`. -/
theorem heightSq_eq_sq_iff [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (β : Basis ι ℤ L) :
    heightSq (fun i => (β i : ι → ℤ × ℤ)) = (Fintype.card ι : ℝ) ^ 2 ↔
      ∃ (t : ι → Bool) (s : ι → ℤ), (∀ j, s j ^ 2 = 1) ∧
        L = normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s 0 := by
  constructor
  · intro h
    obtain ⟨t, s, b, hs, rfl⟩ := exists_frame_normalForm hL hi β (by rw [h]; linarith)
    rw [heightSq_of_signs hs β] at h
    have h1 : ((∑ j, b j * s j : ℤ) : ℝ) ^ 2 = 0 := by linarith
    have h2 : ∑ j, b j * s j = 0 := by exact_mod_cast (pow_eq_zero_iff two_ne_zero).1 h1
    exact ⟨t, s, hs, normalForm_congr (by rw [h2]; simp)⟩
  · rintro ⟨t, s, hs, rfl⟩
    rw [heightSq_of_signs hs β]; simp

/-- **Theorem 1, the gap**: every other indecomposable `L` has `H² ≥ n² + 1`. -/
theorem sq_add_one_le_heightSq [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (β : Basis ι ℤ L)
    (hne : ¬ ∃ (t : ι → Bool) (s : ι → ℤ), (∀ j, s j ^ 2 = 1) ∧
      L = normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s 0) :
    (Fintype.card ι : ℝ) ^ 2 + 1 ≤ heightSq (fun i => (β i : ι → ℤ × ℤ)) := by
  by_contra! hlt
  obtain ⟨t, s, b, hs, hLn⟩ := exists_frame_normalForm hL hi β hlt.le
  subst hLn
  rw [heightSq_of_signs hs β] at hlt
  have h1 : ((∑ j, b j * s j : ℤ) : ℝ) ^ 2 < 1 := by linarith
  have h2 : (∑ j, b j * s j) ^ 2 < 1 := by exact_mod_cast h1
  have h3 : ∑ j, b j * s j = 0 := by
    by_contra h
    have : 0 < (∑ j, b j * s j) ^ 2 := by positivity
    omega
  exact hne ⟨t, s, hs, normalForm_congr (by rw [h3]; simp)⟩

/-- **Theorem 2.**  `H² = n² + 1` exactly for the lattices
`ℤ (∑ (s_j u_j + b_j v_j)) ⊕ {∑ y_j v_j : s · y = 0}` with `b · s = ±1`. -/
theorem heightSq_eq_sq_add_one_iff [Nontrivial ι] {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (β : Basis ι ℤ L) :
    heightSq (fun i => (β i : ι → ℤ × ℤ)) = (Fintype.card ι : ℝ) ^ 2 + 1 ↔
      ∃ (t : ι → Bool) (s b : ι → ℤ), (∀ j, s j ^ 2 = 1) ∧ (∑ j, b j * s j) ^ 2 = 1 ∧
        L = normalForm (fun j => frU (t j)) (fun j => frV (t j)) 1 s b := by
  constructor
  · intro h
    obtain ⟨t, s, b, hs, rfl⟩ := exists_frame_normalForm hL hi β h.le
    rw [heightSq_of_signs hs β] at h
    refine ⟨t, s, b, hs, ?_, rfl⟩
    have h1 : ((∑ j, b j * s j : ℤ) : ℝ) ^ 2 = 1 := by linarith
    exact_mod_cast h1
  · rintro ⟨t, s, b, hs, hb, rfl⟩
    rw [heightSq_of_signs hs β]
    congr 1
    exact_mod_cast hb

end NarainLattice
