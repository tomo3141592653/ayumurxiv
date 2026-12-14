import TasakiThermo.Book.Heat
import Mathlib.Topology.Algebra.Module.Basic
import Mathlib.Topology.ContinuousOn
import Mathlib.Topology.Order.Compact
import Mathlib.Topology.Instances.Real.Lemmas

/-!
# 付録A: Carnot の定理の完全な導出

5-4節の論法は「等温準静操作でありかつ断熱準静操作でもある操作 (5.26)」の存在を、
「X 系で発生した熱を Y 系で吸収する」という直観で済ませていた（本文脚注14）。
付録A はこれを、途中のどの時点でも環境と熱をやりとりしない等温準静操作を連続な媒介変数で
組み立て、脚注2 の要請に渡すことで補う。

状態の空間 `V` に位相を入れ、操作の途中の状態の並びを連続な写像 `γ : ℝ → V`（`[0,1]` 上）で表す。
連続性を外すと、吸熱量 0 の二状態の間を飛び移る「経路」が許され、本文の飛躍に戻ってしまう。
-/

namespace Tasaki

namespace Composite

open Set

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V] (S : Composite V)

/-- 付録A 脚注2 の要請: 等温準静操作の途中でつねに環境と熱をまったくやりとりしないなら、
同じ準静操作を断熱壁の中で行なっても同じように状態が変わる。
本文が A.1 で使う「操作の途中の状態が与えた連続な並びになるよう、うまく工夫して等温準静操作を行なう」
ことも含めて、一つの要請として書く。 -/
def ZeroHeatPostulate : Prop :=
  ∀ {T : ℝ} {γ : ℝ → V}, 0 < T → ContinuousOn γ (Icc 0 1) →
    (∀ t ∈ Icc (0 : ℝ) 1, S.conn (γ t) (γ 0)) →
    (∀ t ∈ Icc (0 : ℝ) 1, S.Q T (γ 0) (γ t) = 0) →
    ∃ c, c ∈ S.isoQS T (γ 0) (γ 1) ∧ c ∈ S.adQS T (γ 0) T (γ 1)

theorem mem_Icc_one_sub {t : ℝ} (ht : t ∈ Icc (0 : ℝ) 1) : 1 - t ∈ Icc (0 : ℝ) 1 :=
  ⟨by linarith [ht.2], by linarith [ht.1]⟩

