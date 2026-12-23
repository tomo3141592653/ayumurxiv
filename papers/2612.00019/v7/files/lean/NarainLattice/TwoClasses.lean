import NarainLattice.CutGram
import NarainLattice.Ineq

/-!
# Exactly two classes (Theorem C1)

Let `L` be an indecomposable primitive Lagrangian on `n ≥ 4` tori whose tori fall into exactly two
classes `a` and `b = aᶜ` of related tori.  Then both classes have at least two tori and

  `H(L) ≥ |a| |b| + 1 ≥ 2n - 3`.

* `two_classes_ineq` : the inequality between real numbers behind the bound.
* `two_le_card_of_two_classes` : no class is a single torus.
* `two_classes_covolSq_ge` : `(|a| |b| + 1)² ≤ H(L)²`.
* `two_classes_covolSq_ge'` : `(2n - 3)² ≤ H(L)²`.
-/

open Module

namespace NarainLattice

/-! ### The inequality -/

theorem one_le_sq_cast {k : ℤ} (hk : k ≠ 0) : (1 : ℝ) ≤ (k : ℝ) ^ 2 := by
  have h1 : (0 : ℤ) < k ^ 2 := by positivity
  have h2 : (1 : ℤ) ≤ k ^ 2 := by linarith
  exact_mod_cast h2

/-- With `Σ = S_a S_b`: if `E F = G K + δ²` for nonzero integers `G`, `δ`, and `Q ≥ 1`,
`Q Σ² ≥ P² ≥ 1`, then `Q [(K - G Σ)² + (S_b F + S_a E)²] ≥ (P + 1)²`. -/
theorem two_classes_ineq (G δ : ℤ) (hG : G ≠ 0) (hδ : δ ≠ 0) (K E F Sa Sb Q P : ℝ)
    (hEF : E * F = G * K + (δ : ℝ) ^ 2) (hSa : 0 < Sa) (hSb : 0 < Sb) (hQ : 1 ≤ Q) (hP : 1 ≤ P)
    (hQP : P ^ 2 ≤ Q * (Sa * Sb) ^ 2) :
    (P + 1) ^ 2 ≤ Q * ((K - G * (Sa * Sb)) ^ 2 + (Sb * F + Sa * E) ^ 2) := by
  have hδ1 : (1 : ℝ) ≤ (δ : ℝ) ^ 2 := one_le_sq_cast hδ
  have h4 : 4 * (Sa * Sb) * (E * F) ≤ (Sb * F + Sa * E) ^ 2 := by
    nlinarith [sq_nonneg (Sb * F - Sa * E)]
  obtain ⟨S, hS⟩ : ∃ S : ℝ, S = Sa * Sb := ⟨_, rfl⟩
  rw [← hS] at hQP h4 ⊢
  have hS0 : 0 < S := by rw [hS]; exact mul_pos hSa hSb
  have hQS : P ≤ Q * S := by
    by_contra hc
    push_neg at hc
    have h1 : 0 ≤ Q * S := mul_nonneg (by linarith) hS0.le
    have h2 : 0 ≤ (Q - 1) * (Q * S ^ 2) :=
      mul_nonneg (by linarith) (mul_nonneg (by linarith) (sq_nonneg S))
    nlinarith [mul_pos (sub_pos.2 hc) (by linarith : 0 < P + Q * S)]
  obtain ⟨T, hT⟩ : ∃ T : ℝ, T = (K - G * S) ^ 2 + (Sb * F + Sa * E) ^ 2 := ⟨_, rfl⟩
  rw [← hT]
  have goal1 : S ^ 2 + 4 * S ≤ T → (P + 1) ^ 2 ≤ Q * T := by
    intro h
    have h1 : Q * (S ^ 2 + 4 * S) ≤ Q * T := mul_le_mul_of_nonneg_left h (by linarith)
    nlinarith
  have goal2 : 4 * S ^ 2 ≤ T → (P + 1) ^ 2 ≤ Q * T := by
    intro h
    have h1 : Q * (4 * S ^ 2) ≤ Q * T := mul_le_mul_of_nonneg_left h (by linarith)
    nlinarith [mul_nonneg (sub_nonneg.2 hP) (by linarith : (0 : ℝ) ≤ 3 * P + 1)]
  have goal3 : (S + 1) ^ 2 ≤ T → (P + 1) ^ 2 ≤ Q * T := by
    intro h
    have h1 : Q * (S + 1) ^ 2 ≤ Q * T := mul_le_mul_of_nonneg_left h (by linarith)
    nlinarith
  have e1 : (K - G * S) ^ 2 = K ^ 2 - 2 * ((G : ℝ) * K * S) + (G : ℝ) ^ 2 * S ^ 2 := by ring
  have h5 : 4 * S * ((G : ℝ) * K + (δ : ℝ) ^ 2) ≤ (Sb * F + Sa * E) ^ 2 := by
    rw [← hEF]; exact h4
  have h8 : 0 ≤ S * ((δ : ℝ) ^ 2 - 1) := mul_nonneg hS0.le (by linarith)
  rcases le_or_gt 0 ((G : ℝ) * K) with hGK | hGK
  · apply goal1
    have h6 : 0 ≤ (G : ℝ) * K * S := mul_nonneg hGK hS0.le
    have h7 : 0 ≤ ((G : ℝ) ^ 2 - 1) * S ^ 2 :=
      mul_nonneg (by linarith [one_le_sq_cast hG]) (sq_nonneg S)
    rw [hT, e1]
    nlinarith [sq_nonneg K]
  · have hm : 0 < -((G : ℝ) * K) := by linarith
    have hmS : 0 < -((G : ℝ) * K * S) := by nlinarith [mul_pos hm hS0]
    have hT1 : K ^ 2 - 2 * ((G : ℝ) * K * S) + (G : ℝ) ^ 2 * S ^ 2 ≤ T := by
      rw [hT, e1]
      nlinarith [sq_nonneg (Sb * F + Sa * E)]
    have hGcases : (4 : ℝ) ≤ (G : ℝ) ^ 2 ∨ (G : ℝ) ^ 2 = 1 := by
      have : G ≤ -2 ∨ G = -1 ∨ G = 1 ∨ 2 ≤ G := by omega
      rcases this with h | h | h | h
      · left
        have : (G : ℝ) ≤ -2 := by exact_mod_cast h
        nlinarith
      · right; rw [h]; norm_num
      · right; rw [h]; norm_num
      · left
        have : (2 : ℝ) ≤ G := by exact_mod_cast h
        nlinarith
    rcases hGcases with hG4 | hG1
    · apply goal2
      nlinarith [sq_nonneg K, mul_nonneg (sub_nonneg.2 hG4) (sq_nonneg S)]
    · have hK2 : ((G : ℝ) * K) ^ 2 = K ^ 2 := by rw [mul_pow, hG1, one_mul]
      rw [hG1, one_mul] at hT1
      rcases le_or_gt 1 (K ^ 2) with hK | hK
      · apply goal3
        have hm1 : 1 ≤ -((G : ℝ) * K) := by
          by_contra hc
          push_neg at hc
          nlinarith [mul_pos hm (sub_pos.2 hc)]
        nlinarith [mul_nonneg (sub_nonneg.2 hm1) hS0.le]
      · have hm1 : -((G : ℝ) * K) < 1 := by
          by_contra hc
          push_neg at hc
          nlinarith [mul_nonneg (sub_nonneg.2 hc) hm.le]
        have hT2 : (S + (G : ℝ) * K) ^ 2 + 4 * S ≤ T := by
          rw [hT, e1, hG1]
          nlinarith
        rcases le_or_gt 1 S with hS1 | hS1
        · apply goal3
          nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ 1 + G * K)
            (by linarith : (0 : ℝ) ≤ 2 * S + G * K - 1)]
        · apply goal2
          nlinarith [mul_pos hS0 (sub_pos.2 hS1), sq_nonneg (S + (G : ℝ) * K)]

