import TasakiThermo.Book.Entropy
import TasakiThermo.Unique

/-!
# 6-6節・付録B: 複合系のエントロピーと Lieb–Yngvason の公理

基準点と基準エントロピーを物質量に比例させると（6-1節の脚注2）、エントロピーは
相加的 (6.11) かつ示量的 (6.10) になる。

ここから、温度 `T` を固定した断熱到達関係 `(T;x) → (T;y)` が、第一論文の出発点にした
Lieb–Yngvason の公理 A1–A4, A6 と比較仮説を満たすことを示す。A1–A4 と比較仮説は
操作の合成と組み合わせと結果4.2 から直接出る。安定性 A6 だけはエントロピーを使う。
さらに第一論文の一意性定理（付録B 結果B.1 に対応）がそのまま使える。
-/

namespace Tasaki

open Set Filter Topology

variable {V : Type*} [AddCommGroup V] [Module ℝ V] [TopologicalSpace V] [ContinuousAdd V]
  [ContinuousSMul ℝ V]

namespace Thermo

variable (M : Thermo V) {xr : V} {Sr : ℝ}

/-- 基準状態のエントロピーは基準エントロピー（(6.8)）。 -/
theorem ent_ref (hxr : M.S.conn xr xr) : M.ent xr Sr M.Tr xr = Sr := by
  obtain ⟨w, hw⟩ := M.down_spec hxr M.hTr
  have hc := M.S.ad_conn (M.S.adQS_sub hw)
  have z := M.S.Q_eq_zero_of_ad_rev M.hTr hc (M.S.adQS_sub hw) (M.S.adQS_sub (M.S.adQS_rev hw))
  unfold ent; rw [z]; simp

