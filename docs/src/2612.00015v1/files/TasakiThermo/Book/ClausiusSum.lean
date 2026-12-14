import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Topology.UniformSpace.HeineCantor
import Mathlib.Topology.Order.Compact
import Mathlib.Algebra.BigOperators.Intervals

/-!
# Clausius の和の極限（実関数の補題）

道 `t ∈ [0,1]` に沿って温度 `τ`、体積 `v`、エントロピー `s`、圧力 `π`、自由エネルギー `f`、
エネルギー `u = f + τ s` が与えられ、`f` の導関数が `−s τ' − π v'`（`dF = −S dT − p dV`）であるとする。
`s` には微分可能性を要求しない。このとき、`[0,1]` を `n` 等分した和

  `Σ_i (u_{i+1} − u_i + π_i (v_{i+1} − v_i)) / τ_i`

は `n → ∞` で `s(1) − s(0)` に収束する。各区間で分子から `τ_i (s_{i+1} − s_i)` を引いたものは
`g(t) = f(t) + s_{i+1} τ(t) + π_i v(t)` の増分で、`g' = (s_{i+1} − s(t)) τ' + (π_i − π(t)) v'` は
一様連続性で小さい。
-/

open Set Filter Topology Finset

namespace Tasaki

/-- 一つの小区間の評価: 分子と `τ_a (s_b − s_a)` の差は、`g` の増分で抑えられる。 -/
theorem clausius_step {f u s π τ v τ' v' : ℝ → ℝ} {a b C : ℝ} (hab : a ≤ b)
    (dτ : ∀ t ∈ Icc a b, HasDerivWithinAt τ (τ' t) (Icc a b) t)
    (dv : ∀ t ∈ Icc a b, HasDerivWithinAt v (v' t) (Icc a b) t)
    (df : ∀ t ∈ Icc a b, HasDerivWithinAt f (-(s t * τ' t) - π t * v' t) (Icc a b) t)
    (hu : ∀ t ∈ Icc a b, u t = f t + τ t * s t)
    (hC : ∀ t ∈ Icc a b, |(s b - s t) * τ' t + (π a - π t) * v' t| ≤ C) :
    |u b - u a + π a * (v b - v a) - τ a * (s b - s a)| ≤ C * (b - a) := by
  have ha : a ∈ Icc a b := ⟨le_rfl, hab⟩
  have hb : b ∈ Icc a b := ⟨hab, le_rfl⟩
  set g : ℝ → ℝ := fun t => f t + s b * τ t + π a * v t with hg
  have dg : ∀ t ∈ Icc a b, HasDerivWithinAt g ((s b - s t) * τ' t + (π a - π t) * v' t)
      (Icc a b) t := by
    intro t ht
    have := ((df t ht).add ((dτ t ht).const_mul (s b))).add ((dv t ht).const_mul (π a))
    convert this using 1
    ring
  have key := (convex_Icc a b).norm_image_sub_le_of_norm_hasDerivWithin_le dg
    (fun t ht => by rw [Real.norm_eq_abs]; exact hC t ht) ha hb
  rw [Real.norm_eq_abs, Real.norm_eq_abs, abs_of_nonneg (sub_nonneg.2 hab)] at key
  have e : u b - u a + π a * (v b - v a) - τ a * (s b - s a) = g b - g a := by
    rw [hu b hb, hu a ha]; simp only [hg]; ring
  rw [e]; exact key

/-- (6.54) の厳密な形: `n` 等分の和 `Σ (Δu + π Δv)/τ` は `s(1) − s(0)` に収束する。 -/
theorem clausius_sum_tendsto {f u s π τ v τ' v' : ℝ → ℝ}
    (hs : ContinuousOn s (Icc 0 1)) (hπ : ContinuousOn π (Icc 0 1))
    (hτ' : ContinuousOn τ' (Icc 0 1)) (hv' : ContinuousOn v' (Icc 0 1))
    (dτ : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivWithinAt τ (τ' t) (Icc 0 1) t)
    (dv : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivWithinAt v (v' t) (Icc 0 1) t)
    (df : ∀ t ∈ Icc (0 : ℝ) 1, HasDerivWithinAt f (-(s t * τ' t) - π t * v' t) (Icc 0 1) t)
    (hτ : ∀ t ∈ Icc (0 : ℝ) 1, 0 < τ t)
    (hu : ∀ t ∈ Icc (0 : ℝ) 1, u t = f t + τ t * s t) :
    Tendsto (fun n : ℕ => ∑ i ∈ range n,
      (u (((i : ℝ) + 1) / n) - u ((i : ℝ) / n) +
        π ((i : ℝ) / n) * (v (((i : ℝ) + 1) / n) - v ((i : ℝ) / n))) / τ ((i : ℝ) / n))
      atTop (𝓝 (s 1 - s 0)) := by
  have hτc : ContinuousOn τ (Icc 0 1) := fun t ht => (dτ t ht).continuousWithinAt
  obtain ⟨t₀, ht₀, hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.2 zero_le_one) hτc
  set m := τ t₀ with hmdef
  have hm : 0 < m := hτ t₀ ht₀
  obtain ⟨A, hA⟩ := isCompact_Icc.exists_bound_of_continuousOn hτ'
  obtain ⟨B, hB⟩ := isCompact_Icc.exists_bound_of_continuousOn hv'
  set K := |A| + |B| + 1 with hK
  have hKpos : 0 < K := by positivity
  rw [Metric.tendsto_atTop]
  intro ε hε
  set η := ε * m / (2 * K) with hη
  have hηpos : 0 < η := by positivity
  obtain ⟨δs, hδs, hus⟩ := Metric.uniformContinuousOn_iff.1
    (isCompact_Icc.uniformContinuousOn_of_continuous hs) η hηpos
  obtain ⟨δπ, hδπ, huπ⟩ := Metric.uniformContinuousOn_iff.1
    (isCompact_Icc.uniformContinuousOn_of_continuous hπ) η hηpos
  set δ := min δs δπ with hδ
  have hδpos : 0 < δ := lt_min hδs hδπ
  obtain ⟨N, hN⟩ := exists_nat_one_div_lt hδpos
  refine ⟨N + 1, fun n hn => ?_⟩
  have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast (show 1 ≤ n by omega)
  have hnpos : (0 : ℝ) < n := by linarith
  have hnδ : 1 / (n : ℝ) < δ := by
    refine lt_of_le_of_lt ?_ hN
    apply one_div_le_one_div_of_le (by positivity)
    have : ((N : ℝ) + 1) ≤ n := by exact_mod_cast hn
    linarith
  -- 各区間の評価
  have step : ∀ i ∈ range n,
      |(u (((i : ℝ) + 1) / n) - u ((i : ℝ) / n) +
          π ((i : ℝ) / n) * (v (((i : ℝ) + 1) / n) - v ((i : ℝ) / n))) / τ ((i : ℝ) / n)
        - (s (((i : ℝ) + 1) / n) - s ((i : ℝ) / n))| ≤ η * K / (n * m) := by
    intro i hi
    rw [Finset.mem_range] at hi
    set a := (i : ℝ) / n
    set b := ((i : ℝ) + 1) / n
    have hab : a ≤ b := div_le_div_of_nonneg_right (by linarith) hnpos.le
    have hba : b - a = 1 / n := by simp only [a, b]; field_simp; ring
    have ha0 : 0 ≤ a := by positivity
    have hb1 : b ≤ 1 := by
      rw [div_le_one hnpos]; exact_mod_cast (show i + 1 ≤ n by omega)
    have sub : Icc a b ⊆ Icc 0 1 := Icc_subset_Icc ha0 hb1
    have ha : a ∈ Icc (0 : ℝ) 1 := sub ⟨le_rfl, hab⟩
    have hb : b ∈ Icc (0 : ℝ) 1 := sub ⟨hab, le_rfl⟩
    have hC : ∀ t ∈ Icc a b, |(s b - s t) * τ' t + (π a - π t) * v' t| ≤ η * K := by
      intro t ht
      have ht' := sub ht
      have d1 : dist b t < δ := by
        rw [Real.dist_eq, abs_of_nonneg (by linarith [ht.2])]; linarith [ht.1]
      have d2 : dist a t < δ := by
        rw [Real.dist_eq, abs_of_nonpos (by linarith [ht.1])]; linarith [ht.2]
      have e1 := hus b hb t ht' (lt_of_lt_of_le d1 (min_le_left _ _))
      have e2 := huπ a ha t ht' (lt_of_lt_of_le d2 (min_le_right _ _))
      rw [Real.dist_eq] at e1 e2
      have bA := hA t ht'
      have bB := hB t ht'
      rw [Real.norm_eq_abs] at bA bB
      calc |(s b - s t) * τ' t + (π a - π t) * v' t|
          ≤ |s b - s t| * |τ' t| + |π a - π t| * |v' t| := by
            rw [← abs_mul, ← abs_mul]; exact abs_add_le _ _
        _ ≤ η * |A| + η * |B| :=
            add_le_add (mul_le_mul e1.le (bA.trans (le_abs_self A)) (abs_nonneg _) hηpos.le)
              (mul_le_mul e2.le (bB.trans (le_abs_self B)) (abs_nonneg _) hηpos.le)
        _ ≤ η * K := by rw [hK]; nlinarith
    have key := clausius_step (f := f) (u := u) (s := s) (π := π) hab
      (fun t ht => (dτ t (sub ht)).mono sub) (fun t ht => (dv t (sub ht)).mono sub)
      (fun t ht => (df t (sub ht)).mono sub) (fun t ht => hu t (sub ht)) hC
    have hτa : m ≤ τ a := hmin ha
    have hτapos : 0 < τ a := hτ a ha
    rw [hba] at key
    rw [show (u b - u a + π a * (v b - v a)) / τ a - (s b - s a)
        = (u b - u a + π a * (v b - v a) - τ a * (s b - s a)) / τ a by field_simp,
      abs_div, abs_of_pos hτapos, div_le_iff₀ hτapos]
    calc |u b - u a + π a * (v b - v a) - τ a * (s b - s a)|
        ≤ η * K * (1 / n) := key
      _ = η * K / (n * m) * m := by field_simp
      _ ≤ η * K / (n * m) * τ a := by gcongr
  -- 望遠鏡和
  have tele : ∑ i ∈ range n, (s (((i : ℝ) + 1) / n) - s ((i : ℝ) / n)) = s 1 - s 0 := by
    have := Finset.sum_range_sub (fun i : ℕ => s ((i : ℝ) / n)) n
    simp only [Nat.cast_add, Nat.cast_one] at this
    rw [this, div_self hnpos.ne', Nat.cast_zero, zero_div]
  rw [Real.dist_eq, ← tele, ← Finset.sum_sub_distrib]
  calc |∑ i ∈ range n, ((u (((i : ℝ) + 1) / n) - u ((i : ℝ) / n) +
          π ((i : ℝ) / n) * (v (((i : ℝ) + 1) / n) - v ((i : ℝ) / n))) / τ ((i : ℝ) / n)
        - (s (((i : ℝ) + 1) / n) - s ((i : ℝ) / n)))|
      ≤ ∑ i ∈ range n, η * K / (n * m) :=
        (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum step)
    _ = ε / 2 := by
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, hη]; field_simp
    _ < ε := half_lt_self hε

end Tasaki
