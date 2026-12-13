import TasakiThermo.Book.LiebYngvason

/-!
# 前提一式を満たすモデル（無矛盾性）

`Book/` の前提一式（`Thermo`、`Substance`、一意性の基準点）を同時に満たす例を作る。
これで、そこから導いた定理が空虚に真になっていないことが分かる。

状態は `(a, n) ∈ ℝ²`、物理的な状態は `n > 0`（`n` は物質量）。
`S(T;x) = a + n log T`、`U(T;x) = nT`、`F = U − TS` はどれも状態について線形。
等温操作は仕事が `ΔF` 以下の操作、断熱操作は `S` を減らさず仕事が `ΔU` に等しい操作とする。
「断熱操作のあと環境に接触させれば等温操作」だけが非自明で、`log u ≤ u − 1` に帰着する。
-/

namespace Tasaki

namespace Model

open Set Real

noncomputable def Sm (T : ℝ) (x : ℝ × ℝ) : ℝ := x.1 + x.2 * log T
def Um (T : ℝ) (x : ℝ × ℝ) : ℝ := x.2 * T
noncomputable def Fm (T : ℝ) (x : ℝ × ℝ) : ℝ := Um T x - T * Sm T x
def cn (x y : ℝ × ℝ) : Prop := 0 < x.2 ∧ x.2 = y.2

theorem cn_symm {x y : ℝ × ℝ} (h : cn x y) : cn y x := ⟨h.2 ▸ h.1, h.2.symm⟩

