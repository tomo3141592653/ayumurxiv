import TasakiThermo.Basic

/-!
# 田崎『熱力学』の要請から Planck の原理まで（単一の系）

平衡状態は温度 `T > 0` と示量変数の組 `x : X` の組 `(T;x)`（要請2.1, 2.2, 2.4, 結果2.3）。
操作そのものは扱わず、ある操作で系が外界にする仕事の値の集合として扱う。

* `iso T x y`   : 温度 `T` の環境での等温操作 `(T;x) → (T;y)` の仕事の集合（3-1節）
* `isoQS T x y` : そのうち等温準静操作の仕事（3-1節）
* `ad T x T' y` : 断熱操作 `(T;x) → (T';y)` の仕事の集合（4-1節）
* `adQS T x T' y`: そのうち断熱準静操作の仕事（4-1節）
-/

namespace Tasaki

/-- 一つの熱力学的な系についての、本の要請と本文で置かれた仮定。 -/
structure System (X : Type*) where
  /-- 示量変数の組 `x, y` が互いに何らかの操作で移り合える（2-3節） -/
  conn : X → X → Prop
  /-- `conn x x` は「`x` が実際の系の状態である」ことを表す。0 ベクトル（空の系）などは除く -/
  conn_refl_of : ∀ {x y}, conn x y → conn x x
  conn_symm : ∀ {x y}, conn x y → conn y x
  conn_trans : ∀ {x y z}, conn x y → conn y z → conn x z
  iso : ℝ → X → X → Set ℝ
  isoQS : ℝ → X → X → Set ℝ
  /-- 等温準静操作は等温操作の一種 -/
  isoQS_sub : ∀ {T x y w}, w ∈ isoQS T x y → w ∈ iso T x y
  /-- 移り合える組の間には等温準静操作がある（3-5節 (3.12) の前提） -/
  isoQS_exists : ∀ {T x y}, 0 < T → conn x y → (isoQS T x y).Nonempty
  /-- 等温準静操作は逆向きにでき、仕事は `-W`（3-1節） -/
  isoQS_rev : ∀ {T x y w}, w ∈ isoQS T x y → -w ∈ isoQS T y x
  /-- 等温操作は続けて行なえ、仕事は足し算（3-1節） -/
  iso_comp : ∀ {T x y z w₁ w₂}, w₁ ∈ iso T x y → w₂ ∈ iso T y z → w₁ + w₂ ∈ iso T x z
  /-- 要請3.1（Kelvin の原理）: 等温サイクルの仕事は正にならない -/
  kelvin : ∀ {T x w}, w ∈ iso T x x → w ≤ 0
  ad : ℝ → X → ℝ → X → Set ℝ
  adQS : ℝ → X → ℝ → X → Set ℝ
  adQS_sub : ∀ {T x T' y w}, w ∈ adQS T x T' y → w ∈ ad T x T' y
  /-- 移り合える組なら、任意の温度から断熱準静操作ができる（到達温度は系が決める、4-1節） -/
  adQS_exists : ∀ {T x y}, 0 < T → conn x y → ∃ T', 0 < T' ∧ (adQS T x T' y).Nonempty
  /-- 断熱準静操作は逆向きにでき、仕事は `-W`（4-1節） -/
  adQS_rev : ∀ {T x T' y w}, w ∈ adQS T x T' y → -w ∈ adQS T' y T x
  /-- 断熱操作は続けて行なえ、仕事は足し算（4-2節 (4.10)） -/
  ad_comp : ∀ {T₁ x₁ T₂ x₂ T₃ x₃ w₁ w₂}, w₁ ∈ ad T₁ x₁ T₂ x₂ → w₂ ∈ ad T₂ x₂ T₃ x₃ →
    w₁ + w₂ ∈ ad T₁ x₁ T₃ x₃
  /-- 何もしないのも断熱操作（4-2節 (4.11)） -/
  ad_refl : ∀ {T x}, 0 < T → conn x x → (0 : ℝ) ∈ ad T x T x
  /-- 断熱操作は正の温度の平衡状態どうしを結ぶ -/
  ad_pos : ∀ {T x T' y w}, w ∈ ad T x T' y → 0 < T ∧ 0 < T'
  /-- 断熱操作で移れるなら、操作で移り合える -/
  ad_conn : ∀ {T x T' y w}, w ∈ ad T x T' y → conn x y
  /-- 要請4.3（エネルギー保存則）: 断熱操作の仕事は始めと終わりの状態だけで決まる -/
  energy : ∀ {T x T' y w w'}, w ∈ ad T x T' y → w' ∈ ad T x T' y → w = w'
  /-- 要請4.1（温度を上げる断熱操作）: その際、外界は系に正の仕事をする -/
  heat_up : ∀ {T T' x}, conn x x → 0 < T → T < T' → ∃ w ∈ ad T x T' x, w < 0
  /-- 温度 `T` の環境の中で系を断熱壁で囲んで断熱操作をし、最後に断熱壁を外して
  環境と接触させる操作は、温度 `T` の等温操作（3-1節。断熱壁の着脱は仕事 0、2-3節） -/
  iso_of_ad : ∀ {T x T' y w}, w ∈ ad T x T' y → w ∈ iso T x y

namespace System

variable {X : Type*} (S : System X)

theorem conn_self {x y : X} (h : S.conn x y) : S.conn x x := S.conn_refl_of h

theorem conn_self' {x y : X} (h : S.conn x y) : S.conn y y := S.conn_refl_of (S.conn_symm h)

/-! ## 3章: Kelvin の原理から自由エネルギーへ -/

/-- 結果3.2: 等温準静サイクルの仕事は 0。 -/
theorem isoQS_cycle {T : ℝ} {x : X} {w : ℝ} (h : w ∈ S.isoQS T x x) : w = 0 := by
  have h₁ := S.kelvin (S.isoQS_sub h)
  have h₂ := S.kelvin (S.isoQS_sub (S.isoQS_rev h))
  linarith

/-- 結果3.3（最大仕事の原理）: 等温準静操作の仕事は、同じ始点・終点の等温操作の仕事の最大値。 -/
theorem isoQS_isGreatest {T : ℝ} {x y : X} {w : ℝ} (h : w ∈ S.isoQS T x y) :
    IsGreatest (S.iso T x y) w := by
  refine ⟨S.isoQS_sub h, fun w' hw' => ?_⟩
  have := S.kelvin (S.iso_comp hw' (S.isoQS_sub (S.isoQS_rev h)))
  linarith

/-- 最大仕事 `Wmax(T; x → y)`（3-5節）。 -/
noncomputable def Wmax (T : ℝ) (x y : X) : ℝ := sSup (S.iso T x y)

theorem Wmax_eq {T : ℝ} {x y : X} {w : ℝ} (h : w ∈ S.isoQS T x y) : S.Wmax T x y = w :=
  (S.isoQS_isGreatest h).csSup_eq

/-- 等温準静操作の仕事は操作の選び方によらない（結果3.3 の帰結）。 -/
theorem isoQS_unique {T : ℝ} {x y : X} {w w' : ℝ} (h : w ∈ S.isoQS T x y)
    (h' : w' ∈ S.isoQS T x y) : w = w' := by
  rw [← S.Wmax_eq h, S.Wmax_eq h']

theorem Wmax_mem {T : ℝ} {x y : X} (hT : 0 < T) (hc : S.conn x y) :
    S.Wmax T x y ∈ S.isoQS T x y := by
  obtain ⟨w, hw⟩ := S.isoQS_exists hT hc
  rw [S.Wmax_eq hw]; exact hw

/-- (3.14) -/
theorem Wmax_rev {T : ℝ} {x y : X} (hT : 0 < T) (hc : S.conn x y) :
    S.Wmax T y x = -S.Wmax T x y :=
  S.Wmax_eq (S.isoQS_rev (S.Wmax_mem hT hc))

/-- (3.16) 和の規則 -/
theorem Wmax_add {T : ℝ} {x y z : X} (hT : 0 < T) (hxy : S.conn x y) (hyz : S.conn y z) :
    S.Wmax T x z = S.Wmax T x y + S.Wmax T y z := by
  have h₁ := S.Wmax_mem hT hxy
  have h₂ := S.Wmax_mem hT hyz
  have hmax := S.isoQS_isGreatest (S.Wmax_mem hT (S.conn_trans hxy hyz))
  -- 上界: 二段階の操作も等温操作
  have le1 : S.Wmax T x y + S.Wmax T y z ≤ S.Wmax T x z :=
    hmax.2 (S.iso_comp (S.isoQS_sub h₁) (S.isoQS_sub h₂))
  -- 逆向き: x → z → y の操作と比べる
  have hzy := S.isoQS_rev h₂
  have le2 : S.Wmax T x z + -S.Wmax T y z ≤ S.Wmax T x y :=
    (S.isoQS_isGreatest h₁).2 (S.iso_comp (S.isoQS_sub (S.Wmax_mem hT (S.conn_trans hxy hyz)))
      (S.isoQS_sub hzy))
  linarith

/-- Helmholtz の自由エネルギー `F[T;x] = Wmax(T; x → x₀(T))`（(3.23)）。 -/
noncomputable def F (x₀ : ℝ → X) (T : ℝ) (x : X) : ℝ := S.Wmax T x (x₀ T)

/-- (3.27): 最大仕事は自由エネルギーの差。 -/
theorem Wmax_eq_F_sub (x₀ : ℝ → X) {T : ℝ} {x y : X} (hT : 0 < T) (hx : S.conn x (x₀ T))
    (hy : S.conn y (x₀ T)) : S.Wmax T x y = S.F x₀ T x - S.F x₀ T y := by
  unfold F
  rw [S.Wmax_add hT hx (S.conn_symm hy), S.Wmax_rev hT hy]
  ring

/-! ## 4章: 断熱操作とエネルギー -/

/-- 結果4.2（断熱操作の存在）: 移り合える組なら、どちらかの向きの断熱操作がある。 -/
theorem ad_exists_or {T T' : ℝ} {x y : X} (hT : 0 < T) (hT' : 0 < T') (hc : S.conn x y) :
    (S.ad T x T' y).Nonempty ∨ (S.ad T' y T x).Nonempty := by
  obtain ⟨T'', hT'', w, hw⟩ := S.adQS_exists hT hc
  rcases lt_trichotomy T'' T' with h | rfl | h
  · obtain ⟨w₂, hw₂, -⟩ := S.heat_up (S.conn_self' hc) hT'' h
    exact Or.inl ⟨_, S.ad_comp (S.adQS_sub hw) hw₂⟩
  · exact Or.inl ⟨w, S.adQS_sub hw⟩
  · obtain ⟨w₂, hw₂, -⟩ := S.heat_up (S.conn_self' hc) hT' h
    exact Or.inr ⟨_, S.ad_comp hw₂ (S.adQS_sub (S.adQS_rev hw))⟩

/-- 断熱仕事 `W_ad((T;x) → (T';y))`（4-2節）。 -/
noncomputable def Wad (T : ℝ) (x : X) (T' : ℝ) (y : X) : ℝ := sSup (S.ad T x T' y)

theorem Wad_eq {T T' : ℝ} {x y : X} {w : ℝ} (h : w ∈ S.ad T x T' y) : S.Wad T x T' y = w := by
  have : S.ad T x T' y = {w} := Set.eq_singleton_iff_unique_mem.2 ⟨h, fun w' hw' => S.energy hw' h⟩
  rw [Wad, this, csSup_singleton]

open Classical in
/-- 内部エネルギー `U(T;x)`（(4.16), (4.17)）。基準状態は `(Tₛ;xₛ)`。 -/
noncomputable def U (Tₛ : ℝ) (xₛ : X) (T : ℝ) (x : X) : ℝ :=
  if (S.ad T x Tₛ xₛ).Nonempty then S.Wad T x Tₛ xₛ else -S.Wad Tₛ xₛ T x

theorem U_of_to {Tₛ T : ℝ} {xₛ x : X} {w : ℝ} (h : w ∈ S.ad T x Tₛ xₛ) : S.U Tₛ xₛ T x = w := by
  unfold U
  rw [if_pos ⟨w, h⟩, S.Wad_eq h]

theorem U_of_from {Tₛ T : ℝ} {xₛ x : X} {w : ℝ} (h : w ∈ S.ad Tₛ xₛ T x) :
    S.U Tₛ xₛ T x = -w := by
  unfold U
  split_ifs with hne
  · obtain ⟨w', hw'⟩ := hne
    rw [S.Wad_eq hw']
    have hT := (S.ad_pos h).2
    have := S.energy (S.ad_comp hw' h) (S.ad_refl hT (S.conn_self' (S.ad_conn h)))
    linarith
  · rw [S.Wad_eq h]

/-- (4.20) エネルギー保存則: 断熱仕事はエネルギーの差。
基準状態と操作で移り合える状態どうしについて成り立つ。 -/
theorem Wad_eq_U_sub {Tₛ : ℝ} {xₛ : X} (hTₛ : 0 < Tₛ)
    {T T' : ℝ} {x y : X} (hx : S.conn x xₛ) (hy : S.conn y xₛ) {w : ℝ} (h : w ∈ S.ad T x T' y) :
    w = S.U Tₛ xₛ T x - S.U Tₛ xₛ T' y := by
  obtain ⟨hT, hT'⟩ := S.ad_pos h
  rcases S.ad_exists_or hT hTₛ hx with ⟨u, hu⟩ | ⟨u, hu⟩ <;>
  rcases S.ad_exists_or hT' hTₛ hy with ⟨v, hv⟩ | ⟨v, hv⟩
  · rw [S.U_of_to hu, S.U_of_to hv]
    have := S.energy (S.ad_comp h hv) hu; linarith
  · rw [S.U_of_to hu, S.U_of_from hv]
    have := S.energy (S.ad_comp hu hv) h; linarith
  · rw [S.U_of_from hu, S.U_of_to hv]
    have := S.energy (S.ad_comp (S.ad_comp hu h) hv) (S.ad_refl hTₛ (S.conn_self' hx)); linarith
  · rw [S.U_of_from hu, S.U_of_from hv]
    have := S.energy (S.ad_comp hu h) hv; linarith

/-- 結果4.4: エネルギーは温度の増加関数。 -/
theorem U_strictMono {Tₛ : ℝ} {xₛ : X} (hTₛ : 0 < Tₛ) {T T' : ℝ} {x : X}
    (hx : S.conn x xₛ) (hT : 0 < T) (hlt : T < T') : S.U Tₛ xₛ T x < S.U Tₛ xₛ T' x := by
  obtain ⟨w, hw, hneg⟩ := S.heat_up (S.conn_self hx) hT hlt
  have := S.Wad_eq_U_sub hTₛ hx hx hw
  linarith

/-! ## 6-2節: Planck の原理 -/

/-- 結果6.4（Planck の原理）: 示量変数を変えずに温度を下げる断熱操作は無い。
つまり温度を上げる断熱操作は不可逆。 -/
theorem planck {T T' : ℝ} {x : X} (hx : S.conn x x) (hT : 0 < T) (hlt : T < T') :
    S.ad T' x T x = ∅ := by
  by_contra hne
  obtain ⟨w, hw⟩ := Set.ne_empty_iff_nonempty.1 hne
  have h₁ := S.kelvin (S.iso_of_ad hw)
  have h₂ := S.Wad_eq_U_sub hT hx hx hw
  have h₃ := S.U_strictMono hT hx hT hlt
  linarith

/-- 結果6.4 の言い換え: `X` を変えない断熱操作 `(T;x) → (T';x)` があれば `T ≤ T'`。 -/
theorem le_of_ad_same {T T' : ℝ} {x : X} {w : ℝ} (h : w ∈ S.ad T x T' x) : T ≤ T' := by
  by_contra hlt
  have := S.planck (S.conn_self (S.ad_conn h)) (S.ad_pos h).2 (not_le.1 hlt)
  rw [this] at h
  exact h

end System

end Tasaki