/-- The kernel of a `2 × 2` integer matrix of determinant zero. -/
theorem exists_int_kernel (p q r s : ℤ) (h : p * s - q * r = 0) :
    ∃ c₁ c₂ : ℤ, (c₁ ≠ 0 ∨ c₂ ≠ 0) ∧ c₁ * p + c₂ * q = 0 ∧ c₁ * r + c₂ * s = 0 := by
  by_cases hpq : p = 0 ∧ q = 0
  · obtain ⟨rfl, rfl⟩ := hpq
    by_cases hrs : r = 0 ∧ s = 0
    · obtain ⟨rfl, rfl⟩ := hrs
      exact ⟨1, 0, Or.inl one_ne_zero, by ring, by ring⟩
    · refine ⟨s, -r, ?_, by ring, by ring⟩
      by_contra hc
      push_neg at hc
      exact hrs ⟨by simpa using hc.2, hc.1⟩
  · refine ⟨q, -p, ?_, by ring, by linarith⟩
    by_contra hc
    push_neg at hc
    exact hpq ⟨by simpa using hc.2, hc.1⟩

/-- `X (b₁ + i s₁) Y (b₂' + i s₂') - X (b₂ + i s₂) Y (b₁' + i s₁')`. -/
theorem cut_bracket (X Y : ℂ) (b₁ b₂ b₁' b₂' s₁ s₂ s₁' s₂' : ℝ) :
    X * ((b₁ : ℂ) + (s₁ : ℂ) * Complex.I) * (Y * ((b₂' : ℂ) + (s₂' : ℂ) * Complex.I)) -
      X * ((b₂ : ℂ) + (s₂ : ℂ) * Complex.I) * (Y * ((b₁' : ℂ) + (s₁' : ℂ) * Complex.I)) =
    X * Y * ((((b₁ * b₂' - b₂ * b₁') - (s₁ * s₂' - s₂ * s₁') : ℝ) : ℂ) +
      ((b₁ * s₂' - b₂ * s₁' + (s₁ * b₂' - s₂ * b₁') : ℝ) : ℂ) * Complex.I) := by
  push_cast
  linear_combination (X * Y * ((s₁ : ℂ) * s₂' - s₂ * s₁')) * Complex.I_sq

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-! ### The coordinates on a class -/

/-- `S_a = ∑_{i ∈ a} h_i² / |v_i|²`. -/
noncomputable def cS (a : Finset ι) (v : ι → ℤ × ℤ) (h : ι → ℤ) : ℝ :=
  ∑ i ∈ a, (h i : ℝ) ^ 2 / Complex.normSq (toC (v i))

/-- `B̃_a(x) = ∑_{i ∈ a} h_i (x_i · v_i) / |v_i|²` (Euclidean inner product). -/
noncomputable def cB (a : Finset ι) (v : ι → ℤ × ℤ) (h : ι → ℤ) (x : ι → ℤ × ℤ) : ℝ :=
  ∑ i ∈ a, (h i : ℝ) * (((x i).1 * (v i).1 + (x i).2 * (v i).2 : ℤ) : ℝ) /
    Complex.normSq (toC (v i))