/-- 付録A.1: X 系と Y 系に、吸熱量に比例して媒介変数をふった等温準静操作の経路
（(A.1), (A.2)）があれば、(5.25) の α について (5.26) が等温準静かつ断熱準静な操作として存在する。 -/
theorem appA_simple (hZ : S.ZeroHeatPostulate) {T : ℝ} (hT : 0 < T) {ξ υ : ℝ → V}
    (hξ : ContinuousOn ξ (Icc 0 1)) (hυ : ContinuousOn υ (Icc 0 1))
    (cξ : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (ξ t) (ξ 0)) (cυ : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (υ t) (υ 0))
    (qξ : ∀ t ∈ Icc (0 : ℝ) 1, S.Q T (ξ 0) (ξ t) = t * S.Q T (ξ 0) (ξ 1))
    (qυ : ∀ t ∈ Icc (0 : ℝ) 1, S.Q T (υ 0) (υ t) = t * S.Q T (υ 0) (υ 1))
    {α : ℝ} (hα : 0 < α) (h525 : S.Q T (ξ 0) (ξ 1) = α * S.Q T (υ 0) (υ 1)) :
    ∃ c, c ∈ S.isoQS T (ξ 1 + α • υ 0) (ξ 0 + α • υ 1) ∧
      c ∈ S.adQS T (ξ 1 + α • υ 0) T (ξ 0 + α • υ 1) := by
  have h0 : (0 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨le_rfl, zero_le_one⟩
  have h1 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  -- 途中の状態 (T; X_{1-η}, αY_η)
  set γ : ℝ → V := fun t => ξ (1 - t) + α • υ t with hγ
  have hγ0 : γ 0 = ξ 1 + α • υ 0 := by simp [hγ]
  have hγ1 : γ 1 = ξ 0 + α • υ 1 := by simp [hγ]
  have cont : ContinuousOn γ (Icc 0 1) := by
    refine ContinuousOn.add ?_ (hυ.const_smul α)
    exact hξ.comp (continuous_const.sub continuous_id).continuousOn
      (fun t ht => mem_Icc_one_sub ht)
  have cξ1 : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (ξ (1 - t)) (ξ 1) := fun t ht =>
    S.conn_trans (cξ _ (mem_Icc_one_sub ht)) (S.conn_symm (cξ 1 h1))
  have conn : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (γ t) (γ 0) := by
    intro t ht
    rw [hγ0]
    exact S.conn_add (cξ1 t ht) (S.conn_smul hα (cυ t ht))
  -- (A.5): 途中までの吸熱量はつねに 0
  have heat : ∀ t ∈ Icc (0 : ℝ) 1, S.Q T (γ 0) (γ t) = 0 := by
    intro t ht
    rw [hγ0]
    show S.Q T (ξ 1 + α • υ 0) (ξ (1 - t) + α • υ t) = 0
    rw [S.Q_add_comp hT (S.conn_symm (cξ1 t ht)) (S.conn_smul hα (S.conn_symm (cυ t ht))),
      S.Q_smul hT hα (S.conn_symm (cυ t ht))]
    have e₁ := S.Q_add hT (S.conn_symm (cξ 1 h1)) (S.conn_symm (cξ1 t ht))
    have e₂ := qξ (1 - t) (mem_Icc_one_sub ht)
    have e₃ := qυ t ht
    rw [e₃]
    linear_combination e₂ - e₁ - t * h525
  obtain ⟨c, hc⟩ := hZ hT cont conn heat
  rw [hγ0, hγ1] at hc
  exact ⟨c, hc⟩

/-- 5-4節の論法（`carnot_ratio`）を、自分自身を基準にした吸熱量 `Q` で言い直したもの。
四つの状態のうち、等温準静操作と断熱準静操作の存在は要請から出す。 -/
theorem carnot_of_pair {T T' α c : ℝ} {x₀ x₁ x₀' x₁' y₀ y₁ y₀' y₁' : V} (hT : 0 < T)
    (hx : S.conn x₀ x₁) (hy : S.conn y₀ y₁)
    (hdx : (S.adQS T x₀ T' x₀').Nonempty) (hbx : (S.adQS T x₁ T' x₁').Nonempty)
    (hdy : (S.adQS T y₀ T' y₀').Nonempty) (hby : (S.adQS T y₁ T' y₁').Nonempty)
    (hα : 0 < α) (h525 : S.Q T x₀ x₁ = α * S.Q T y₀ y₁)
    (h526 : c ∈ S.isoQS T (x₁ + α • y₀) (x₀ + α • y₁))
    (h526' : c ∈ S.adQS T (x₁ + α • y₀) T (x₀ + α • y₁)) :
    S.Q T' x₀' x₁' = α * S.Q T' y₀' y₁' := by
  obtain ⟨dx, hdx⟩ := hdx
  obtain ⟨bx, hbx⟩ := hbx
  obtain ⟨dy, hdy⟩ := hdy
  obtain ⟨by', hby⟩ := hby
  have hT' : 0 < T' := (S.ad_pos (S.adQS_sub hdx)).2
  have cx₀ : S.conn x₀ x₀' := S.ad_conn (S.adQS_sub hdx)
  have cx₁ : S.conn x₁ x₁' := S.ad_conn (S.adQS_sub hbx)
  have cy₀ : S.conn y₀ y₀' := S.ad_conn (S.adQS_sub hdy)
  have cy₁ : S.conn y₁ y₁' := S.ad_conn (S.adQS_sub hby)
  have cx' : S.conn x₀' x₁' := S.conn_trans (S.conn_symm cx₀) (S.conn_trans hx cx₁)
  have cy' : S.conn y₀' y₁' := S.conn_trans (S.conn_symm cy₀) (S.conn_trans hy cy₁)
  let DX : S.CarnotData T T' x₀ x₁ x₀' x₁' :=
    ⟨_, _, dx, bx, S.Wmax_mem hT hx, S.Wmax_mem hT' cx', hdx, hbx⟩
  let DY : S.CarnotData T T' y₀ y₁ y₀' y₁' :=
    ⟨_, _, dy, by', S.Wmax_mem hT hy, S.Wmax_mem hT' cy', hdy, hby⟩
  have key := S.carnot_ratio hT DX DY (S.conn_self hx) (S.conn_symm hx) (S.conn_symm cx₀)
    (S.conn_symm (S.conn_trans hx cx₁)) (S.conn_self hy) (S.conn_symm hy) (S.conn_symm cy₀)
    (S.conn_symm (S.conn_trans hy cy₁)) hα h525 h526 h526'
  rw [S.Q_eq_Qmax hT hT' (S.conn_symm cx₀) (S.conn_symm (S.conn_trans hx cx₁)),
    S.Q_eq_Qmax hT hT' (S.conn_symm cy₀) (S.conn_symm (S.conn_trans hy cy₁))]
  exact key

/-- 付録A.2 で「もう一つの系」として使う、吸熱量で名前をつけた状態の族 `(T;Y_ν)`, `-1 < ν < 1`（(A.6)）。
本文は「示量変数を動かしたとき環境と少しでも熱をやりとりする系では、必ず選ぶことができる」と書く。 -/
structure HeatScale (T : ℝ) where
  Y : ℝ → V
  QY : ℝ
  hQY : 0 < QY
  cont : ContinuousOn Y (Ioo (-1) 1)
  conn : ∀ ν ∈ Ioo (-1 : ℝ) 1, S.conn (Y ν) (Y 0)
  heat : ∀ ν ∈ Ioo (-1 : ℝ) 1, S.Q T (Y 0) (Y ν) = ν * QY

/-- 等温準静操作は途中の平衡状態を連続にたどる（付録A.2「操作の途中の状態を連続にパラメターづけする」）。
途中までの吸熱量はその媒介変数について連続（3-6節の `F` の連続性と 4-3節の `U` の連続性の帰結）。 -/
def PathPostulate : Prop :=
  ∀ {T : ℝ} {x y : V}, 0 < T → S.conn x y → ∃ ξ : ℝ → V, ContinuousOn ξ (Icc 0 1) ∧
    ξ 0 = x ∧ ξ 1 = y ∧ (∀ t ∈ Icc (0 : ℝ) 1, S.conn (ξ t) x) ∧
    ContinuousOn (fun t => S.Q T x (ξ t)) (Icc 0 1)

theorem mem_Ioo_of_abs {ν : ℝ} (h : |ν| < 1) : ν ∈ Ioo (-1 : ℝ) 1 := abs_lt.1 h

/-- (A.7): 族 `Y_ν` の中では、最大吸熱量の比は `ν` によらない。 -/
theorem appA_scale (hZ : S.ZeroHeatPostulate) {T T' : ℝ} (hT : 0 < T) (H : S.HeatScale T)
    (Y' : ℝ → V) (hY' : ∀ ν ∈ Ioo (-1 : ℝ) 1, (S.adQS T (H.Y ν) T' (Y' ν)).Nonempty)
    {ν ν' : ℝ} (hν : ν ∈ Ioo (0 : ℝ) 1) (hν' : ν' ∈ Ioo (0 : ℝ) 1) :
    S.Q T' (Y' 0) (Y' ν) / (ν * H.QY) = S.Q T' (Y' 0) (Y' ν') / (ν' * H.QY) := by
  have hQY := H.hQY
  have mem : ∀ {μ s : ℝ}, μ ∈ Ioo (0 : ℝ) 1 → s ∈ Icc (0 : ℝ) 1 → s * μ ∈ Ioo (-1 : ℝ) 1 :=
    fun hμ hs => ⟨by nlinarith [hμ.1, hs.1], by nlinarith [hμ.2, hs.2, hμ.1, hs.1]⟩
  have hI : ∀ {μ : ℝ}, μ ∈ Ioo (0 : ℝ) 1 → μ ∈ Ioo (-1 : ℝ) 1 :=
    fun hμ => ⟨by linarith [hμ.1], hμ.2⟩
  have h0 : (0 : ℝ) ∈ Ioo (-1 : ℝ) 1 := ⟨by norm_num, by norm_num⟩
  -- ξ(s) = Y(sν), υ(s) = Y(sν') は (A.1), (A.2) を満たす
  have path : ∀ {μ : ℝ}, μ ∈ Ioo (0 : ℝ) 1 →
      ContinuousOn (fun s => H.Y (s * μ)) (Icc 0 1) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, S.conn (H.Y (s * μ)) (H.Y (0 * μ))) ∧
      (∀ s ∈ Icc (0 : ℝ) 1, S.Q T (H.Y (0 * μ)) (H.Y (s * μ)) =
        s * S.Q T (H.Y (0 * μ)) (H.Y (1 * μ))) := by
    intro μ hμ
    refine ⟨H.cont.comp (continuous_id.mul continuous_const).continuousOn
      (fun s hs => mem hμ hs), fun s hs => ?_, fun s hs => ?_⟩
    · simpa using H.conn _ (mem hμ hs)
    · simp only [zero_mul, one_mul]
      rw [H.heat _ (mem hμ hs), H.heat _ (hI hμ)]; ring
  obtain ⟨c₁, c₂, c₃⟩ := path hν
  obtain ⟨d₁, d₂, d₃⟩ := path hν'
  have hα : 0 < ν / ν' := div_pos hν.1 hν'.1
  have h525 : S.Q T (H.Y (0 * ν)) (H.Y (1 * ν)) = ν / ν' * S.Q T (H.Y (0 * ν')) (H.Y (1 * ν')) := by
    simp only [zero_mul, one_mul]
    rw [H.heat _ (hI hν), H.heat _ (hI hν')]
    field_simp [hν'.1.ne']
  obtain ⟨c, hc, hc'⟩ := S.appA_simple hZ hT c₁ d₁ c₂ d₂ c₃ d₃ hα h525
  simp only [zero_mul, one_mul] at hc hc'
  have key := S.carnot_of_pair hT (S.conn_symm (H.conn ν (hI hν)))
    (S.conn_symm (H.conn ν' (hI hν'))) (hY' 0 h0) (hY' ν (hI hν)) (hY' 0 h0) (hY' ν' (hI hν'))
    hα (by simpa using h525) hc hc'
  rw [key]
  field_simp [hν.1.ne', hν'.1.ne', hQY.ne']

/-- 付録A.2 の構成: 一般の系の `(T;x₀) → (T;x₁)`（`Qmax > 0`）について、正の定数 `β` と `0 < ν̄ < 1` を選べば、
`(T; x₁, βY₀) → (T; x₀, βY_ν̄)` が等温準静かつ断熱準静な操作として存在する。 -/
theorem appA_balanced (hZ : S.ZeroHeatPostulate) (hP : S.PathPostulate) {T : ℝ} (hT : 0 < T)
    (H : S.HeatScale T) {x₀ x₁ : V} (hx : S.conn x₀ x₁) (hQ : 0 < S.Q T x₀ x₁) :
    ∃ β νb c : ℝ, 0 < β ∧ νb ∈ Ioo (0 : ℝ) 1 ∧ S.Q T x₀ x₁ = β * (νb * H.QY) ∧
      c ∈ S.isoQS T (x₁ + β • H.Y 0) (x₀ + β • H.Y νb) ∧
      c ∈ S.adQS T (x₁ + β • H.Y 0) T (x₀ + β • H.Y νb) := by
  have hQY := H.hQY
  have i0 : (0 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨le_rfl, zero_le_one⟩
  have i1 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  obtain ⟨ξ, hξc, hξ0, hξ1, hξconn, hξQ⟩ := hP hT hx
  have cξ1 : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (ξ (1 - t)) x₁ := fun t ht =>
    S.conn_trans (hξconn _ (mem_Icc_one_sub ht)) hx
  -- Q(η) = Qmax(T; X₁ → X_{1-η})（(A.8)）
  obtain ⟨q, hq⟩ : ∃ q : ℝ → ℝ, ∀ η, q η = S.Q T x₁ (ξ (1 - η)) := ⟨_, fun _ => rfl⟩
  have hqx : ∀ η ∈ Icc (0 : ℝ) 1, q η = S.Q T x₀ (ξ (1 - η)) - S.Q T x₀ x₁ := by
    intro η hη
    have := S.Q_add hT hx (S.conn_symm (cξ1 η hη))
    rw [hq]; linarith
  have qcont : ContinuousOn q (Icc 0 1) := by
    have h1 : ContinuousOn (fun η => S.Q T x₀ (ξ (1 - η)) - S.Q T x₀ x₁) (Icc 0 1) :=
      (hξQ.comp (continuous_const.sub continuous_id).continuousOn
        (fun t ht => mem_Icc_one_sub ht)).sub continuousOn_const
    exact h1.congr hqx
  have q0 : q 0 = 0 := by rw [hq, sub_zero, hξ1]; exact S.Q_self hT (S.conn_self' hx)
  have q1 : q 1 = -S.Q T x₀ x₁ := by rw [hq, sub_self, hξ0]; exact S.Q_rev hT hx
  -- |Q(η)| の上界 M
  obtain ⟨M, hM⟩ := (isCompact_Icc.image_of_continuousOn
    (continuous_abs.comp_continuousOn qcont)).bddAbove
  have hMη : ∀ η ∈ Icc (0 : ℝ) 1, |q η| ≤ M := fun η hη => hM ⟨η, hη, rfl⟩
  have hM0 : 0 ≤ M := le_trans (abs_nonneg _) (hMη 0 i0)
  have hK : 0 < 2 * (M + 1) := by linarith
  -- β と ν(η)（(A.10)）
  obtain ⟨β, hβ⟩ : ∃ β : ℝ, β = 2 * (M + 1) / H.QY := ⟨_, rfl⟩
  have hβpos : 0 < β := by rw [hβ]; positivity
  have hβQ : β * H.QY = 2 * (M + 1) := by rw [hβ]; field_simp
  obtain ⟨ν, hν⟩ : ∃ ν : ℝ → ℝ, ∀ η, ν η = -q η / (2 * (M + 1)) := ⟨_, fun _ => rfl⟩
  have νabs : ∀ η ∈ Icc (0 : ℝ) 1, |ν η| < 1 := by
    intro η hη
    rw [hν, abs_div, abs_neg, abs_of_pos hK, div_lt_one hK]
    linarith [hMη η hη]
  have νI : ∀ η ∈ Icc (0 : ℝ) 1, ν η ∈ Ioo (-1 : ℝ) 1 := fun η hη => mem_Ioo_of_abs (νabs η hη)
  have ν0 : ν 0 = 0 := by rw [hν, q0]; simp
  have νbeq : ν 1 = S.Q T x₀ x₁ / (2 * (M + 1)) := by rw [hν, q1, neg_neg]
  have νbI : ν 1 ∈ Ioo (0 : ℝ) 1 := ⟨by rw [νbeq]; positivity, (abs_lt.1 (νabs 1 i1)).2⟩
  have νcont : ContinuousOn ν (Icc 0 1) :=
    (qcont.neg.div_const (2 * (M + 1))).congr (fun η _ => hν η)
  -- 途中の状態 (T; X_{1-η}, βY_{ν(η)})
  obtain ⟨γ, hγ⟩ : ∃ γ : ℝ → V, ∀ η, γ η = ξ (1 - η) + β • H.Y (ν η) := ⟨_, fun _ => rfl⟩
  have hγ0 : γ 0 = x₁ + β • H.Y 0 := by rw [hγ, sub_zero, hξ1, ν0]
  have hγ1 : γ 1 = x₀ + β • H.Y (ν 1) := by rw [hγ, sub_self, hξ0]
  have cont : ContinuousOn γ (Icc 0 1) := by
    refine ContinuousOn.congr (ContinuousOn.add ?_ (ContinuousOn.const_smul ?_ β)) (fun η _ => hγ η)
    · exact hξc.comp (continuous_const.sub continuous_id).continuousOn
        (fun t ht => mem_Icc_one_sub ht)
    · exact H.cont.comp νcont νI
  have conn : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (γ t) (γ 0) := by
    intro t ht
    rw [hγ t, hγ0]
    exact S.conn_add (cξ1 t ht) (S.conn_smul hβpos (H.conn _ (νI t ht)))
  -- (A.9) の右辺はつねに 0
  have heat : ∀ t ∈ Icc (0 : ℝ) 1, S.Q T (γ 0) (γ t) = 0 := by
    intro t ht
    have hI := νI t ht
    rw [hγ0, hγ t,
      S.Q_add_comp hT (S.conn_symm (cξ1 t ht)) (S.conn_smul hβpos (S.conn_symm (H.conn _ hI))),
      S.Q_smul hT hβpos (S.conn_symm (H.conn _ hI)), H.heat _ hI, ← hq, hν,
      show β * (-q t / (2 * (M + 1)) * H.QY) = -q t / (2 * (M + 1)) * (β * H.QY) by ring, hβQ]
    field_simp
    ring
  obtain ⟨c, hc⟩ := hZ hT cont conn heat
  rw [hγ0, hγ1] at hc
  refine ⟨β, ν 1, c, hβpos, νbI, ?_, hc⟩
  rw [νbeq, show β * (S.Q T x₀ x₁ / (2 * (M + 1)) * H.QY) =
    S.Q T x₀ x₁ / (2 * (M + 1)) * (β * H.QY) by ring, hβQ]
  field_simp

/-- 結果5.2（Carnot の定理）の付録A.2 による完全な形 (A.12): 任意の系の任意の参照点について、
最大吸熱量の比 `Qmax(T'; x₀' → x₁') / Qmax(T; x₀ → x₁)` は、吸熱量の族 `Y_ν` で測った同じ比に等しい。
したがって系の選択と参照点の選び方によらない。 -/
theorem carnot (hZ : S.ZeroHeatPostulate) (hP : S.PathPostulate) {T T' : ℝ} (hT : 0 < T)
    (H : S.HeatScale T) (Y' : ℝ → V)
    (hY' : ∀ ν ∈ Ioo (-1 : ℝ) 1, (S.adQS T (H.Y ν) T' (Y' ν)).Nonempty)
    {x₀ x₁ x₀' x₁' : V} (hx : S.conn x₀ x₁) (hQ : 0 < S.Q T x₀ x₁)
    (hdx : (S.adQS T x₀ T' x₀').Nonempty) (hbx : (S.adQS T x₁ T' x₁').Nonempty) :
    S.Q T' x₀' x₁' / S.Q T x₀ x₁ = S.Q T' (Y' 0) (Y' (1 / 2)) / (1 / 2 * H.QY) := by
  have hQY := H.hQY
  have h0 : (0 : ℝ) ∈ Ioo (-1 : ℝ) 1 := ⟨by norm_num, by norm_num⟩
  obtain ⟨β, νb, c, hβ, hνb, hbal, hc, hc'⟩ := S.appA_balanced hZ hP hT H hx hQ
  have hνbm : νb ∈ Ioo (-1 : ℝ) 1 := ⟨by linarith [hνb.1], hνb.2⟩
  have h525 : S.Q T x₀ x₁ = β * S.Q T (H.Y 0) (H.Y νb) := by rw [H.heat _ hνbm]; exact hbal
  have key := S.carnot_of_pair hT hx (S.conn_symm (H.conn νb hνbm)) hdx hbx (hY' 0 h0)
    (hY' νb hνbm) hβ h525 hc hc'
  have scale := S.appA_scale hZ hT H Y' hY' (ν' := 1 / 2) hνb ⟨by norm_num, by norm_num⟩
  rw [← scale, key, hbal]
  field_simp [hQY.ne', hβ.ne', hνb.1.ne']

/-! ## ベクトル和で合成を表すときの近道

`Composite` では状態の空間がベクトル空間で、合成が和、物質量の倍が `c •` で書けている。
このとき連結な二状態を結ぶ直線 `x + t • (y - x)` の上では、(5.10) と (5.11) から
途中までの吸熱量が `t` に比例する。したがって二状態の間の吸熱量が 0 なら、
脚注2 の要請だけで (5.26) が出て、付録A.2 の `HeatScale` や `PathPostulate` は要らない。
本が付録A で経路を手で組み立てるのは、合成を和で表す構造を前提にしない一般の場合のためである。 -/

/-- 直線経路の上では、途中までの吸熱量は媒介変数に比例する。 -/
theorem Q_line {T : ℝ} {x y : V} (hT : 0 < T) (hxy : S.conn x y) {t : ℝ}
    (ht : t ∈ Icc (0 : ℝ) 1) :
    S.conn (x + t • (y - x)) x ∧ S.Q T x (x + t • (y - x)) = t * S.Q T x y := by
  have hxx : S.conn x x := S.conn_self hxy
  rcases eq_or_lt_of_le ht.1 with h0 | h0
  · subst h0
    simp only [zero_smul, add_zero, zero_mul]
    exact ⟨hxx, S.Q_self hT hxx⟩
  rcases eq_or_lt_of_le ht.2 with h1 | h1
  · subst h1
    simp only [one_smul, add_sub_cancel, one_mul]
    exact ⟨S.conn_symm hxy, trivial⟩
  have hs : 0 < 1 - t := by linarith
  have ex : x = (1 - t) • x + t • x := by rw [← add_smul]; simp
  have ey : x + t • (y - x) = (1 - t) • x + t • y := by
    rw [smul_sub, sub_smul, one_smul]; abel
  have c₁ : S.conn ((1 - t) • x) ((1 - t) • x) := S.conn_smul hs hxx
  have c₂ : S.conn (t • x) (t • y) := S.conn_smul h0 hxy
  have k₁ := S.conn_add c₁ (S.conn_symm c₂)
  have k₂ := S.Q_add_comp hT c₁ c₂
  rw [← ex] at k₁ k₂
  refine ⟨by rw [ey]; exact k₁, ?_⟩
  rw [ey, k₂, S.Q_smul hT hs hxx, S.Q_smul hT h0 hxy, S.Q_self hT hxx]
  ring

/-- 吸熱量 0 の連結な二状態は、脚注2 の要請だけで、同じ端点を結ぶ等温準静操作と断熱準静操作を
仕事が等しくなるように選べる。 -/
theorem zeroHeat_direct (hZ : S.ZeroHeatPostulate) {T : ℝ} (hT : 0 < T) {x y : V}
    (hxy : S.conn x y) (hQ : S.Q T x y = 0) :
    ∃ c, c ∈ S.isoQS T x y ∧ c ∈ S.adQS T x T y := by
  set γ : ℝ → V := fun t => x + t • (y - x) with hγ
  have hγ0 : γ 0 = x := by simp [hγ]
  have hγ1 : γ 1 = y := by simp [hγ]
  have cont : ContinuousOn γ (Icc 0 1) :=
    (continuous_const.add (continuous_id.smul continuous_const)).continuousOn
  have conn : ∀ t ∈ Icc (0 : ℝ) 1, S.conn (γ t) (γ 0) := fun t ht => by
    rw [hγ0]; exact (S.Q_line hT hxy ht).1
  have heat : ∀ t ∈ Icc (0 : ℝ) 1, S.Q T (γ 0) (γ t) = 0 := fun t ht => by
    rw [hγ0]; show S.Q T x (x + t • (y - x)) = 0
    rw [(S.Q_line hT hxy ht).2, hQ, mul_zero]
  obtain ⟨c, hc⟩ := hZ hT cont conn heat
  rw [hγ0, hγ1] at hc
  exact ⟨c, hc⟩

/-- ベクトル和の合成では、付録A.2 の `PathPostulate` は直線経路で満たされる。 -/
theorem pathPostulate_of_line : S.PathPostulate := by
  intro T x y hT hxy
  refine ⟨fun t => x + t • (y - x),
    (continuous_const.add (continuous_id.smul continuous_const)).continuousOn,
    by simp, by simp, fun t ht => (S.Q_line hT hxy ht).1, ?_⟩
  exact ((continuous_id.mul continuous_const).continuousOn).congr
    (fun t ht => (S.Q_line hT hxy ht).2)

/-- Carnot の定理 (5.24) を、脚注2 の要請と合成の構造だけから出したもの。
(5.25) の釣り合い `Q(T;X₀→X₁) = α Q(T;Y₀→Y₁)` があれば、温度 `T'` でも同じ比が成り立つ。 -/
theorem carnot_direct (hZ : S.ZeroHeatPostulate) {T T' α : ℝ} {x₀ x₁ x₀' x₁' y₀ y₁ y₀' y₁' : V}
    (hT : 0 < T) (hx : S.conn x₀ x₁) (hy : S.conn y₀ y₁)
    (hdx : (S.adQS T x₀ T' x₀').Nonempty) (hbx : (S.adQS T x₁ T' x₁').Nonempty)
    (hdy : (S.adQS T y₀ T' y₀').Nonempty) (hby : (S.adQS T y₁ T' y₁').Nonempty)
    (hα : 0 < α) (h525 : S.Q T x₀ x₁ = α * S.Q T y₀ y₁) :
    S.Q T' x₀' x₁' = α * S.Q T' y₀' y₁' := by
  have hc : S.conn (x₁ + α • y₀) (x₀ + α • y₁) :=
    S.conn_add (S.conn_symm hx) (S.conn_smul hα hy)
  have hQ : S.Q T (x₁ + α • y₀) (x₀ + α • y₁) = 0 := by
    rw [S.Q_add_comp hT (S.conn_symm hx) (S.conn_smul hα hy), S.Q_smul hT hα hy, S.Q_rev hT hx,
      h525]
    ring
  obtain ⟨c, h1, h2⟩ := S.zeroHeat_direct hZ hT hc hQ
  exact S.carnot_of_pair hT hx hy hdx hbx hdy hby hα h525 h1 h2

end Composite

end Tasaki
