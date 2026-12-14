import TasakiThermo.Book.Single
import Mathlib.Algebra.Module.Defs
import Mathlib.Tactic.LinearCombination

/-!
# 5章: 最大吸熱量と Carnot の定理（5-4節の論法）

二つの系を組み合わせた状態を、実ベクトル空間 `V` の和 `x + α • y` で表す
（2-3節の複合系、3-5節・4-2節の示量性）。

ここでは 5-4節の証明の骨組みを Lean で書く。二つの系を連動させたサイクル (5.30) が
温度 `T'` の等温準静サイクルになることに Kelvin の原理（結果3.2）を当てはめ、
最大吸熱量の比が系によらないこと (5.32) を導く。
その途中で使う「等温準静操作でありかつ断熱準静操作でもある操作 (5.26)」の存在は、
本文の議論には飛躍があると本人が脚注14 に書き、付録A で補っている。
ここでは (5.26) を定理の仮定に置き、その存在は付録A の段で別に導く。
-/

namespace Tasaki

/-- 系を組み合わせ、定数倍してよい熱力学の体系。 -/
structure Composite (V : Type*) [AddCommGroup V] [Module ℝ V] extends System V where
  /-- 別々の容器で二つの等温準静操作を同時に行なえば、複合系の等温準静操作になる（(5.27) など） -/
  isoQS_add : ∀ {T x x' y y' w₁ w₂}, w₁ ∈ isoQS T x x' → w₂ ∈ isoQS T y y' →
    w₁ + w₂ ∈ isoQS T (x + y) (x' + y')
  /-- 系を `λ` 倍すれば、等温準静操作の仕事も `λ` 倍（(3.20) の示量性） -/
  isoQS_smul : ∀ {T x y w} {c : ℝ}, 0 < c → w ∈ isoQS T x y → c * w ∈ isoQS T (c • x) (c • y)
  /-- 到達温度が同じ二つの断熱準静操作は、同時に行なえば複合系の断熱準静操作になる（(5.28), (5.29)） -/
  adQS_add : ∀ {T x T' x' y y' w₁ w₂}, w₁ ∈ adQS T x T' x' → w₂ ∈ adQS T y T' y' →
    w₁ + w₂ ∈ adQS T (x + y) T' (x' + y')
  /-- 系を `λ` 倍すれば、断熱準静操作の仕事も `λ` 倍で、到達温度は同じ（(4.14) の示量性） -/
  adQS_smul : ∀ {T x T' y w} {c : ℝ}, 0 < c → w ∈ adQS T x T' y →
    c * w ∈ adQS T (c • x) T' (c • y)
  /-- 断熱操作も同時に行なえる（(4.13) 断熱仕事の相加性） -/
  ad_add : ∀ {T x T' x' y y' w₁ w₂}, w₁ ∈ ad T x T' x' → w₂ ∈ ad T y T' y' →
    w₁ + w₂ ∈ ad T (x + y) T' (x' + y')
  /-- (4.14) 断熱仕事の示量性 -/
  ad_smul : ∀ {T x T' y w} {c : ℝ}, 0 < c → w ∈ ad T x T' y → c * w ∈ ad T (c • x) T' (c • y)
  conn_add : ∀ {x x' y y'}, conn x x' → conn y y' → conn (x + y) (x' + y')
  conn_smul : ∀ {x y} {c : ℝ}, 0 < c → conn x y → conn (c • x) (c • y)

namespace System

variable {X : Type*} (S : System X)

/-- 最大吸熱量 `Qmax(T; x → y) = Wmax(T; x → y) + U(T;y) − U(T;x)`（(5.6)）。
`U` の基準状態は `(Tₛ;xₛ)`。差だけが効くので、基準の選び方によらない。 -/
noncomputable def Qmax (Tₛ : ℝ) (xₛ : X) (T : ℝ) (x y : X) : ℝ :=
  S.Wmax T x y + S.U Tₛ xₛ T y - S.U Tₛ xₛ T x

/-- 図5.1 の四つの状態と、それらを結ぶ準静操作の組。
`(T;x₀) → (T;x₁)` と `(T';x₀') → (T';x₁')` が等温準静操作、
`(T;x₀) → (T';x₀')` と `(T;x₁) → (T';x₁')` が断熱準静操作。 -/
structure CarnotData (T T' : ℝ) (x₀ x₁ x₀' x₁' : X) where
  a : ℝ
  a' : ℝ
  d : ℝ
  b : ℝ
  ha : a ∈ S.isoQS T x₀ x₁
  ha' : a' ∈ S.isoQS T' x₀' x₁'
  hd : d ∈ S.adQS T x₀ T' x₀'
  hb : b ∈ S.adQS T x₁ T' x₁'

/-- 最大吸熱量の温度による変化を、四つの操作の仕事で表す。 -/
theorem CarnotData.Qmax_sub {T T' : ℝ} {x₀ x₁ x₀' x₁' : X} (D : S.CarnotData T T' x₀ x₁ x₀' x₁')
    {Tₛ : ℝ} {xₛ : X} (hTₛ : 0 < Tₛ) (h₀ : S.conn x₀ xₛ) (h₁ : S.conn x₁ xₛ)
    (h₀' : S.conn x₀' xₛ) (h₁' : S.conn x₁' xₛ) :
    S.Qmax Tₛ xₛ T' x₀' x₁' - S.Qmax Tₛ xₛ T x₀ x₁ = D.a' - D.a - D.b + D.d := by
  unfold Qmax
  rw [S.Wmax_eq D.ha, S.Wmax_eq D.ha']
  have hd := S.Wad_eq_U_sub hTₛ h₀ h₀' (S.adQS_sub D.hd)
  have hb := S.Wad_eq_U_sub hTₛ h₁ h₁' (S.adQS_sub D.hb)
  linarith

end System

namespace Composite

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (S : Composite V)

/-- 5-4節の論法: X 系の Carnot サイクルと α 倍した Y 系の逆 Carnot サイクルを連動させたサイクル (5.30) は
温度 `T'` の等温準静サイクルなので、仕事は 0（結果3.2）。そこから
`Qmax(T'; x₀' → x₁') − Qmax(T; x₀ → x₁) = α (Qmax(T'; y₀' → y₁') − Qmax(T; y₀ → y₁))` が出る。 -/
theorem carnot_balance {T T' α c : ℝ} {x₀ x₁ x₀' x₁' y₀ y₁ y₀' y₁' : V}
    (DX : S.CarnotData T T' x₀ x₁ x₀' x₁') (DY : S.CarnotData T T' y₀ y₁ y₀' y₁') (hα : 0 < α)
    (h526 : c ∈ S.isoQS T (x₁ + α • y₀) (x₀ + α • y₁))
    (h526' : c ∈ S.adQS T (x₁ + α • y₀) T (x₀ + α • y₁)) :
    DX.a' - DX.a - DX.b + DX.d = α * (DY.a' - DY.a - DY.b + DY.d) := by
  -- (5.26) の仕事は二つの等温準静操作の和
  have hc : c = -DX.a + α * DY.a :=
    S.isoQS_unique h526 (S.isoQS_add (S.isoQS_rev DX.ha) (S.isoQS_smul hα DY.ha))
  -- (5.27): (T';x₀',αy₁') → (T';x₁',αy₀')
  have h527 := S.isoQS_add DX.ha' (S.isoQS_smul hα (S.isoQS_rev DY.ha'))
  -- (5.28): (T';x₁',αy₀') → (T;x₁,αy₀)
  have h528 := S.adQS_add (S.adQS_rev DX.hb) (S.adQS_smul hα (S.adQS_rev DY.hd))
  -- (5.29): (T;x₀,αy₁) → (T';x₀',αy₁')
  have h529 := S.adQS_add DX.hd (S.adQS_smul hα DY.hb)
  -- サイクル (5.30) と、その逆回り
  have fwd := S.kelvin (S.iso_comp (S.isoQS_sub h527) (S.iso_of_ad
    (S.ad_comp (S.ad_comp (S.adQS_sub h528) (S.adQS_sub h526')) (S.adQS_sub h529))))
  have bwd := S.kelvin (S.iso_comp (S.iso_of_ad
    (S.ad_comp (S.ad_comp (S.adQS_sub (S.adQS_rev h529)) (S.adQS_sub (S.adQS_rev h526')))
      (S.adQS_sub (S.adQS_rev h528)))) (S.isoQS_sub (S.isoQS_rev h527)))
  have hcyc : DX.a' + α * -DY.a' + (-DX.b + α * -DY.d + c + (DX.d + α * DY.b)) = 0 := by
    linarith
  linear_combination hcyc - hc

/-- 結果5.2（Carnot の定理）の 5-4節の形 (5.32): (5.26) が存在すれば、
最大吸熱量の比 `Qmax(T'; x₀' → x₁') / Qmax(T; x₀ → x₁)` は X 系と Y 系で等しい。
`α` は (5.25) のとおり `Qmax(T; x₀ → x₁) / Qmax(T; y₀ → y₁)`。 -/
theorem carnot_ratio {T T' α c Tₛ : ℝ} {x₀ x₁ x₀' x₁' y₀ y₁ y₀' y₁' xₛ yₛ : V} (hTₛ : 0 < Tₛ)
    (DX : S.CarnotData T T' x₀ x₁ x₀' x₁') (DY : S.CarnotData T T' y₀ y₁ y₀' y₁')
    (hx₀ : S.conn x₀ xₛ) (hx₁ : S.conn x₁ xₛ) (hx₀' : S.conn x₀' xₛ) (hx₁' : S.conn x₁' xₛ)
    (hy₀ : S.conn y₀ yₛ) (hy₁ : S.conn y₁ yₛ) (hy₀' : S.conn y₀' yₛ) (hy₁' : S.conn y₁' yₛ)
    (hα : 0 < α) (h525 : S.Qmax Tₛ xₛ T x₀ x₁ = α * S.Qmax Tₛ yₛ T y₀ y₁)
    (h526 : c ∈ S.isoQS T (x₁ + α • y₀) (x₀ + α • y₁))
    (h526' : c ∈ S.adQS T (x₁ + α • y₀) T (x₀ + α • y₁)) :
    S.Qmax Tₛ xₛ T' x₀' x₁' = α * S.Qmax Tₛ yₛ T' y₀' y₁' := by
  have hb := S.carnot_balance DX DY hα h526 h526'
  have ex := System.CarnotData.Qmax_sub S.toSystem DX hTₛ hx₀ hx₁ hx₀' hx₁'
  have ey := System.CarnotData.Qmax_sub S.toSystem DY hTₛ hy₀ hy₁ hy₀' hy₁'
  linear_combination ex - α * ey + hb + h525

end Composite

end Tasaki