theorem class_term (v x : ℤ × ℤ) (hv : v ≠ 0) (hh g : ℤ) (hx : pr x v = g * hh) :
    (hh : ℂ) * (toC x / toC v) =
      (((hh : ℝ) * ((x.1 * v.1 + x.2 * v.2 : ℤ) : ℝ) / Complex.normSq (toC v) : ℝ) : ℂ) +
        ((g * ((hh : ℝ) ^ 2 / Complex.normSq (toC v)) : ℝ) : ℂ) * Complex.I := by
  have hV := toC_ne_zero hv
  have hV' : (starRingEnd ℂ) (toC v) ≠ 0 := (map_ne_zero _).2 hV
  have hN : ((Complex.normSq (toC v) : ℝ) : ℂ) ≠ 0 := by
    rw [← Complex.mul_conj]; exact mul_ne_zero hV hV'
  have h1 : toC x / toC v =
      toC x * (starRingEnd ℂ) (toC v) / ((Complex.normSq (toC v) : ℝ) : ℂ) := by
    rw [← Complex.mul_conj, mul_div_mul_right _ _ hV']
  rw [h1, toC_mul_conj, hx]
  push_cast
  field_simp

omit [Fintype ι] [DecidableEq ι] in
/-- On a class, `∑ h_i x̂_i / v̂_i = B̃(x) + i g(x) S`. -/
theorem class_sum {a : Finset ι} {v : ι → ℤ × ℤ} {h : ι → ℤ} (hv0 : ∀ i, v i ≠ 0)
    {x : ι → ℤ × ℤ} {g : ℤ} (hx : ∀ i ∈ a, pr (x i) (v i) = g * h i) :
    ∑ i ∈ a, (h i : ℂ) * (toC (x i) / toC (v i)) =
      ((cB a v h x : ℝ) : ℂ) + ((g * cS a v h : ℝ) : ℂ) * Complex.I := by
  have hterm : ∀ i ∈ a, (h i : ℂ) * (toC (x i) / toC (v i)) =
      (((h i : ℝ) * (((x i).1 * (v i).1 + (x i).2 * (v i).2 : ℤ) : ℝ) /
        Complex.normSq (toC (v i)) : ℝ) : ℂ) +
      ((g * ((h i : ℝ) ^ 2 / Complex.normSq (toC (v i))) : ℝ) : ℂ) * Complex.I :=
    fun i hi => class_term (v i) (x i) (hv0 i) (h i) g (hx i hi)
  rw [Finset.sum_congr rfl hterm, Finset.sum_add_distrib, ← Finset.sum_mul, cB, cS,
    Finset.mul_sum, Complex.ofReal_sum, Complex.ofReal_sum]

omit [Fintype ι] [DecidableEq ι] in
/-- On a class, `⟨x, y⟩_a = g(x) B̃(y) - g(y) B̃(x)`. -/
theorem class_omega {a : Finset ι} {v : ι → ℤ × ℤ} {h : ι → ℤ} (hv0 : ∀ i, v i ≠ 0)
    {x y : ι → ℤ × ℤ} {gx gy : ℤ} (hx : ∀ i ∈ a, pr (x i) (v i) = gx * h i)
    (hy : ∀ i ∈ a, pr (y i) (v i) = gy * h i) :
    ((∑ i ∈ a, pr (x i) (y i) : ℤ) : ℝ) = gx * cB a v h y - gy * cB a v h x := by
  rw [cB, cB, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, Int.cast_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hN : Complex.normSq (toC (v i)) ≠ 0 := by
    have := one_le_normSq_toC (hv0 i)
    linarith
  have h1 : ((pr (x i) (v i) : ℤ) : ℝ) = gx * h i := by exact_mod_cast hx i hi
  have h2 : ((pr (y i) (v i) : ℤ) : ℝ) = gy * h i := by exact_mod_cast hy i hi
  have key : pr (x i) (y i) * ((v i).1 ^ 2 + (v i).2 ^ 2) =
      pr (x i) (v i) * ((y i).1 * (v i).1 + (y i).2 * (v i).2) -
        pr (y i) (v i) * ((x i).1 * (v i).1 + (x i).2 * (v i).2) := by
    simp only [pr]; ring
  have key' := congrArg (fun t : ℤ => (t : ℝ)) key
  simp only [Int.cast_mul, Int.cast_add, Int.cast_sub, Int.cast_pow] at key'
  rw [h1, h2] at key'
  have e : (gx : ℝ) * ((h i : ℝ) * (((y i).1 * (v i).1 + (y i).2 * (v i).2 : ℤ) : ℝ) /
        Complex.normSq (toC (v i))) -
      gy * ((h i : ℝ) * (((x i).1 * (v i).1 + (x i).2 * (v i).2 : ℤ) : ℝ) /
        Complex.normSq (toC (v i))) =
      ((gx : ℝ) * h i * (((y i).1 * (v i).1 + (y i).2 * (v i).2 : ℤ) : ℝ) -
        gy * h i * (((x i).1 * (v i).1 + (x i).2 * (v i).2 : ℤ) : ℝ)) /
        Complex.normSq (toC (v i)) := by ring
  rw [e, eq_div_iff hN, normSq_toC]
  push_cast
  linear_combination key'

omit [Fintype ι] [DecidableEq ι] in
/-- On a class, `⟨x, y⟩_a = g(x) B(y) - g(y) B(x)` with the integers `B(x) = ∑ h_i ⟨u_i, x_i⟩`. -/
theorem class_omega_int {a : Finset ι} {u v : ι → ℤ × ℤ} {h : ι → ℤ}
    (huv : ∀ i, pr (u i) (v i) = 1) {x y : ι → ℤ × ℤ} {gx gy : ℤ}
    (hx : ∀ i ∈ a, pr (x i) (v i) = gx * h i) (hy : ∀ i ∈ a, pr (y i) (v i) = gy * h i) :
    ∑ i ∈ a, pr (x i) (y i) =
      gx * ∑ i ∈ a, h i * pr (u i) (y i) - gy * ∑ i ∈ a, h i * pr (u i) (x i) := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i hi => ?_
  have key : pr (x i) (y i) * pr (u i) (v i) =
      pr (x i) (v i) * pr (u i) (y i) - pr (y i) (v i) * pr (u i) (x i) := by
    simp only [pr]; ring
  rw [huv, mul_one, hx i hi, hy i hi] at key
  rw [key]; ring

/-- A vector of `L` with `g = 0` and `B = 0` on the class `a` lies in `N_a ⊕ N_b`. -/
theorem mem_sup_of_class_zero {L : Submodule ℤ (ι → ℤ × ℤ)} {a : Finset ι}
    {u v : ι → ℤ × ℤ} {h : ι → ℤ} (huv : ∀ i, pr (u i) (v i) = 1)
    (hN : ∀ x, x ∈ L ⊓ supportedOn (a : Set ι) ↔ ∃ y : ι → ℤ, (∀ i ∉ a, y i = 0) ∧
      ∑ i ∈ a, h i * y i = 0 ∧ x = fun i => y i • v i)
    {l : ι → ℤ × ℤ} (hl : l ∈ L) (hg : ∀ i ∈ a, pr (l i) (v i) = 0)
    (hB : ∑ i ∈ a, h i * pr (u i) (l i) = 0) :
    l ∈ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
  classical
  have h1 : (fun i => if i ∈ a then l i else 0) ∈ L ⊓ supportedOn (a : Set ι) := by
    rw [hN]
    refine ⟨fun i => if i ∈ a then pr (u i) (l i) else 0, fun i hi => if_neg hi, ?_, ?_⟩
    · rw [← hB]
      exact Finset.sum_congr rfl fun i hi => by simp only [if_pos hi]
    · funext i
      by_cases hia : i ∈ a
      · have e := eq_of_marking (huv i) (l i)
        rw [hg i hia, zero_smul, zero_add] at e
        simp only [if_pos hia]
        exact e
      · simp only [if_neg hia, zero_smul]
  have h2 : (fun i => if i ∈ a then 0 else l i) ∈
      L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
    have e : (fun i => if i ∈ a then 0 else l i) = l - fun i => if i ∈ a then l i else 0 := by
      funext i
      by_cases hia : i ∈ a <;> simp [hia]
    refine Submodule.mem_inf.2 ⟨?_, fun i hi => ?_⟩
    · rw [e]; exact L.sub_mem hl (Submodule.mem_inf.1 h1).1
    · have : i ∈ a := by simpa using hi
      simp only [if_pos this]
  have h3 : l = (fun i => if i ∈ a then l i else 0) + fun i => if i ∈ a then 0 else l i := by
    funext i
    by_cases hia : i ∈ a <;> simp [hia]
  rw [h3]
  exact Submodule.add_mem_sup h1 h2

/-! ### No class is a single torus -/

/-- If all the tori other than `j` are pairwise related, one of them is related to `j`. -/
theorem exists_related_of_related_others {L : Submodule ℤ (ι → ℤ × ℤ)}
    (hL : IsPrimLagrangian L) (hi : Indecomposable L) (hn : 3 ≤ Fintype.card ι) (j : ι)
    (hrel : ∀ i k, i ≠ j → k ≠ j → i ≠ k → Related L i k) : ∃ i, i ≠ j ∧ Related L i j := by
  classical
  have hcard : (Finset.univ.erase j).card = Fintype.card ι - 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ j), Finset.card_univ]
  have hne : Finset.univ.erase j ≠ Finset.univ := by
    intro h
    have := Finset.mem_univ j
    rw [← h] at this
    simp at this
  obtain ⟨u, v, h, huv, hh, -, -, -, hN⟩ := exists_class_hyperplane hL hi (Finset.univ.erase j)
    (by omega) hne (fun i hi' k hk hik =>
      hrel i k (Finset.ne_of_mem_erase hi') (Finset.ne_of_mem_erase hk) hik)
  have hv0 : ∀ i, v i ≠ 0 := by
    intro i h0
    have := huv i
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  obtain ⟨i, hij⟩ : ∃ i, i ≠ j := by
    have : Nontrivial ι := Fintype.one_lt_card_iff_nontrivial.1 (by omega)
    exact exists_ne j
  refine ⟨i, hij, related_of_Nsub_line hL hi (by omega) j i hij (v i) (hv0 i) fun x hx => ?_⟩
  have hx' : ext j x 0 ∈ L ⊓ supportedOn ((Finset.univ.erase j : Finset ι) : Set ι) := by
    refine Submodule.mem_inf.2 ⟨hx, fun k hk => ?_⟩
    have : k = j := by simpa using hk
    rw [this, ext_self]
  obtain ⟨y, -, -, hy⟩ := (hN _).1 hx'
  have h1 : ext j x 0 i = y i • v i := congrFun hy i
  have h2 : ext j x 0 i = x ⟨i, hij⟩ := ext_of_ne j x 0 ⟨i, hij⟩
  rw [← h2, h1, pr_smul_right, pr_self, mul_zero]

/-- With exactly two classes and `n ≥ 4`, both classes have at least two tori. -/
theorem two_le_card_of_two_classes {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι) (a : Finset ι) (ha : a.Nonempty)
    (hb : aᶜ.Nonempty) (hra : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k)
    (hrb : ∀ i ∈ aᶜ, ∀ k ∈ aᶜ, i ≠ k → Related L i k)
    (hab : ∀ i ∈ a, ∀ k ∈ aᶜ, ¬ Related L i k) : 2 ≤ a.card ∧ 2 ≤ aᶜ.card := by
  have hsum := Finset.card_add_card_compl a
  have ha1 := Finset.card_pos.2 ha
  have hb1 := Finset.card_pos.2 hb
  constructor
  · by_contra hlt
    have h1 : a.card = 1 := by omega
    obtain ⟨j, hj⟩ := Finset.card_eq_one.1 h1
    have hmem : ∀ i, i ∈ aᶜ ↔ i ≠ j := by
      intro i
      rw [Finset.mem_compl, hj, Finset.mem_singleton]
    obtain ⟨i, hij, hr⟩ := exists_related_of_related_others hL hi (by omega) j
      (fun i k hi' hk hik => hrb i ((hmem i).2 hi') k ((hmem k).2 hk) hik)
    exact hab j (by rw [hj]; exact Finset.mem_singleton_self j) i ((hmem i).2 hij) hr.symm
  · by_contra hlt
    have h1 : aᶜ.card = 1 := by omega
    obtain ⟨j, hj⟩ := Finset.card_eq_one.1 h1
    have hmem : ∀ i, i ∈ a ↔ i ≠ j := by
      intro i
      have h2 : i ∈ aᶜ ↔ i = j := by rw [hj, Finset.mem_singleton]
      rw [Finset.mem_compl] at h2
      constructor
      · intro hia hij
        exact (h2.2 hij) hia
      · intro hij
        by_contra hia
        exact hij (h2.1 hia)
    obtain ⟨i, hij, hr⟩ := exists_related_of_related_others hL hi (by omega) j
      (fun i k hi' hk hik => hra i ((hmem i).2 hi') k ((hmem k).2 hk) hik)
    exact hab i ((hmem i).2 hij) j (by rw [hj]; exact Finset.mem_singleton_self j) hr