/-- 基準温度への断熱準静操作の行き先なら、どれを使っても同じエントロピー。 -/
theorem ent_via {T : ℝ} {x d : V} {w : ℝ} (hx : M.S.conn x xr) (h : w ∈ M.S.adQS T x M.Tr d) :
    M.ent xr Sr T x = Sr + M.S.Q M.Tr xr d / M.Tr := by
  have hd : M.S.conn d xr := M.S.conn_trans (M.S.conn_symm (M.S.ad_conn (M.S.adQS_sub h))) hx
  rw [M.ent_eq_of_adQS hx h]
  have q := M.Q_eq (Sr := Sr) M.hTr (M.S.conn_self' hd) hd
  rw [M.ent_ref (M.S.conn_self' hd)] at q
  rw [q]; field_simp [M.hTr.ne']; ring

/-- 一種類の物質: 状態の錐 `C`、物質量 `N`。移り合えることと物質量が等しいことが同値。
`r` と `s₀` は物質量 `N r` あたりの基準点と基準エントロピー。 -/
structure Substance (M : Thermo V) where
  C : Set V
  N : V →ₗ[ℝ] ℝ
  C_add : ∀ {x y}, x ∈ C → y ∈ C → x + y ∈ C
  C_smul : ∀ {t : ℝ} {x}, 0 < t → x ∈ C → t • x ∈ C
  N_pos : ∀ {x}, x ∈ C → 0 < N x
  conn_iff : ∀ {x y}, x ∈ C → y ∈ C → (M.S.conn x y ↔ N x = N y)
  ad_mem : ∀ {T T' x y w}, x ∈ C → w ∈ M.S.ad T x T' y → y ∈ C
  r : V
  hr : r ∈ C
  s₀ : ℝ

namespace Substance

variable {M} (P : M.Substance)

/-- 物質量 `N x` の状態に使う基準の倍率。 -/
noncomputable def lam (x : V) : ℝ := P.N x / P.N P.r

/-- 物質量に比例させた基準で測ったエントロピー `S(T;x)`。 -/
noncomputable def ent (T : ℝ) (x : V) : ℝ := M.ent (P.lam x • P.r) (P.lam x * P.s₀) T x

theorem lam_pos {x : V} (hx : x ∈ P.C) : 0 < P.lam x := div_pos (P.N_pos hx) (P.N_pos P.hr)

theorem ref_mem {x : V} (hx : x ∈ P.C) : P.lam x • P.r ∈ P.C := P.C_smul (P.lam_pos hx) P.hr

theorem N_ref (x : V) : P.N (P.lam x • P.r) = P.N x := by
  rw [map_smul, smul_eq_mul, lam, div_mul_cancel₀ _ (P.N_pos P.hr).ne']

theorem conn_ref {x : V} (hx : x ∈ P.C) : M.S.conn x (P.lam x • P.r) :=
  (P.conn_iff hx (P.ref_mem hx)).2 (P.N_ref x).symm

/-- 断熱操作の行き先と出発点は物質量が等しい。 -/
theorem N_of_ad {T T' : ℝ} {x y : V} {w : ℝ} (hx : x ∈ P.C) (h : w ∈ M.S.ad T x T' y) :
    P.N x = P.N y :=
  (P.conn_iff hx (P.ad_mem hx h)).1 (M.S.ad_conn h)

/-- 行き先 `d` と、物質量の等しい基準は移り合える。 -/
theorem conn_down {T : ℝ} {x d : V} {w : ℝ} (hx : x ∈ P.C) (h : w ∈ M.S.adQS T x M.Tr d) :
    M.S.conn (P.lam x • P.r) d :=
  (P.conn_iff (P.ref_mem hx) (P.ad_mem hx (M.S.adQS_sub h))).2
    ((P.N_ref x).trans (P.N_of_ad hx (M.S.adQS_sub h)))

theorem ent_via {T : ℝ} {x d : V} {w : ℝ} (hx : x ∈ P.C) (h : w ∈ M.S.adQS T x M.Tr d) :
    P.ent T x = P.lam x * P.s₀ + M.S.Q M.Tr (P.lam x • P.r) d / M.Tr :=
  M.ent_via (P.conn_ref hx) h

/-- (6.11) エントロピーの相加性。 -/
theorem ent_add {T : ℝ} (hT : 0 < T) {x y : V} (hx : x ∈ P.C) (hy : y ∈ P.C) :
    P.ent T (x + y) = P.ent T x + P.ent T y := by
  obtain ⟨dx, u, hu⟩ := M.reach ((P.conn_iff hx hx).2 rfl) hT M.hTr
  obtain ⟨dy, v, hv⟩ := M.reach ((P.conn_iff hy hy).2 rfl) hT M.hTr
  have huv := M.S.adQS_add hu hv
  have hl : P.lam (x + y) = P.lam x + P.lam y := by simp only [lam, map_add, add_div]
  rw [P.ent_via (P.C_add hx hy) huv, P.ent_via hx hu, P.ent_via hy hv, hl, add_smul,
    M.S.Q_add_comp M.hTr (P.conn_down hx hu) (P.conn_down hy hv)]
  ring

/-- (6.10) エントロピーの示量性。 -/
theorem ent_smul {T c : ℝ} (hT : 0 < T) (hc : 0 < c) {x : V} (hx : x ∈ P.C) :
    P.ent T (c • x) = c * P.ent T x := by
  obtain ⟨dx, u, hu⟩ := M.reach ((P.conn_iff hx hx).2 rfl) hT M.hTr
  have hcu := M.S.adQS_smul hc hu
  have hl : P.lam (c • x) = c * P.lam x := by simp only [lam, map_smul, smul_eq_mul, mul_div_assoc]
  rw [P.ent_via (P.C_smul hc hx) hcu, P.ent_via hx hu, hl, mul_smul,
    M.S.Q_smul M.hTr hc (P.conn_down hx hu)]
  ring

/-- エントロピー原理（結果6.5）を同じ温度・同じ物質量の状態について。 -/
theorem ad_iff {T : ℝ} (hT : 0 < T) {x y : V} (hx : x ∈ P.C) (hy : y ∈ P.C)
    (hN : P.N x = P.N y) : (M.S.ad T x T y).Nonempty ↔ P.ent T x ≤ P.ent T y := by
  have hl : P.lam y = P.lam x := by simp only [lam, hN]
  unfold ent; rw [hl]
  exact M.entropy_principle hT hT (P.conn_ref hx) ((P.conn_iff hx hy).2 hN)

/-- 温度 `T` を固定した断熱到達関係は、Lieb–Yngvason の公理 A1–A4, A6 と比較仮説を満たす。 -/
noncomputable def lySpace {T : ℝ} (hT : 0 < T) : LYSpace V where
  C := P.C
  size := P.N
  rel x y := x ∈ P.C ∧ y ∈ P.C ∧ (M.S.ad T x T y).Nonempty
  C_add := P.C_add
  C_smul := P.C_smul
  size_pos := P.N_pos
  rel_mem h := ⟨h.1, h.2.1⟩
  rel_size h := P.N_of_ad h.1 h.2.2.some_mem
  rel_refl hx := ⟨hx, hx, 0, M.S.ad_refl hT ((P.conn_iff hx hx).2 rfl)⟩
  rel_trans h h' := ⟨h.1, h'.2.1, _, M.S.ad_comp h.2.2.some_mem h'.2.2.some_mem⟩
  rel_add h h' := ⟨P.C_add h.1 h'.1, P.C_add h.2.1 h'.2.1, _,
    M.S.ad_add h.2.2.some_mem h'.2.2.some_mem⟩
  rel_smul ht h := ⟨P.C_smul ht h.1, P.C_smul ht h.2.1, _, M.S.ad_smul ht h.2.2.some_mem⟩
  stability := by
    intro x y z₀ z₁ ε hx hy hz₀ hz₁ hε hlim h
    have mx : ∀ n, x + ε n • z₀ ∈ P.C := fun n => P.C_add hx (P.C_smul (hε n) hz₀)
    have my : ∀ n, y + ε n • z₁ ∈ P.C := fun n => P.C_add hy (P.C_smul (hε n) hz₁)
    have hN : ∀ n, P.N x - P.N y = ε n * (P.N z₁ - P.N z₀) := by
      intro n
      have := P.N_of_ad (mx n) (h n).2.2.some_mem
      simp only [map_add, map_smul, smul_eq_mul] at this
      linarith
    -- 物質量: 定数列が 0 に収束するので等しい
    have t0 : Tendsto (fun n => ε n * (P.N z₁ - P.N z₀)) atTop (𝓝 0) := by
      simpa using hlim.mul_const (P.N z₁ - P.N z₀)
    have hNe : P.N x = P.N y := by
      have t1 : Tendsto (fun _ : ℕ => P.N x - P.N y) atTop (𝓝 0) :=
        t0.congr (fun n => (hN n).symm)
      have := tendsto_nhds_unique tendsto_const_nhds t1
      linarith
    -- エントロピー: S(x) + ε S(z₀) ≤ S(y) + ε S(z₁)
    have hS : ∀ n, 0 ≤ P.ent T y - P.ent T x + ε n * (P.ent T z₁ - P.ent T z₀) := by
      intro n
      have hn := (P.ad_iff hT (mx n) (my n) (P.N_of_ad (mx n) (h n).2.2.some_mem)).1 (h n).2.2
      rw [P.ent_add hT hx (P.C_smul (hε n) hz₀), P.ent_add hT hy (P.C_smul (hε n) hz₁),
        P.ent_smul hT (hε n) hz₀, P.ent_smul hT (hε n) hz₁] at hn
      linarith
    have t2 : Tendsto (fun n => P.ent T y - P.ent T x + ε n * (P.ent T z₁ - P.ent T z₀)) atTop
        (𝓝 (P.ent T y - P.ent T x)) := by
      simpa using tendsto_const_nhds.add (hlim.mul_const (P.ent T z₁ - P.ent T z₀))
    have := ge_of_tendsto' t2 hS
    exact ⟨hx, hy, (P.ad_iff hT hx hy hNe).2 (by linarith)⟩
  comparison := by
    intro x y hx hy hN
    rcases M.S.ad_exists_or hT hT ((P.conn_iff hx hy).2 hN) with h | h
    · exact Or.inl ⟨hx, hy, h⟩
    · exact Or.inr ⟨hy, hx, h⟩

/-- 構成したエントロピーは、第一論文の意味でのエントロピー関数。 -/
theorem isEntropy {T : ℝ} (hT : 0 < T) : (P.lySpace hT).IsEntropy (P.ent T) where
  add x hx y hy := P.ent_add hT hx hy
  smul t ht x hx := P.ent_smul hT ht hx
  rel_iff x hx y hy := by
    constructor
    · intro h
      have hN := P.N_of_ad hx h.2.2.some_mem
      exact ⟨hN, (P.ad_iff hT hx hy hN).1 h.2.2⟩
    · rintro ⟨hN, hle⟩
      exact ⟨hx, hy, (P.ad_iff hT hx hy hN).2 hle⟩

/-- 付録B 結果B.1（エントロピーの一意性）: 相加的・示量的でエントロピー原理を満たす任意の関数は、
正の定数倍と物質量に比例する項を除いて、構成したエントロピーに一致する。
不可逆な断熱操作の組（第一論文の基準点）の存在を仮定する。 -/
theorem unique {T : ℝ} (hT : 0 < T) {S' : V → ℝ} (E' : (P.lySpace hT).IsEntropy S') {a b : V}
    (R : (P.lySpace hT).IsRef a b) :
    ∃ α β : ℝ, 0 < α ∧ ∀ x ∈ P.C, S' x = α * P.ent T x + β * P.N x :=
  (P.isEntropy hT).unique E' R

end Substance

end Thermo

end Tasaki
