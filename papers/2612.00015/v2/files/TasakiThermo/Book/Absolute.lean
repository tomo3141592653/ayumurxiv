import TasakiThermo.Book.AppendixA
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# 5-2節: 絶対温度 `f(T', T) = T'/T`（(5.14)）

Carnot 関数 `f(T',T)` は系によらないので、理想気体で計算すればよい（5-2節）。
理想気体の性質として、本文が要請・導出した次の二つを持つ状態の族を置く。

* (5.15): `Qmax(T; (V₀,N) → (V₁,N)) = NRT log(V₁/V₀)`（(3.36) と (4.29) から）
* (4.41) Poisson の関係: 断熱準静操作で `T^c V` が一定

理想気体では `Y_ν = (e^ν V₀, N)` の吸熱量が `ν` に比例するので、理想気体そのものが
付録A.2 の「吸熱量で名前をつけた状態の族」(A.6) になる。
-/

namespace Tasaki

namespace Composite

open Set Real

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] (S : Composite V)

/-- 物質量を固定した理想気体。`g v` は体積 `v` の状態。 -/
structure IdealGas where
  g : ℝ → V
  nR : ℝ
  c : ℝ
  hnR : 0 < nR
  cont : ContinuousOn g (Ioi 0)
  conn : ∀ v, 0 < v → S.conn (g v) (g 1)
  /-- (5.15) -/
  heat : ∀ {T v₀ v₁ : ℝ}, 0 < T → 0 < v₀ → 0 < v₁ → S.Q T (g v₀) (g v₁) = nR * T * log (v₁ / v₀)
  /-- (4.41) Poisson の関係 `T^c V = 一定` -/
  poisson : ∀ {T T' v : ℝ}, 0 < T → 0 < T' → 0 < v →
    (S.adQS T (g v) T' (g (v * (T / T') ^ c))).Nonempty

variable {S}

/-- 理想気体から作る (A.6) の族。 -/
noncomputable def IdealGas.scale (G : S.IdealGas) {T : ℝ} (hT : 0 < T) : S.HeatScale T where
  Y ν := G.g (exp ν)
  QY := G.nR * T
  hQY := mul_pos G.hnR hT
  cont := G.cont.comp continuous_exp.continuousOn (fun ν _ => exp_pos ν)
  conn ν _ := by simpa using G.conn _ (exp_pos ν)
  heat ν _ := by
    simp only [exp_zero]
    rw [G.heat hT one_pos (exp_pos ν), div_one, log_exp]; ring

variable (S)