/-! ### Theorem C1 -/

omit [Fintype ι] [DecidableEq ι] in
theorem card_sq_le_prod_mul_cS {a : Finset ι} {v : ι → ℤ × ℤ} {h : ι → ℤ} (hv0 : ∀ i, v i ≠ 0)
    (hh : ∀ i ∈ a, h i ≠ 0) (h2 : 2 ≤ a.card) :
    (a.card : ℝ) ^ 2 ≤ (∏ i ∈ a, Complex.normSq (toC (v i))) * cS a v h ^ 2 := by
  have i1 := prod_mul_sq_sum_inv_ge a (fun i => Complex.normSq (toC (v i)))
    (fun i _ => one_le_normSq_toC (hv0 i)) h2
  have h0 : 0 ≤ ∑ i ∈ a, 1 / Complex.normSq (toC (v i)) :=
    Finset.sum_nonneg fun i _ => div_nonneg zero_le_one (Complex.normSq_nonneg _)
  have i2 : ∑ i ∈ a, 1 / Complex.normSq (toC (v i)) ≤ cS a v h := by
    rw [cS]
    refine Finset.sum_le_sum fun i hia => ?_
    rw [div_eq_mul_inv, div_eq_mul_inv]
    exact mul_le_mul_of_nonneg_right (one_le_sq_cast (hh i hia))
      (inv_nonneg.2 (Complex.normSq_nonneg _))
  have i3 : (∑ i ∈ a, 1 / Complex.normSq (toC (v i))) ^ 2 ≤ cS a v h ^ 2 := by
    rw [sq, sq]; exact mul_self_le_mul_self h0 i2
  have hP0 : 0 ≤ ∏ i ∈ a, Complex.normSq (toC (v i)) :=
    Finset.prod_nonneg fun i _ => Complex.normSq_nonneg _
  exact i1.trans (mul_le_mul_of_nonneg_left i3 hP0)