theorem cn_trans {x y z : ℝ × ℝ} (h : cn x y) (h' : cn y z) : cn x z := ⟨h.1, h.2.trans h'.2⟩

/-- 断熱操作のあと環境に接触させる操作の仕事は、最大仕事を超えない。 -/
theorem iso_of_ad_ineq {T T' : ℝ} {x y : ℝ × ℝ} (hc : cn x y) (hT : 0 < T) (hT' : 0 < T')
    (hS : Sm T x ≤ Sm T' y) : Um T x - Um T' y ≤ Fm T x - Fm T y := by
  obtain ⟨a, n⟩ := x
  obtain ⟨b, m⟩ := y
  obtain ⟨hn, rfl⟩ := hc
  simp only [Sm, Um, Fm] at hS ⊢
  have hl := Real.log_le_sub_one_of_pos (div_pos hT' hT)
  rw [log_div hT'.ne' hT.ne'] at hl
  have key : T * (log T' - log T) ≤ T' - T := by
    calc T * (log T' - log T) ≤ T * (T' / T - 1) := mul_le_mul_of_nonneg_left hl hT.le
      _ = T' - T := by field_simp
  have k1 := mul_le_mul_of_nonneg_left key hn.le
  have k2 := mul_le_mul_of_nonneg_left hS hT.le
  nlinarith

/-- 一つの系としての要請。 -/
noncomputable def sys : System (ℝ × ℝ) where
  conn := cn
  conn_refl_of h := ⟨h.1, rfl⟩
  conn_symm h := cn_symm h
  conn_trans h h' := cn_trans h h'
  iso T x y := {w | cn x y ∧ 0 < T ∧ w ≤ Fm T x - Fm T y}
  isoQS T x y := {w | cn x y ∧ 0 < T ∧ w = Fm T x - Fm T y}
  isoQS_sub h := ⟨h.1, h.2.1, h.2.2.le⟩
  isoQS_exists hT hc := ⟨_, hc, hT, rfl⟩
  isoQS_rev h := ⟨cn_symm h.1, h.2.1, by rw [h.2.2]; ring⟩
  iso_comp h h' := ⟨cn_trans h.1 h'.1, h.2.1, by linarith [h.2.2, h'.2.2]⟩
  kelvin h := by linarith [h.2.2]
  ad T x T' y := {w | cn x y ∧ 0 < T ∧ 0 < T' ∧ Sm T x ≤ Sm T' y ∧ w = Um T x - Um T' y}
  adQS T x T' y := {w | cn x y ∧ 0 < T ∧ 0 < T' ∧ Sm T x = Sm T' y ∧ w = Um T x - Um T' y}
  adQS_sub h := ⟨h.1, h.2.1, h.2.2.1, h.2.2.2.1.le, h.2.2.2.2⟩
  adQS_exists := by
    intro T x y hT hc
    refine ⟨T * exp ((x.1 - y.1) / x.2), by positivity, _, hc, hT, by positivity, ?_, rfl⟩
    simp only [Sm]
    rw [log_mul hT.ne' (exp_pos _).ne', log_exp, ← hc.2]
    field_simp [hc.1.ne']
    ring
  adQS_rev h := ⟨cn_symm h.1, h.2.2.1, h.2.1, h.2.2.2.1.symm, by rw [h.2.2.2.2]; ring⟩
  ad_comp h h' := ⟨cn_trans h.1 h'.1, h.2.1, h'.2.2.1, h.2.2.2.1.trans h'.2.2.2.1,
    by rw [h.2.2.2.2, h'.2.2.2.2]; ring⟩
  ad_refl hT hx := ⟨hx, hT, hT, le_rfl, by ring⟩
  ad_pos h := ⟨h.2.1, h.2.2.1⟩
  ad_conn h := h.1
  energy h h' := h.2.2.2.2.trans h'.2.2.2.2.symm
  heat_up := by
    intro T T' x hx hT hlt
    refine ⟨Um T x - Um T' x, ⟨hx, hT, hT.trans hlt, ?_, rfl⟩, ?_⟩
    · simp only [Sm]
      have := log_le_log hT hlt.le
      nlinarith [hx.1]
    · simp only [Um]; nlinarith [hx.1]
  iso_of_ad h := by
    refine ⟨h.1, h.2.1, ?_⟩
    rw [h.2.2.2.2]
    exact iso_of_ad_ineq h.1 h.2.1 h.2.2.1 h.2.2.2.1

theorem Sm_add (T : ℝ) (x y : ℝ × ℝ) : Sm T (x + y) = Sm T x + Sm T y := by
  simp only [Sm, Prod.fst_add, Prod.snd_add]; ring
theorem Um_add (T : ℝ) (x y : ℝ × ℝ) : Um T (x + y) = Um T x + Um T y := by
  simp only [Um, Prod.snd_add]; ring
theorem Fm_add (T : ℝ) (x y : ℝ × ℝ) : Fm T (x + y) = Fm T x + Fm T y := by
  simp only [Fm, Sm_add, Um_add]; ring
theorem Sm_smul (T c : ℝ) (x : ℝ × ℝ) : Sm T (c • x) = c * Sm T x := by
  simp only [Sm, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
theorem Um_smul (T c : ℝ) (x : ℝ × ℝ) : Um T (c • x) = c * Um T x := by
  simp only [Um, Prod.smul_snd, smul_eq_mul]; ring
theorem Fm_smul (T c : ℝ) (x : ℝ × ℝ) : Fm T (c • x) = c * Fm T x := by
  simp only [Fm, Sm_smul, Um_smul]; ring

theorem cn_add {x x' y y' : ℝ × ℝ} (h : cn x x') (h' : cn y y') : cn (x + y) (x' + y') :=
  ⟨by simp only [Prod.snd_add]; linarith [h.1, h'.1], by simp only [Prod.snd_add, h.2, h'.2]⟩

theorem cn_smul {x y : ℝ × ℝ} {c : ℝ} (hc : 0 < c) (h : cn x y) : cn (c • x) (c • y) :=
  ⟨by simp only [Prod.smul_snd, smul_eq_mul]; exact mul_pos hc h.1,
    by simp only [Prod.smul_snd, h.2]⟩

/-- 系を組み合わせ、定数倍してよい体系としての要請。 -/
noncomputable def comp : Composite (ℝ × ℝ) where
  toSystem := sys
  isoQS_add h h' := ⟨cn_add h.1 h'.1, h.2.1, by rw [Fm_add, Fm_add, h.2.2, h'.2.2]; ring⟩
  isoQS_smul hc h := ⟨cn_smul hc h.1, h.2.1, by rw [Fm_smul, Fm_smul, h.2.2]; ring⟩
  adQS_add h h' := ⟨cn_add h.1 h'.1, h.2.1, h.2.2.1, by rw [Sm_add, Sm_add, h.2.2.2.1, h'.2.2.2.1],
    by rw [Um_add, Um_add, h.2.2.2.2, h'.2.2.2.2]; ring⟩
  adQS_smul hc h := ⟨cn_smul hc h.1, h.2.1, h.2.2.1, by rw [Sm_smul, Sm_smul, h.2.2.2.1],
    by rw [Um_smul, Um_smul, h.2.2.2.2]; ring⟩
  ad_add h h' := ⟨cn_add h.1 h'.1, h.2.1, h.2.2.1,
    by rw [Sm_add, Sm_add]; linarith [h.2.2.2.1, h'.2.2.2.1],
    by rw [Um_add, Um_add, h.2.2.2.2, h'.2.2.2.2]; ring⟩
  ad_smul hc h := ⟨cn_smul hc h.1, h.2.1, h.2.2.1,
    by rw [Sm_smul, Sm_smul]; exact mul_le_mul_of_nonneg_left h.2.2.2.1 hc.le,
    by rw [Um_smul, Um_smul, h.2.2.2.2]; ring⟩
  conn_add h h' := cn_add h h'
  conn_smul hc h := cn_smul hc h

/-- モデルでは最大吸熱量は `T ΔS`。 -/
theorem Q_eq {T : ℝ} {x y : ℝ × ℝ} (hT : 0 < T) (hc : cn x y) :
    comp.Q T x y = T * (Sm T y - Sm T x) := by
  have hW : comp.Wmax T x y = Fm T x - Fm T y := comp.Wmax_eq (T := T) ⟨hc, hT, rfl⟩
  have hU0 : comp.U T x T x = 0 := comp.U_self hT (comp.conn_self (x := x) (y := y) hc)
  have hUy : comp.U T x T y - comp.U T x T x = -(Um T x - Um T y) := by
    rcases le_total (Sm T x) (Sm T y) with h | h
    · exact comp.U_sub_of_ad_or hT (comp.conn_self (x := x) (y := y) hc)
        (comp.conn_symm (x := x) (y := y) hc) (Or.inl ⟨hc, hT, hT, h, rfl⟩)
    · exact comp.U_sub_of_ad_or hT (comp.conn_self (x := x) (y := y) hc)
        (comp.conn_symm (x := x) (y := y) hc) (Or.inr ⟨cn_symm hc, hT, hT, h, by ring⟩)
  unfold System.Q System.Qmax
  rw [hW]
  have : Um T x = Um T y := by simp only [Um, hc.2]
  simp only [Fm] at *
  linarith

theorem zeroHeat : comp.ZeroHeatPostulate := by
  intro T γ hT _ hconn hQ
  have i1 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  have hc : cn (γ 0) (γ 1) := cn_symm (hconn 1 i1)
  have h1 := hQ 1 i1
  rw [Q_eq hT hc] at h1
  have hS : Sm T (γ 0) = Sm T (γ 1) := by
    rcases mul_eq_zero.1 h1 with h | h
    · exact absurd h hT.ne'
    · linarith
  refine ⟨Fm T (γ 0) - Fm T (γ 1), ⟨hc, hT, rfl⟩, hc, hT, hT, hS, ?_⟩
  simp only [Fm, hS]; ring

theorem path : comp.PathPostulate := by
  intro T x y hT hc
  have hc' : cn x y := hc
  refine ⟨fun t => x + t • (y - x), ?_, by simp, by simp, ?_, ?_⟩
  · exact (continuous_const.add (continuous_id.smul continuous_const)).continuousOn
  · intro t _
    have e : (x + t • (y - x)).2 = x.2 := by
      simp only [Prod.snd_add, Prod.smul_snd, Prod.snd_sub, smul_eq_mul, hc'.2]; ring
    exact (⟨by rw [e]; exact hc'.1, e⟩ : cn _ _)
  · have e : ∀ t ∈ Icc (0 : ℝ) 1, comp.Q T x (x + t • (y - x)) =
        T * (t * (y.1 - x.1)) := by
      intro t _
      have hcx : cn x (x + t • (y - x)) := ⟨hc'.1, by
        simp only [Prod.snd_add, Prod.smul_snd, Prod.snd_sub, smul_eq_mul, hc'.2]; ring⟩
      rw [Q_eq hT hcx]
      simp only [Sm, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, Prod.fst_sub,
        Prod.snd_sub, smul_eq_mul, hc'.2]
      ring
    exact ContinuousOn.congr (by fun_prop) e

/-- 理想気体 `g v = (log v, 1)`（`nR = 1`, `c = 1`）。 -/
noncomputable def gas : comp.IdealGas where
  g v := (log v, 1)
  nR := 1
  c := 1
  hnR := one_pos
  cont := (continuousOn_log.mono (fun v hv => ne_of_gt (mem_Ioi.1 hv))).prodMk continuousOn_const
  conn _ _ := (⟨one_pos, rfl⟩ : cn _ _)
  heat := by
    intro T v₀ v₁ hT h₀ h₁
    rw [Q_eq hT (show cn (log v₀, 1) (log v₁, 1) from ⟨one_pos, rfl⟩)]
    simp only [Sm]
    rw [log_div h₁.ne' h₀.ne']; ring
  poisson := by
    intro T T' v hT hT' hv
    refine ⟨_, (⟨one_pos, rfl⟩ : cn _ _), hT, hT', ?_, rfl⟩
    simp only [Sm, rpow_one]
    rw [log_mul hv.ne' (div_pos hT hT').ne', log_div hT.ne' hT'.ne']; ring

/-- 前提一式を満たすモデル。 -/
noncomputable def thermo : Thermo (ℝ × ℝ) where
  S := comp
  hZ := zeroHeat
  hP := path
  G := gas
  reach := by
    intro T T' x hx hT hT'
    refine ⟨(x.1 + x.2 * log T - x.2 * log T', x.2), _, (⟨hx.1, rfl⟩ : cn _ _), hT, hT', ?_, rfl⟩
    simp only [Sm]; ring
  Tr := 1
  hTr := one_pos

/-- 一種類の物質としてのモデル。 -/
noncomputable def substance : thermo.Substance where
  C := {x | 0 < x.2}
  N := LinearMap.snd ℝ ℝ ℝ
  C_add hx hy := by simp only [mem_setOf_eq, Prod.snd_add] at *; linarith
  C_smul ht hx := by simp only [mem_setOf_eq, Prod.smul_snd, smul_eq_mul] at *; exact mul_pos ht hx
  N_pos hx := hx
  conn_iff hx _ := ⟨fun h => h.2, fun h => (⟨hx, h⟩ : cn _ _)⟩
  ad_mem _ h := by
    have hc : cn _ _ := h.1
    exact (hc.2 ▸ hc.1 :)
  r := (0, 1)
  hr := show (0 : ℝ) < ((0, 1) : ℝ × ℝ).2 by norm_num
  s₀ := 0

/-- 一意性の定理が使う不可逆な基準の組も、このモデルにある。 -/
theorem isRef : (substance.lySpace one_pos).IsRef ((0, 1) : ℝ × ℝ) (1, 1) where
  ha := show (0 : ℝ) < ((0, 1) : ℝ × ℝ).2 by norm_num
  hb := show (0 : ℝ) < ((1, 1) : ℝ × ℝ).2 by norm_num
  hab := ⟨show (0 : ℝ) < ((0, 1) : ℝ × ℝ).2 by norm_num,
    show (0 : ℝ) < ((1, 1) : ℝ × ℝ).2 by norm_num, _, (⟨one_pos, rfl⟩ : cn _ _), one_pos, one_pos,
    by simp only [Sm]; norm_num, rfl⟩
  hba := by
    rintro ⟨-, -, w, -, -, -, h, -⟩
    simp only [Sm] at h; norm_num at h

end Model

end Tasaki
