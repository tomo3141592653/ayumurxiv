import TasakiThermo.Book.Carnot

/-!
# 5-1節: 最大吸熱量の和の規則・相加性・示量性

`Q T x y` は `(T;x)` 自身を `U` の基準にした最大吸熱量 `Qmax(T; x → y)`。
`U` の差は基準の選び方によらないので（`U_sub_indep`）、どの基準で測っても同じ値になる。
-/

namespace Tasaki

namespace System

variable {X : Type*} (S : System X)

/-- 断熱操作が片方の向きにあれば、`U` の差はその仕事で決まる。 -/
theorem U_sub_of_ad_or {Tₛ T : ℝ} {xₛ x y : X} (hTₛ : 0 < Tₛ) (hx : S.conn x xₛ)
    (hy : S.conn y xₛ) {w : ℝ} (h : w ∈ S.ad T x T y ∨ -w ∈ S.ad T y T x) :
    S.U Tₛ xₛ T y - S.U Tₛ xₛ T x = -w := by
  rcases h with h | h
  · have := S.Wad_eq_U_sub hTₛ hx hy h; linarith
  · have := S.Wad_eq_U_sub hTₛ hy hx h; linarith

/-- 同じ温度の移り合える二状態の間には、どちらかの向きの断熱操作がある（結果4.2）。 -/
theorem exists_ad_or {T : ℝ} {x y : X} (hT : 0 < T) (h : S.conn x y) :
    ∃ w, w ∈ S.ad T x T y ∨ -w ∈ S.ad T y T x := by
  rcases S.ad_exists_or hT hT h with ⟨w, hw⟩ | ⟨w, hw⟩
  · exact ⟨w, Or.inl hw⟩
  · exact ⟨-w, Or.inr (by simpa using hw)⟩