/-- **Theorem C1.**  Exactly two classes `a`, `aᶜ` on `n ≥ 4` tori: `H(L) ≥ |a| |aᶜ| + 1`. -/
theorem two_classes_covolSq_ge {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι) (a : Finset ι) (ha : a.Nonempty)
    (hb : aᶜ.Nonempty) (hra : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k)
    (hrb : ∀ i ∈ aᶜ, ∀ k ∈ aᶜ, i ≠ k → Related L i k)
    (hab : ∀ i ∈ a, ∀ k ∈ aᶜ, ¬ Related L i k) :
    ((a.card * aᶜ.card + 1 : ℕ) : ℤ) ^ 2 ≤ covolSq L := by
  classical
  obtain ⟨h2a, h2b⟩ := two_le_card_of_two_classes hL hi hn a ha hb hra hrb hab
  have hnea : a ≠ Finset.univ := by
    obtain ⟨p, hp⟩ := hb
    intro h
    rw [h] at hp
    simp at hp
  have hneb : aᶜ ≠ Finset.univ := by
    obtain ⟨p, hp⟩ := ha
    intro h
    have := Finset.mem_univ p
    rw [← h, Finset.mem_compl] at this
    exact this hp
  have hta := finrank_add_one_of_related hL hi a h2a hnea hra
  have htb := finrank_add_one_of_related hL hi aᶜ h2b hneb hrb
  obtain ⟨u, v, h, huv, hh, hgcd, hg, -, hN⟩ := exists_class_hyperplane hL hi a h2a hnea hra
  obtain ⟨u', v', h', huv', hh', hgcd', hg', -, hN'⟩ :=
    exists_class_hyperplane hL hi aᶜ h2b hneb hrb
  have hv0 : ∀ j, v j ≠ 0 := by
    intro j h0
    have := huv j
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  have hv0' : ∀ j, v' j ≠ 0 := by
    intro j h0
    have := huv' j
    rw [h0, pr_zero_right] at this
    exact zero_ne_one this
  obtain ⟨w₁, hw₁, w₂, hw₂, hspan⟩ := exists_cut_pair hL a hta htb
  have hindep := cut_pair_indep hL hta htb hw₁ hw₂ hspan
  obtain ⟨g₁, hg₁⟩ := hg w₁ hw₁
  obtain ⟨g₂, hg₂⟩ := hg w₂ hw₂
  obtain ⟨g₁', hg₁'⟩ := hg' w₁ hw₁
  obtain ⟨g₂', hg₂'⟩ := hg' w₂ hw₂
  obtain ⟨δ, hδ⟩ : ∃ δ : ℤ, ∑ i ∈ a, pr (w₁ i) (w₂ i) = δ := ⟨_, rfl⟩
  have hδb : ∑ i ∈ aᶜ, pr (w₁ i) (w₂ i) = -δ := by
    have := hL.isotropic w₁ hw₁ w₂ hw₂
    rw [omega, ← Finset.sum_add_sum_compl a, hδ] at this
    linarith
  -- combinations of `w₁`, `w₂`
  have hlL : ∀ c₁ c₂ : ℤ, c₁ • w₁ + c₂ • w₂ ∈ L := fun c₁ c₂ =>
    L.add_mem (L.smul_mem _ hw₁) (L.smul_mem _ hw₂)
  have hcomb : ∀ c₁ c₂ : ℤ, ∀ i ∈ a,
      pr ((c₁ • w₁ + c₂ • w₂) i) (v i) = (c₁ * g₁ + c₂ * g₂) * h i := by
    intro c₁ c₂ i hia
    rw [Pi.add_apply, Pi.smul_apply, Pi.smul_apply, pr_add_left, pr_smul_left, pr_smul_left,
      hg₁ i hia, hg₂ i hia]
    ring
  have hcomb' : ∀ c₁ c₂ : ℤ, ∀ i ∈ aᶜ,
      pr ((c₁ • w₁ + c₂ • w₂) i) (v' i) = (c₁ * g₁' + c₂ * g₂') * h' i := by
    intro c₁ c₂ i hia
    rw [Pi.add_apply, Pi.smul_apply, Pi.smul_apply, pr_add_left, pr_smul_left, pr_smul_left,
      hg₁' i hia, hg₂' i hia]
    ring
  have hBcomb : ∀ c₁ c₂ : ℤ, ∑ i ∈ a, h i * pr (u i) ((c₁ • w₁ + c₂ • w₂) i) =
      c₁ * ∑ i ∈ a, h i * pr (u i) (w₁ i) + c₂ * ∑ i ∈ a, h i * pr (u i) (w₂ i) := by
    intro c₁ c₂
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Pi.add_apply, Pi.smul_apply, Pi.smul_apply, pr_add_right, pr_smul_right, pr_smul_right]
    ring
  have hnot : ∀ c₁ c₂ : ℤ, (c₁ ≠ 0 ∨ c₂ ≠ 0) → c₁ • w₁ + c₂ • w₂ ∉
      L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) := by
    intro c₁ c₂ hc hmem
    obtain ⟨h1, h2⟩ := hindep c₁ c₂ hmem
    rcases hc with hc | hc
    · exact hc h1
    · exact hc h2
  -- `δ ≠ 0`
  have hδ0 : δ ≠ 0 := by
    intro h0
    have e := class_omega_int huv hg₁ hg₂
    rw [hδ, h0] at e
    obtain ⟨c₁, c₂, hc, e1, e2⟩ := exists_int_kernel g₁ g₂ (∑ i ∈ a, h i * pr (u i) (w₁ i))
      (∑ i ∈ a, h i * pr (u i) (w₂ i)) e.symm
    refine hnot c₁ c₂ hc (mem_sup_of_class_zero huv hN (hlL c₁ c₂) (fun i hia => ?_) ?_)
    · rw [hcomb c₁ c₂ i hia, e1, zero_mul]
    · rw [hBcomb, e2]
  -- `G ≠ 0`
  have hG0 : g₁ * g₂' - g₂ * g₁' ≠ 0 := by
    intro h0
    obtain ⟨c₁, c₂, hc, e1, e2⟩ := exists_int_kernel g₁ g₂ g₁' g₂' h0
    obtain ⟨l, hl⟩ : ∃ l : ι → ℤ × ℤ, l = c₁ • w₁ + c₂ • w₂ := ⟨_, rfl⟩
    have hlL' : l ∈ L := hl ▸ hlL c₁ c₂
    have hga : ∀ i ∈ a, pr (l i) (v i) = 0 * h i := fun i hia => by
      rw [hl, hcomb c₁ c₂ i hia, e1]
    have hgb : ∀ i ∈ aᶜ, pr (l i) (v' i) = 0 * h' i := fun i hia => by
      rw [hl, hcomb' c₁ c₂ i hia, e2]
    have hnot' : l ∉ L ⊓ supportedOn (a : Set ι) ⊔ L ⊓ supportedOn ((aᶜ : Finset ι) : Set ι) :=
      hl ▸ hnot c₁ c₂ hc
    have hBa : ∑ i ∈ a, h i * pr (u i) (l i) ≠ 0 := fun h0' =>
      hnot' (mem_sup_of_class_zero huv hN hlL' (fun i hia => by rw [hga i hia, zero_mul]) h0')
    have hBb : ∑ i ∈ aᶜ, h' i * pr (u' i) (l i) ≠ 0 := fun h0' => hnot' (by
      have := mem_sup_of_class_zero huv' hN' hlL' (fun i hia => by rw [hgb i hia, zero_mul]) h0'
      rw [compl_compl, sup_comm] at this
      exact this)
    obtain ⟨i₀, hi₀⟩ := ha
    obtain ⟨k₀, hk₀⟩ := hb
    have hik : i₀ ≠ k₀ := fun h' => (Finset.mem_compl.1 hk₀) (h' ▸ hi₀)
    refine hab i₀ hi₀ k₀ hk₀
      ⟨Pi.single i₀ (((∑ i ∈ a, h i * pr (u i) (l i)) * h' k₀) • v i₀) +
        Pi.single k₀ (((∑ i ∈ aᶜ, h' i * pr (u' i) (l i)) * h i₀) • v' k₀), ?_, ?_, ?_⟩
    · rw [hL.mem_iff]
      intro m hm
      obtain ⟨gm, hgm⟩ := hg m hm
      obtain ⟨gm', hgm'⟩ := hg' m hm
      have r1 := class_omega_int huv hgm hga
      have r2 := class_omega_int huv' hgm' hgb
      have r3 := hL.isotropic m hm l hlL'
      rw [omega, ← Finset.sum_add_sum_compl a, r1, r2] at r3
      rw [omega_add_left, omega_single_left, omega_single_left, pr_smul_left, pr_smul_left,
        pr_comm (v i₀), pr_comm (v' k₀), hgm i₀ hi₀, hgm' k₀ hk₀]
      linear_combination (-(h i₀ * h' k₀)) * r3
    · intro h0
      have := congrFun h0 i₀
      simp only [Pi.add_apply, Pi.single_eq_same, Pi.single_eq_of_ne hik, add_zero,
        Pi.zero_apply] at this
      exact (smul_eq_zero.1 this).elim (mul_ne_zero hBa (hh' k₀ hk₀)) (hv0 i₀)
    · intro j h1 h2
      rw [Pi.add_apply, Pi.single_eq_of_ne h1, Pi.single_eq_of_ne h2, add_zero]
  -- the cut formula
  obtain ⟨εa, hεa, hAa⟩ := cutDet_class hv0 hgcd hN hta
  obtain ⟨εb, hεb, hAb⟩ := cutDet_class hv0' hgcd' hN' htb
  have hf := covolSq_eq_normSq_cutDet hL hta htb hw₁ hw₂ hspan
  rw [hAa w₁, hAa w₂, hAb w₁, hAb w₂, class_sum hv0 hg₁, class_sum hv0 hg₂, class_sum hv0' hg₁',
    class_sum hv0' hg₂', cut_bracket] at hf
  have hnε : ∀ ε : ℤ, ε * ε = 1 → Complex.normSq (ε : ℂ) = 1 := by
    intro ε hε
    have : ((ε : ℝ) : ℂ) = (ε : ℂ) := by push_cast; rfl
    rw [← this, Complex.normSq_ofReal]
    exact_mod_cast hε
  simp only [map_mul, hnε εa hεa, hnε εb hεb, one_mul, Complex.normSq_add_mul_I, map_prod] at hf
  -- the quantities of the inequality
  obtain ⟨Sa, hSa⟩ : ∃ S : ℝ, S = cS a v h := ⟨_, rfl⟩
  obtain ⟨Sb, hSb⟩ : ∃ S : ℝ, S = cS aᶜ v' h' := ⟨_, rfl⟩
  obtain ⟨B₁, hB₁⟩ : ∃ B : ℝ, B = cB a v h w₁ := ⟨_, rfl⟩
  obtain ⟨B₂, hB₂⟩ : ∃ B : ℝ, B = cB a v h w₂ := ⟨_, rfl⟩
  obtain ⟨B₁', hB₁'⟩ : ∃ B : ℝ, B = cB aᶜ v' h' w₁ := ⟨_, rfl⟩
  obtain ⟨B₂', hB₂'⟩ : ∃ B : ℝ, B = cB aᶜ v' h' w₂ := ⟨_, rfl⟩
  obtain ⟨Qa, hQa⟩ : ∃ Q : ℝ, Q = ∏ i ∈ a, Complex.normSq (toC (v i)) := ⟨_, rfl⟩
  obtain ⟨Qb, hQb⟩ : ∃ Q : ℝ, Q = ∏ i ∈ aᶜ, Complex.normSq (toC (v' i)) := ⟨_, rfl⟩
  have hda : (δ : ℝ) = g₁ * B₂ - g₂ * B₁ := by
    rw [hB₁, hB₂, ← class_omega hv0 hg₁ hg₂, hδ]
  have hdb : -(δ : ℝ) = g₁' * B₂' - g₂' * B₁' := by
    rw [hB₁', hB₂', ← class_omega hv0' hg₁' hg₂', hδb]
    push_cast
    ring
  rw [← hSa, ← hSb, ← hB₁, ← hB₂, ← hB₁', ← hB₂', ← hQa, ← hQb] at hf
  have hSa0 : 0 < Sa := by
    rw [hSa, cS]
    refine Finset.sum_pos (fun i hia => div_pos ?_ ?_) ha
    · have := one_le_sq_cast (hh i hia); linarith
    · have := one_le_normSq_toC (hv0 i); linarith
  have hSb0 : 0 < Sb := by
    rw [hSb, cS]
    refine Finset.sum_pos (fun i hia => div_pos ?_ ?_) hb
    · have := one_le_sq_cast (hh' i hia); linarith
    · have := one_le_normSq_toC (hv0' i); linarith
  have hQa1 : 1 ≤ Qa := by
    rw [hQa]
    exact Finset.prod_induction _ (fun t : ℝ => 1 ≤ t)
      (fun _ _ hx hy => one_le_mul_of_one_le_of_one_le hx hy) le_rfl
      (fun i _ => one_le_normSq_toC (hv0 i))
  have hQb1 : 1 ≤ Qb := by
    rw [hQb]
    exact Finset.prod_induction _ (fun t : ℝ => 1 ≤ t)
      (fun _ _ hx hy => one_le_mul_of_one_le_of_one_le hx hy) le_rfl
      (fun i _ => one_le_normSq_toC (hv0' i))
  have hsa : (a.card : ℝ) ^ 2 ≤ Qa * Sa ^ 2 := by
    rw [hQa, hSa]; exact card_sq_le_prod_mul_cS hv0 hh h2a
  have hsb : (aᶜ.card : ℝ) ^ 2 ≤ Qb * Sb ^ 2 := by
    rw [hQb, hSb]; exact card_sq_le_prod_mul_cS hv0' hh' h2b
  have hQP : ((a.card : ℝ) * aᶜ.card) ^ 2 ≤ Qa * Qb * (Sa * Sb) ^ 2 := by
    have := mul_le_mul hsa hsb (sq_nonneg _) (mul_nonneg (by linarith) (sq_nonneg _))
    calc ((a.card : ℝ) * aᶜ.card) ^ 2 = (a.card : ℝ) ^ 2 * (aᶜ.card : ℝ) ^ 2 := by ring
      _ ≤ Qa * Sa ^ 2 * (Qb * Sb ^ 2) := this
      _ = Qa * Qb * (Sa * Sb) ^ 2 := by ring
  have hP1 : (1 : ℝ) ≤ (a.card : ℝ) * aᶜ.card := by
    have h1 : (2 : ℝ) ≤ a.card := by exact_mod_cast h2a
    have h2 : (2 : ℝ) ≤ aᶜ.card := by exact_mod_cast h2b
    nlinarith
  have hEF : (g₁ * B₂' - g₂ * B₁') * (B₁ * g₂' - B₂ * g₁') =
      ((g₁ * g₂' - g₂ * g₁' : ℤ) : ℝ) * (B₁ * B₂' - B₂ * B₁') + (δ : ℝ) ^ 2 := by
    push_cast
    linear_combination (-(δ : ℝ)) * hda + (g₁ * B₂ - g₂ * B₁) * hdb
  have hmain := two_classes_ineq (g₁ * g₂' - g₂ * g₁') δ hG0 hδ0 (B₁ * B₂' - B₂ * B₁')
    (g₁ * B₂' - g₂ * B₁') (B₁ * g₂' - B₂ * g₁') Sa Sb (Qa * Qb) ((a.card : ℝ) * aᶜ.card) hEF
    hSa0 hSb0 (by nlinarith) hP1 hQP
  have hfin : (covolSq L : ℝ) = Qa * Qb * ((B₁ * B₂' - B₂ * B₁' -
      ((g₁ * g₂' - g₂ * g₁' : ℤ) : ℝ) * (Sa * Sb)) ^ 2 +
      (Sb * (B₁ * g₂' - B₂ * g₁') + Sa * (g₁ * B₂' - g₂ * B₁')) ^ 2) := by
    rw [hf]
    push_cast
    ring
  rw [← hfin] at hmain
  exact_mod_cast hmain

/-- **Theorem C1**, in the form `H(L) ≥ 2n - 3`. -/
theorem two_classes_covolSq_ge' {L : Submodule ℤ (ι → ℤ × ℤ)} (hL : IsPrimLagrangian L)
    (hi : Indecomposable L) (hn : 4 ≤ Fintype.card ι) (a : Finset ι) (ha : a.Nonempty)
    (hb : aᶜ.Nonempty) (hra : ∀ i ∈ a, ∀ k ∈ a, i ≠ k → Related L i k)
    (hrb : ∀ i ∈ aᶜ, ∀ k ∈ aᶜ, i ≠ k → Related L i k)
    (hab : ∀ i ∈ a, ∀ k ∈ aᶜ, ¬ Related L i k) :
    (2 * (Fintype.card ι : ℤ) - 3) ^ 2 ≤ covolSq L := by
  obtain ⟨h2a, h2b⟩ := two_le_card_of_two_classes hL hi hn a ha hb hra hrb hab
  have h1 := two_classes_covolSq_ge hL hi hn a ha hb hra hrb hab
  have hsum := Finset.card_add_card_compl a
  have h3 : (2 * (Fintype.card ι : ℤ) - 3) ≤ ((a.card * aᶜ.card + 1 : ℕ) : ℤ) := by
    have e : (Fintype.card ι : ℤ) = a.card + aᶜ.card := by exact_mod_cast hsum.symm
    have ha' : (2 : ℤ) ≤ a.card := by exact_mod_cast h2a
    have hb' : (2 : ℤ) ≤ aᶜ.card := by exact_mod_cast h2b
    push_cast
    nlinarith [mul_nonneg (sub_nonneg.2 ha') (sub_nonneg.2 hb')]
  have h4 : (0 : ℤ) ≤ 2 * (Fintype.card ι : ℤ) - 3 := by
    have : (4 : ℤ) ≤ Fintype.card ι := by exact_mod_cast hn
    linarith
  calc (2 * (Fintype.card ι : ℤ) - 3) ^ 2 ≤ ((a.card * aᶜ.card + 1 : ℕ) : ℤ) ^ 2 := by
        nlinarith
    _ ≤ covolSq L := h1

end NarainLattice
