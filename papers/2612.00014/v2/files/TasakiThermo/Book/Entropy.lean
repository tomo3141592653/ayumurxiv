import TasakiThermo.Book.Absolute

/-!
# 6章: エントロピーとエントロピー原理

本文 (6.5) は `S(T;X) = (U(T;X) − F[T;X]) / T` と定義し、基準状態 `(T*;X*)` と断熱準静操作で
結ばれる状態で `S = S*` になるよう `F` の基準点 `X₀(T)` を選ぶ（(6.8), (6.9)）。
このとき (6.7) `Qmax(T; X₁ → X₂) = T {S(T;X₂) − S(T;X₁)}` が成り立つ。

ここでは同じ量を、基準温度 `T*` への断熱準静操作で直接書く:
`(T;x) → (T*;x̌)` を断熱準静操作として `S(T;x) = S* + Qmax(T*; X* → x̌) / T*`。
`x̌` の選び方によらないこと（同じ温度どうしの可逆な断熱操作の吸熱量は 0）を示してから、
(6.7)、結果6.1, 6.3, 6.2, 6.5 を導く。
-/

namespace Tasaki

open Set

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V]

namespace System

variable {X : Type*} (S : System X)

/-- 同じ温度の二状態が、互いに逆向きの断熱操作（仕事 `w` と `-w`）で結ばれていれば、吸熱量は 0。 -/
theorem Q_eq_zero_of_ad_rev {T : ℝ} {a b : X} {w : ℝ} (hT : 0 < T) (hab : S.conn a b)
    (h : w ∈ S.ad T a T b)
    (h' : -w ∈ S.ad T b T a) : S.Q T a b = 0 := by
  have le₁ := (S.isoQS_isGreatest (S.Wmax_mem hT hab)).2 (S.iso_of_ad h)
  have le₂ := (S.isoQS_isGreatest (S.Wmax_mem hT (S.conn_symm hab))).2 (S.iso_of_ad h')
  rw [S.Wmax_rev hT hab] at le₂
  have e := S.Wad_eq_U_sub hT (S.conn_self hab) (S.conn_symm hab) h
  unfold Q Qmax
  linarith

end System

/-- 田崎の体系の前提一式。`S` は系を組み合わせられる体系、`hZ` は付録A 脚注2 の要請、
`hP` は準静操作の経路と吸熱量の連続性、`G` は理想気体、`reach` は (5.12) で使う
「任意の温度まで断熱準静操作で行ける」こと。`Tr` は 6-1節の基準温度。基準点 `xr` と基準エントロピー `Sr` はエントロピーの引数にする。 -/
structure Thermo (V : Type*) [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
    [ContinuousSMul ℝ V] where
  S : Composite V
  hZ : S.ZeroHeatPostulate
  hP : S.PathPostulate
  G : S.IdealGas
  reach : ∀ {T T' : ℝ} {x : V}, S.conn x x → 0 < T → 0 < T' → ∃ y, (S.adQS T x T' y).Nonempty
  Tr : ℝ
  hTr : 0 < Tr

namespace Thermo

variable (M : Thermo V) {xr : V} {Sr : ℝ}

open Classical in
/-- `(T;x)` から基準温度 `T*` への断熱準静操作の行き先 `x̌`（一つ選ぶ）。 -/
noncomputable def down (T : ℝ) (x : V) : V :=
  if h : M.S.conn x x ∧ 0 < T then (M.reach h.1 h.2 M.hTr).choose else x

theorem down_spec {T : ℝ} {x : V} (hx : M.S.conn x x) (hT : 0 < T) :
    (M.S.adQS T x M.Tr (M.down T x)).Nonempty := by
  unfold down; rw [dif_pos (show M.S.conn x x ∧ 0 < T from ⟨hx, hT⟩)]; exact (M.reach hx hT M.hTr).choose_spec

/-- エントロピー `S(T;x)`。 -/
noncomputable def ent (xr : V) (Sr : ℝ) (T : ℝ) (x : V) : ℝ := Sr + M.S.Q M.Tr xr (M.down T x) / M.Tr

theorem down_conn {T : ℝ} {x : V} (hT : 0 < T) (hx : M.S.conn x xr) :
    M.S.conn (M.down T x) xr :=
  M.S.conn_trans (M.S.conn_symm (M.S.ad_conn (M.S.adQS_sub (M.down_spec (M.S.conn_self hx) hT).some_mem))) hx

/-- (6.7): `Qmax(T; x₁ → x₂) = T {S(T;x₂) − S(T;x₁)}`。 -/
theorem Q_eq {T : ℝ} {x₁ x₂ : V} (hT : 0 < T) (h₁ : M.S.conn x₁ xr) (h₂ : M.S.conn x₂ xr) :
    M.S.Q T x₁ x₂ = T * (M.ent xr Sr T x₂ - M.ent xr Sr T x₁) := by
  have sc := M.S.heat_scaling M.hZ M.hP M.G hT M.hTr (M.S.conn_trans h₁ (M.S.conn_symm h₂))
    (M.down_spec (M.S.conn_self h₁) hT) (M.down_spec (M.S.conn_self h₂) hT)
  have d₁ := M.down_conn hT h₁
  have d₂ := M.down_conn hT h₂
  have add := M.S.Q_add M.hTr (M.S.conn_symm d₁) (M.S.conn_trans d₁ (M.S.conn_symm d₂))
  unfold ent
  rw [add, sc]
  field_simp [M.hTr.ne', hT.ne']
  ring

/-- 結果6.1: 断熱準静操作でエントロピーは変わらない。 -/
theorem ent_eq_of_adQS {T T' : ℝ} {x x' : V} (hx : M.S.conn x xr) {w : ℝ}
    (h : w ∈ M.S.adQS T x T' x') : M.ent xr Sr T x = M.ent xr Sr T' x' := by
  obtain ⟨hT, hT'⟩ := M.S.ad_pos (M.S.adQS_sub h)
  have hx' : M.S.conn x' xr := M.S.conn_trans (M.S.conn_symm (M.S.ad_conn (M.S.adQS_sub h))) hx
  obtain ⟨u, hu⟩ := M.down_spec (M.S.conn_self hx) hT
  obtain ⟨u', hu'⟩ := M.down_spec (M.S.conn_self hx') hT'
  -- (T*; x̌) ← (T;x) → (T';x') → (T*; x̌') とその逆
  have fwd := M.S.ad_comp (M.S.ad_comp (M.S.adQS_sub (M.S.adQS_rev hu)) (M.S.adQS_sub h))
    (M.S.adQS_sub hu')
  have bwd := M.S.ad_comp (M.S.ad_comp (M.S.adQS_sub (M.S.adQS_rev hu')) (M.S.adQS_sub
    (M.S.adQS_rev h))) (M.S.adQS_sub hu)
  have d := M.down_conn hT hx
  have d' := M.down_conn hT' hx'
  have z := M.S.Q_eq_zero_of_ad_rev M.hTr (M.S.conn_trans d (M.S.conn_symm d')) fwd
    (by convert bwd using 1; ring)
  have add := M.S.Q_add M.hTr (M.S.conn_symm d) (M.S.conn_trans d (M.S.conn_symm d'))
  unfold ent
  rw [add, z, add_zero]

/-- 結果6.3: エントロピーは温度の増加関数。 -/
theorem ent_strictMono {T T' : ℝ} {x : V} (hx : M.S.conn x xr) (hT : 0 < T) (hlt : T < T') :
    M.ent xr Sr T x < M.ent xr Sr T' x := by
  have hT' : 0 < T' := hT.trans hlt
  obtain ⟨x₃, w, hw⟩ := M.reach (M.S.conn_self hx) hT hT'
  have c₃ : M.S.conn x x₃ := M.S.ad_conn (M.S.adQS_sub hw)
  -- 温度 T' の等温サイクル (6.24): (T';x) → (T';x₃) → (T;x) → (T';x)
  have cyc := M.S.kelvin (M.S.iso_comp (M.S.isoQS_sub (M.S.Wmax_mem hT' c₃))
    (M.S.iso_of_ad (M.S.adQS_sub (M.S.adQS_rev hw))))
  have e := M.S.Wad_eq_U_sub hT (M.S.conn_self c₃) (M.S.conn_symm c₃) (M.S.adQS_sub hw)
  have q := M.S.Q_eq_Qmax hT hT' (M.S.conn_self c₃) (M.S.conn_symm c₃) (xₛ := x) (Tₛ := T) (T := T')
  unfold System.Qmax at q
  have hU := M.S.U_strictMono hT (M.S.conn_self c₃) hT hlt
  have qe := M.Q_eq (Sr := Sr) hT' hx (M.S.conn_trans (M.S.conn_symm c₃) hx)
  have s₃ := M.ent_eq_of_adQS (Sr := Sr) hx hw
  rw [← s₃] at qe
  nlinarith

theorem ent_mono {T T' : ℝ} {x : V} (hx : M.S.conn x xr) (hT : 0 < T) (hle : T ≤ T') :
    M.ent xr Sr T x ≤ M.ent xr Sr T' x := by
  rcases hle.lt_or_eq with h | rfl
  · exact (M.ent_strictMono hx hT h).le
  · exact le_rfl

/-- 結果6.2: エントロピーが等しければ断熱準静操作がある。 -/
theorem adQS_of_ent_eq {T T' : ℝ} {x x' : V} (hT : 0 < T) (hT' : 0 < T') (hx : M.S.conn x xr)
    (hxx' : M.S.conn x x') (h : M.ent xr Sr T x = M.ent xr Sr T' x') : (M.S.adQS T x T' x').Nonempty := by
  obtain ⟨T'', hT'', w, hw⟩ := M.S.adQS_exists hT hxx'
  have hx' : M.S.conn x' xr := M.S.conn_trans (M.S.conn_symm hxx') hx
  have e := M.ent_eq_of_adQS (Sr := Sr) hx hw
  rcases lt_trichotomy T'' T' with hlt | rfl | hgt
  · have := M.ent_strictMono (Sr := Sr) hx' hT'' hlt; linarith
  · exact ⟨w, hw⟩
  · have := M.ent_strictMono (Sr := Sr) hx' hT' hgt; linarith

/-- 結果6.5（エントロピー原理）: 移り合える `x, x'` と任意の温度について、
断熱操作 `(T;x) → (T';x')` が可能であることと `S(T;x) ≤ S(T';x')` は同値。 -/
theorem entropy_principle {T T' : ℝ} {x x' : V} (hT : 0 < T) (hT' : 0 < T')
    (hx : M.S.conn x xr) (hxx' : M.S.conn x x') :
    (M.S.ad T x T' x').Nonempty ↔ M.ent xr Sr T x ≤ M.ent xr Sr T' x' := by
  have hx' : M.S.conn x' xr := M.S.conn_trans (M.S.conn_symm hxx') hx
  constructor
  · rintro ⟨w, hw⟩
    -- (T';x') から x へ戻る断熱準静操作と合わせ、X を変えない断熱操作を作る
    obtain ⟨T'', hT'', u, hu⟩ := M.S.adQS_exists hT' (M.S.conn_symm hxx')
    have hle := M.S.le_of_ad_same (M.S.ad_comp hw (M.S.adQS_sub hu))
    rw [M.ent_eq_of_adQS (Sr := Sr) hx' hu]
    exact M.ent_mono hx hT hle
  · intro h
    obtain ⟨T'', hT'', w, hw⟩ := M.S.adQS_exists hT hxx'
    have e := M.ent_eq_of_adQS (Sr := Sr) hx hw
    rcases lt_trichotomy T'' T' with hlt | rfl | hgt
    · obtain ⟨u, hu, -⟩ := M.S.heat_up (M.S.conn_self hx') hT'' hlt
      exact ⟨_, M.S.ad_comp (M.S.adQS_sub hw) hu⟩
    · exact ⟨w, M.S.adQS_sub hw⟩
    · have := M.ent_strictMono (Sr := Sr) hx' hT' hgt; linarith

end Thermo

end Tasaki