/-- `U` の差は基準状態の選び方によらない。 -/
theorem U_sub_indep {Tₛ Tₛ' T : ℝ} {xₛ xₛ' x y : X} (hTₛ : 0 < Tₛ) (hTₛ' : 0 < Tₛ') (hT : 0 < T)
    (hx : S.conn x xₛ) (hy : S.conn y xₛ) (hx' : S.conn x xₛ') (hy' : S.conn y xₛ') :
    S.U Tₛ xₛ T y - S.U Tₛ xₛ T x = S.U Tₛ' xₛ' T y - S.U Tₛ' xₛ' T x := by
  obtain ⟨w, hw⟩ := S.exists_ad_or hT (S.conn_trans hx (S.conn_symm hy))
  rw [S.U_sub_of_ad_or hTₛ hx hy hw, S.U_sub_of_ad_or hTₛ' hx' hy' hw]

theorem U_self {T : ℝ} {x : X} (hT : 0 < T) (hx : S.conn x x) : S.U T x T x = 0 := by
  have := S.U_of_to (S.ad_refl hT hx); simpa using this

/-- `(T;x)` を基準にした最大吸熱量 `Qmax(T; x → y)`。 -/
noncomputable def Q (T : ℝ) (x y : X) : ℝ := S.Qmax T x T x y

theorem Q_eq_Qmax {Tₛ T : ℝ} {xₛ x y : X} (hTₛ : 0 < Tₛ) (hT : 0 < T) (hx : S.conn x xₛ)
    (hy : S.conn y xₛ) : S.Q T x y = S.Qmax Tₛ xₛ T x y := by
  have := S.U_sub_indep hT hTₛ hT (S.conn_self hx) (S.conn_trans hy (S.conn_symm hx)) hx hy
  unfold Q Qmax
  linarith

/-- (5.8) 最大吸熱量の和の規則 -/
theorem Q_add {T : ℝ} {x y z : X} (hT : 0 < T) (hxy : S.conn x y) (hyz : S.conn y z) :
    S.Q T x z = S.Q T x y + S.Q T y z := by
  have hyx := S.conn_symm hxy
  have hzx := S.conn_symm (S.conn_trans hxy hyz)
  rw [S.Q_eq_Qmax hT hT hyx hzx (xₛ := x)]
  unfold Q Qmax
  rw [S.Wmax_add hT hxy hyz]
  ring

theorem Q_self {T : ℝ} {x : X} (hT : 0 < T) (hx : S.conn x x) : S.Q T x x = 0 := by
  have := S.Q_add hT hx hx; linarith

theorem Q_rev {T : ℝ} {x y : X} (hT : 0 < T) (h : S.conn x y) : S.Q T y x = -S.Q T x y := by
  have := S.Q_add hT h (S.conn_symm h); rw [S.Q_self hT (S.conn_self h)] at this; linarith

end System

namespace Composite

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (S : Composite V)

/-- `U` の差の相加性（(4.19) の差の形）。 -/
theorem U_sub_add {T : ℝ} {x x' y y' : V} (hT : 0 < T) (hx : S.conn x x') (hy : S.conn y y') :
    S.U T (x + y) T (x' + y') = S.U T x T x' + S.U T y T y' := by
  obtain ⟨w₁, h₁⟩ := S.exists_ad_or hT hx
  obtain ⟨w₂, h₂⟩ := S.exists_ad_or hT hy
  -- x の部分だけ動かす: (x+y) → (x'+y)
  have s₁ : w₁ ∈ S.ad T (x + y) T (x' + y) ∨ -w₁ ∈ S.ad T (x' + y) T (x + y) := by
    rcases h₁ with h | h
    · exact Or.inl (by simpa using S.ad_add h (S.ad_refl hT (S.conn_self hy)))
    · exact Or.inr (by simpa using S.ad_add h (S.ad_refl hT (S.conn_self hy)))
  -- y の部分だけ動かす: (x'+y) → (x'+y')
  have s₂ : w₂ ∈ S.ad T (x' + y) T (x' + y') ∨ -w₂ ∈ S.ad T (x' + y') T (x' + y) := by
    rcases h₂ with h | h
    · exact Or.inl (by simpa using S.ad_add (S.ad_refl hT (S.conn_self' hx)) h)
    · exact Or.inr (by simpa using S.ad_add (S.ad_refl hT (S.conn_self' hx)) h)
  have c₁ : S.conn (x' + y) (x + y) := S.conn_add (S.conn_symm hx) (S.conn_self hy)
  have c₂ : S.conn (x' + y') (x + y) := S.conn_add (S.conn_symm hx) (S.conn_symm hy)
  have e₁ := S.U_sub_of_ad_or hT (S.conn_self' c₁) c₁ s₁
  have e₂ := S.U_sub_of_ad_or hT c₁ c₂ s₂
  have ex := S.U_sub_of_ad_or hT (S.conn_self hx) (S.conn_symm hx) h₁
  have ey := S.U_sub_of_ad_or hT (S.conn_self hy) (S.conn_symm hy) h₂
  rw [S.U_self hT (S.conn_self' c₁)] at e₁
  rw [S.U_self hT (S.conn_self hx)] at ex
  rw [S.U_self hT (S.conn_self hy)] at ey
  linarith

/-- `U` の差の示量性。 -/
theorem U_sub_smul {T c : ℝ} {x x' : V} (hT : 0 < T) (hc : 0 < c) (hx : S.conn x x') :
    S.U T (c • x) T (c • x') = c * S.U T x T x' := by
  obtain ⟨w, h⟩ := S.exists_ad_or hT hx
  have h' : c * w ∈ S.ad T (c • x) T (c • x') ∨ -(c * w) ∈ S.ad T (c • x') T (c • x) := by
    rcases h with h | h
    · exact Or.inl (S.ad_smul hc h)
    · exact Or.inr (by simpa using S.ad_smul hc h)
  have e := S.U_sub_of_ad_or hT (S.conn_self (S.conn_smul hc hx)) (S.conn_symm (S.conn_smul hc hx)) h'
  have ex := S.U_sub_of_ad_or hT (S.conn_self hx) (S.conn_symm hx) h
  rw [S.U_self hT (S.conn_self (S.conn_smul hc hx))] at e
  rw [S.U_self hT (S.conn_self hx)] at ex
  rw [show S.U T x T x' = -w by linarith]
  linarith

/-- (3.19) 最大仕事の相加性 -/
theorem Wmax_add_comp {T : ℝ} {x x' y y' : V} (hT : 0 < T) (hx : S.conn x x') (hy : S.conn y y') :
    S.Wmax T (x + y) (x' + y') = S.Wmax T x x' + S.Wmax T y y' :=
  S.Wmax_eq (S.isoQS_add (S.Wmax_mem hT hx) (S.Wmax_mem hT hy))

/-- (3.20) 最大仕事の示量性 -/
theorem Wmax_smul {T c : ℝ} {x x' : V} (hT : 0 < T) (hc : 0 < c) (hx : S.conn x x') :
    S.Wmax T (c • x) (c • x') = c * S.Wmax T x x' :=
  S.Wmax_eq (S.isoQS_smul hc (S.Wmax_mem hT hx))

/-- (5.10) 最大吸熱量の相加性 -/
theorem Q_add_comp {T : ℝ} {x x' y y' : V} (hT : 0 < T) (hx : S.conn x x') (hy : S.conn y y') :
    S.Q T (x + y) (x' + y') = S.Q T x x' + S.Q T y y' := by
  unfold System.Q System.Qmax
  rw [S.Wmax_add_comp hT hx hy, S.U_sub_add hT hx hy, S.U_self hT (S.conn_self (S.conn_add hx hy)),
    S.U_self hT (S.conn_self hx), S.U_self hT (S.conn_self hy)]
  ring

/-- (5.11) 最大吸熱量の示量性 -/
theorem Q_smul {T c : ℝ} {x x' : V} (hT : 0 < T) (hc : 0 < c) (hx : S.conn x x') :
    S.Q T (c • x) (c • x') = c * S.Q T x x' := by
  unfold System.Q System.Qmax
  rw [S.Wmax_smul hT hc hx, S.U_sub_smul hT hc hx, S.U_self hT (S.conn_self (S.conn_smul hc hx)),
    S.U_self hT (S.conn_self hx)]
  ring

end Composite

end Tasaki