/-- (5.14): 最大吸熱量の比 (5.13) は `T'/T`。 -/
theorem carnot_abs (hZ : S.ZeroHeatPostulate) (hP : S.PathPostulate) (G : S.IdealGas)
    {T T' : ℝ} (hT : 0 < T) (hT' : 0 < T')
    {x₀ x₁ x₀' x₁' : V} (hx : S.conn x₀ x₁) (hQ : 0 < S.Q T x₀ x₁)
    (hdx : (S.adQS T x₀ T' x₀').Nonempty) (hbx : (S.adQS T x₁ T' x₁').Nonempty) :
    S.Q T' x₀' x₁' / S.Q T x₀ x₁ = T' / T := by
  set r := (T / T') ^ G.c with hr
  have hr0 : 0 < r := rpow_pos_of_pos (div_pos hT hT') _
  have key := S.carnot hZ hP hT (G.scale hT) (fun ν => G.g (exp ν * r))
    (fun ν _ => G.poisson hT hT' (exp_pos ν)) hx hQ hdx hbx
  rw [key]
  simp only [IdealGas.scale, exp_zero, one_mul]
  rw [G.heat hT' hr0 (mul_pos (exp_pos _) hr0), mul_div_assoc, mul_div_cancel_right₀ _ hr0.ne',
    log_exp]
  have := G.hnR
  field_simp

/-- (6.2) を吸熱量の符号によらず: 断熱準静操作 `(T;x₀) → (T';x₀')`, `(T;x₁) → (T';x₁')` があれば
`Qmax(T'; x₀' → x₁') = (T'/T) Qmax(T; x₀ → x₁)`。
吸熱量が正でない場合は、十分に膨張させる理想気体を組み合わせて正にしてから差を取る。 -/
theorem heat_scaling (hZ : S.ZeroHeatPostulate) (hP : S.PathPostulate) (G : S.IdealGas)
    {T T' : ℝ} (hT : 0 < T) (hT' : 0 < T') {x₀ x₁ x₀' x₁' : V} (hx : S.conn x₀ x₁)
    (hdx : (S.adQS T x₀ T' x₀').Nonempty) (hbx : (S.adQS T x₁ T' x₁').Nonempty) :
    S.Q T' x₀' x₁' = T' / T * S.Q T x₀ x₁ := by
  set r := (T / T') ^ G.c with hr
  have hr0 : 0 < r := rpow_pos_of_pos (div_pos hT hT') _
  have cx₀ := S.ad_conn (S.adQS_sub hdx.some_mem)
  have cx₁ := S.ad_conn (S.adQS_sub hbx.some_mem)
  have cx' : S.conn x₀' x₁' := S.conn_trans (S.conn_symm cx₀) (S.conn_trans hx cx₁)
  -- 気体を v 倍に膨張させる。log v > |Q| / (nRT) にとる
  set v := exp (|S.Q T x₀ x₁| / (G.nR * T) + 1) with hv
  have hv0 : 0 < v := exp_pos _
  have hgas : S.conn (G.g 1) (G.g v) :=
    S.conn_symm (G.conn v hv0)
  have hgas' : S.conn (G.g r) (G.g (v * r)) :=
    S.conn_trans (G.conn r hr0) (S.conn_symm (G.conn _ (mul_pos hv0 hr0)))
  have hlog : log v = |S.Q T x₀ x₁| / (G.nR * T) + 1 := log_exp _
  have hnRT : 0 < G.nR * T := mul_pos G.hnR hT
  -- 組み合わせた系: (x₀, 気体 1) → (x₁, 気体 v)
  have hQz : S.Q T (x₀ + G.g 1) (x₁ + G.g v) = S.Q T x₀ x₁ + G.nR * T * log v := by
    rw [S.Q_add_comp hT hx hgas, G.heat hT one_pos hv0, div_one]
  have hQz' : S.Q T' (x₀' + G.g (1 * r)) (x₁' + G.g (v * r)) =
      S.Q T' x₀' x₁' + G.nR * T' * log v := by
    rw [one_mul, S.Q_add_comp hT' cx' hgas', G.heat hT' hr0 (mul_pos hv0 hr0),
      mul_div_cancel_right₀ _ hr0.ne']
  have pos : 0 < S.Q T (x₀ + G.g 1) (x₁ + G.g v) := by
    rw [hQz, hlog, mul_add, mul_div_cancel₀ _ hnRT.ne', mul_one]
    linarith [neg_abs_le (S.Q T x₀ x₁)]
  obtain ⟨d, hd⟩ := hdx
  obtain ⟨b, hb⟩ := hbx
  have key := S.carnot_abs hZ hP G hT hT' (S.conn_add hx hgas) pos
    ⟨_, S.adQS_add hd (G.poisson hT hT' one_pos).some_mem⟩
    ⟨_, S.adQS_add hb (G.poisson hT hT' hv0).some_mem⟩
  rw [hQz'] at key
  rw [div_eq_div_iff pos.ne' hT.ne'] at key
  rw [hQz] at key
  have : (S.Q T' x₀' x₁' - T' / T * S.Q T x₀ x₁) * T = 0 := by
    field_simp
    linarith
  rcases mul_eq_zero.1 this with h | h
  · linarith
  · exact absurd h hT.ne'

end Composite

end Tasaki
