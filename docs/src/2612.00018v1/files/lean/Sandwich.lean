/-
3つの端を持つ重みつきの網について
  L = 3つの最小カットの和の半分（2者ずつに分けて数えた量）
  E = 端を正三角形の角に置いたときの、辺の長さの重みつきの和の最小値
  T = 三方カット
を比べる。
  * `L_le_E`, `E_le_T`     : L ≤ E ≤ T
  * `E_le_two_div_sqrt_three_mul_L` : E ≤ (2/√3) L
  * `T_le_four_thirds_mul_L`        : T ≤ (4/3) L
  * `E_eq_L_iff_T_eq_L`    : E = L と T = L は同じ条件
-/
import TriwayMesh

open Finset MeasureTheory

namespace TriwayMesh

/-! ## 2つに分けるカットと L -/

open Classical in
/-- 頂点の集合 S とその外をまたぐ辺の重みの和。 -/
noncomputable def Net.cut2 (N : Net) (S : N.V → Prop) : ℝ :=
  ∑ e, N.w e * (if (S (N.src e) ↔ S (N.tgt e)) then 0 else 1)

/-- 端 a だけを含む集合 S のカットの費用の集合。 -/
def Net.cuts2 (N : Net) (a : Fin 3) : Set ℝ :=
  {c | ∃ S : N.V → Prop, S (N.t a) ∧ (∀ b, b ≠ a → ¬ S (N.t b)) ∧ N.cut2 S = c}

/-- 端 a をほかの2つから切り離す最小カット。 -/
noncomputable def Net.S (N : Net) (a : Fin 3) : ℝ := sInf (N.cuts2 a)

/-- 3つの最小カットの和の半分。 -/
noncomputable def Net.L (N : Net) : ℝ := (N.S 0 + N.S 1 + N.S 2) / 2

variable (N : Net)

/-! ## 最小値が実現すること -/

lemma finite_vals (P : (N.ι → Bool) → ℝ) (C : Set ℝ) (h : ∀ c ∈ C, ∃ b, P b = c) : C.Finite := by
  classical
  exact (Set.finite_range P).subset fun c hc => by obtain ⟨b, hb⟩ := h c hc; exact ⟨b, hb⟩

lemma cuts2_min (a : Fin 3) : IsLeast (N.cuts2 a) (N.S a) := by
  classical
  have hf : (N.cuts2 a).Finite := by
    apply finite_vals N (fun b => ∑ e, N.w e * (if b e then 0 else 1))
    rintro c ⟨S, -, -, rfl⟩
    exact ⟨fun e => decide (S (N.src e) ↔ S (N.tgt e)), by simp [Net.cut2]⟩
  have hn : (N.cuts2 a).Nonempty :=
    ⟨_, fun v => v = N.t a, rfl, fun b hb h => hb (N.t_inj h), rfl⟩
  exact ⟨hn.csInf_mem hf, fun c hc => csInf_le hf.bddBelow hc⟩

/-- 端にはその名前、ほかは c という関数。 -/
noncomputable def extend {X : Type} (g : Fin 3 → X) (c : X) : N.V → X := by
  classical
  exact fun v => if h : ∃ a, N.t a = v then g h.choose else c

lemma extend_t {X : Type} (g : Fin 3 → X) (c : X) (a : Fin 3) : extend N g c (N.t a) = g a := by
  have h : ∃ b, N.t b = N.t a := ⟨a, rfl⟩
  simp only [extend, h, dite_eq_left]
  rw [N.t_inj h.choose_spec]

lemma cuts_min : IsLeast N.cuts N.T := by
  classical
  have hf : N.cuts.Finite := by
    apply finite_vals N (fun b => ∑ e, N.w e * (if b e then 0 else 1))
    rintro c ⟨f, -, rfl⟩
    exact ⟨fun e => decide (f (N.src e) = f (N.tgt e)), by simp [Net.cut]⟩
  have hn : N.cuts.Nonempty := ⟨_, extend N id 0, fun a => extend_t N _ _ a, rfl⟩
  exact ⟨hn.csInf_mem hf, fun c hc => csInf_le hf.bddBelow hc⟩

lemma len_nonneg (x : N.V → ℂ) : 0 ≤ N.len x :=
  sum_nonneg fun e _ => mul_nonneg (N.w_nonneg e) (norm_nonneg _)

lemma lens_bdd : BddBelow N.lens := ⟨0, by rintro c ⟨x, -, rfl⟩; exact len_nonneg N x⟩

lemma lens_nonempty : N.lens.Nonempty := ⟨_, extend N corner 0, fun a => extend_t N _ _ a, rfl⟩

/-! ## 上からの評価 -/

/-- **E ≤ T**: 分けた領地の角に置けばよい。 -/
theorem E_le_T : N.E ≤ N.T := by
  obtain ⟨f, hf, h⟩ := (cuts_min N).1
  rw [← h]
  apply csInf_le (lens_bdd N)
  refine ⟨fun v => corner (f v), fun a => by simp only [hf], ?_⟩
  refine sum_congr rfl fun e _ => ?_
  congr 1
  split_ifs with h
  · simp [h]
  · exact corner_dist _ _ h

lemma corner_norm (a : Fin 3) : ‖corner a‖ = √3 / 3 := by
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  obtain ⟨k0, k1, k2⟩ := corner_eq
  apply norm_val _ _ (by positivity)
  fin_cases a <;> simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, k0, k1, k2] <;> nlinarith

open Classical in
/-- 3つの集合のうち端 a のものだけに入る点は角 a に、ほかは全部 c に置く。 -/
noncomputable def pick {X : Type} (g : Fin 3 → X) (c : X) (p : Fin 3 → Prop) : X :=
  if p 0 ∧ ¬ p 1 ∧ ¬ p 2 then g 0 else if p 1 ∧ ¬ p 0 ∧ ¬ p 2 then g 1
  else if p 2 ∧ ¬ p 0 ∧ ¬ p 1 then g 2 else c

lemma pick_t {X : Type} (g : Fin 3 → X) (c : X) (p : Fin 3 → Prop) (a : Fin 3) (h : p a)
    (h' : ∀ b, b ≠ a → ¬ p b) : pick g c p = g a := by
  have h0 := h' 0; have h1 := h' 1; have h2 := h' 2
  fin_cases a <;> simp_all [pick]

open Classical in
/-- 命題の食い違い。 -/
noncomputable def dif (p q : Prop) : ℝ := if (p ↔ q) then 0 else 1

/-- **E ≤ (2/√3) L**。等号は星形。 -/
theorem E_le_two_div_sqrt_three_mul_L : N.E ≤ 2 / √3 * N.L := by
  classical
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hi : 2 / √3 = 2 * √3 / 3 := by field_simp; linarith
  choose S h1 h2 h3 using fun a => (cuts2_min N a).1
  have hx : N.E ≤ N.len (fun v => pick corner 0 (fun a => S a v)) := by
    apply csInf_le (lens_bdd N)
    exact ⟨_, fun a => pick_t _ _ _ a (h1 a) (fun b hb => h2 b a hb.symm), rfl⟩
  refine hx.trans ?_
  have : 2 / √3 * N.L = ∑ e, N.w e * (√3 / 3 * (dif (S 0 (N.src e)) (S 0 (N.tgt e))
      + dif (S 1 (N.src e)) (S 1 (N.tgt e)) + dif (S 2 (N.src e)) (S 2 (N.tgt e)))) := by
    rw [hi, Net.L, ← h3 0, ← h3 1, ← h3 2]
    simp only [Net.cut2, dif, ← sum_add_distrib, sum_div, mul_sum]
    exact sum_congr rfl fun e _ => by ring
  rw [this]
  refine sum_le_sum fun e _ => mul_le_mul_of_nonneg_left ?_ (N.w_nonneg e)
  have n0 := corner_norm 0; have n1 := corner_norm 1; have n2 := corner_norm 2
  have d01 := corner_dist 0 1 (by decide); have d02 := corner_dist 0 2 (by decide)
  have d12 := corner_dist 1 2 (by decide); have d10 := corner_dist 1 0 (by decide)
  have d20 := corner_dist 2 0 (by decide); have d21 := corner_dist 2 1 (by decide)
  have b : 1.5 ≤ √3 := Real.le_sqrt_of_sq_le (by norm_num)
  generalize N.src e = u
  generalize N.tgt e = v
  by_cases a0 : S 0 u <;> by_cases a1 : S 1 u <;> by_cases a2 : S 2 u <;>
  by_cases b0 : S 0 v <;> by_cases b1 : S 1 v <;> by_cases b2 : S 2 v <;>
  simp only [pick, dif, a0, a1, a2, b0, b1, b2, not_true, not_false_iff, and_true, and_false,
    true_and, false_and, ite_true, ite_false, iff_true, iff_false, sub_self, sub_zero, zero_sub,
    norm_neg, norm_zero, n0, n1, n2, d01, d02, d12, d10, d20, d21] <;> linarith

/-- **T ≤ (4/3) L**。等号は星形。 -/
theorem T_le_four_thirds_mul_L : N.T ≤ 4 / 3 * N.L := by
  classical
  choose S h1 h2 h3 using fun a => (cuts2_min N a).1
  have hx : ∀ c : Fin 3, N.T ≤ N.cut (fun v => pick id c (fun a => S a v)) := fun c =>
    (cuts_min N).2 ⟨_, fun a => pick_t id _ _ a (h1 a) (fun b hb => h2 b a hb.symm), rfl⟩
  have : N.cut (fun v => pick id 0 (fun a => S a v)) + N.cut (fun v => pick id 1 (fun a => S a v))
      + N.cut (fun v => pick id 2 (fun a => S a v)) ≤ 4 * N.L := by
    have : 4 * N.L = ∑ e, N.w e * (2 * (dif (S 0 (N.src e)) (S 0 (N.tgt e))
        + dif (S 1 (N.src e)) (S 1 (N.tgt e)) + dif (S 2 (N.src e)) (S 2 (N.tgt e)))) := by
      rw [Net.L, ← h3 0, ← h3 1, ← h3 2]
      simp only [Net.cut2, dif, ← sum_add_distrib, sum_div, mul_sum]
      exact sum_congr rfl fun e _ => by ring
    rw [this]
    simp only [Net.cut, ← sum_add_distrib, ← mul_add]
    refine sum_le_sum fun e _ => mul_le_mul_of_nonneg_left ?_ (N.w_nonneg e)
    generalize N.src e = u
    generalize N.tgt e = v
    by_cases a0 : S 0 u <;> by_cases a1 : S 1 u <;> by_cases a2 : S 2 u <;>
    by_cases b0 : S 0 v <;> by_cases b1 : S 1 v <;> by_cases b2 : S 2 v <;>
    simp [pick, dif, a0, a1, a2, b0, b1, b2] <;> norm_num
  have := hx 0; have := hx 1; have := hx 2
  linarith

/-! ## 半径を動かして平均をとる -/

/-- 半径 s の円が a と b のあいだを通るか。 -/
noncomputable def chi (a b s : ℝ) : ℝ := dif (a < s) (b < s)

lemma chi_comm (a b s : ℝ) : chi a b s = chi b a s := by
  classical
  simp only [chi, dif, iff_comm]

lemma chi_eq {a b : ℝ} (h : a ≤ b) : chi a b = (Set.Ioc a b).indicator 1 := by
  classical
  ext s
  simp only [chi, dif, Set.indicator_apply, Set.mem_Ioc, Pi.one_apply]
  by_cases h1 : a < s <;> by_cases h2 : b < s <;> simp [h1, h2, not_lt.1, not_le.2] <;> linarith

lemma chi_int (a b h : ℝ) : IntegrableOn (chi a b) (Set.Ioc 0 h) := by
  rcases le_total a b with hab | hab
  · rw [chi_eq hab]
    exact (integrable_const (1 : ℝ)).indicator measurableSet_Ioc
  · rw [show chi a b = chi b a from funext (chi_comm a b), chi_eq hab]
    exact (integrable_const (1 : ℝ)).indicator measurableSet_Ioc

lemma chi_integral {a b h : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hh : 0 ≤ h) :
    ∫ s in Set.Ioc 0 h, chi a b s = |min a h - min b h| := by
  wlog hab : a ≤ b generalizing a b
  · rw [show chi a b = chi b a from funext (chi_comm a b), this hb ha (le_of_not_ge hab), abs_sub_comm]
  rw [chi_eq hab, setIntegral_indicator measurableSet_Ioc, Set.Ioc_inter_Ioc]
  simp only [Pi.one_apply, integral_const, smul_eq_mul, mul_one, measureReal_restrict_apply_univ,
    Real.volume_real_Ioc]
  rw [abs_sub_comm, abs_of_nonneg (sub_nonneg.2 (min_le_min_right h hab)), max_eq_right ha,
    min_comm h b]
  rcases le_total a h with h1 | h1
  · rw [min_eq_left h1, max_eq_left]; simpa using ⟨hab, h1⟩
  · rw [min_eq_right h1, min_eq_right (h1.trans hab), max_eq_right] <;> linarith

/-- どの半径でも m 以上なら、平均も m 以上。 -/
lemma average (m h : ℝ) (hh : 0 ≤ h) (a b : N.ι → ℝ) (ha : ∀ e, 0 ≤ a e) (hb : ∀ e, 0 ≤ b e)
    (H : ∀ s, 0 < s → s ≤ h → m ≤ ∑ e, N.w e * chi (a e) (b e) s) :
    m * h ≤ ∑ e, N.w e * |min (a e) h - min (b e) h| := by
  have h1 : ∫ _s in Set.Ioc 0 h, m = m * h := by simp [hh, mul_comm]
  have h2 : ∫ s in Set.Ioc 0 h, ∑ e, N.w e * chi (a e) (b e) s
      = ∑ e, N.w e * |min (a e) h - min (b e) h| := by
    rw [integral_finsetSum _ fun e _ => (chi_int _ _ _).const_mul _]
    refine sum_congr rfl fun e _ => ?_
    rw [integral_const_mul, chi_integral (ha e) (hb e) hh]
  rw [← h1, ← h2]
  refine setIntegral_mono_on (by simp) ?_ measurableSet_Ioc fun s hs => H s hs.1 hs.2
  exact integrable_finsetSum _ fun e _ => (chi_int _ _ _).const_mul _

/-! ## 下からの評価 -/

/-- 角 a までの距離。 -/
noncomputable def d (a : Fin 3) (z : ℂ) : ℝ := ‖z - corner a‖

lemma d_nonneg (a z) : 0 ≤ d a z := norm_nonneg _

lemma d_add (a b : Fin 3) (h : a ≠ b) (z : ℂ) : 1 ≤ d a z + d b z := by
  rw [← corner_dist a b h, d, norm_sub_rev z]
  simpa [d] using norm_add_le (corner a - z) (z - corner b)

lemma d_tri (a : Fin 3) (u v : ℂ) : d a u ≤ d a v + ‖u - v‖ := by
  have := norm_add_le (v - corner a) (u - v)
  simpa [d] using this

lemma d_corner (a b : Fin 3) : d a (corner b) = if a = b then 0 else 1 := by
  split_ifs with h
  · simp [d, h]
  · exact corner_dist b a (Ne.symm h)

/-- 半径 1/2 の円は重ならないので、動きが 0 でない角は高々1つ。 -/
lemma one_moves {p0 p1 p2 : ℝ} (h01 : 1 ≤ p0 + p1) (h02 : 1 ≤ p0 + p2) (h12 : 1 ≤ p1 + p2) :
    (1 / 2 ≤ p1 ∧ 1 / 2 ≤ p2) ∨ (1 / 2 ≤ p0 ∧ 1 / 2 ≤ p2) ∨ (1 / 2 ≤ p0 ∧ 1 / 2 ≤ p1) := by
  rcases le_total (1 / 2) p0 with h0 | h0
  · rcases le_total (1 / 2) p1 with h1 | h1
    · exact Or.inr (Or.inr ⟨h0, h1⟩)
    · exact Or.inr (Or.inl ⟨h0, by linarith⟩)
  · exact Or.inl ⟨by linarith, by linarith⟩

lemma same_move {p q D : ℝ} (h1 : p ≤ q + D) (h2 : q ≤ p + D) :
    |min p (1 / 2) - min q (1 / 2)| ≤ D :=
  (by simpa using abs_min_sub_min_le_max p (1 / 2) q (1 / 2) :
    |min p (1 / 2) - min q (1 / 2)| ≤ |p - q|).trans (abs_le.2 ⟨by linarith, by linarith⟩)

/-- u が円 p の側、v が円 q の側にあるとき。r, s は相手の点から同じ角までの距離。 -/
lemma two_moves {p q r s D : ℝ} (hD : 0 ≤ D) (h1 : r ≤ p + D) (h2 : s ≤ q + D)
    (h3 : 1 ≤ p + D + q) (h5 : 1 / 2 ≤ s) (h6 : 1 / 2 ≤ r) :
    |min p (1 / 2) - 1 / 2| + |1 / 2 - min q (1 / 2)| ≤ D := by
  rw [abs_of_nonpos (by linarith [min_le_right p (1 / 2)]),
    abs_of_nonneg (by linarith [min_le_right q (1 / 2)])]
  rcases min_choice p (1 / 2) with e | e <;> rcases min_choice q (1 / 2) with f | f <;>
    rw [e, f] <;> linarith

/-- 3つの角の近くでの動きの和は、動いた距離以下。 -/
lemma edge_le (u v : ℂ) : |min (d 0 u) (1 / 2) - min (d 0 v) (1 / 2)|
    + |min (d 1 u) (1 / 2) - min (d 1 v) (1 / 2)|
    + |min (d 2 u) (1 / 2) - min (d 2 v) (1 / 2)| ≤ ‖u - v‖ := by
  have hD : 0 ≤ ‖u - v‖ := norm_nonneg _
  have a0 := d_tri 0 u v; have a1 := d_tri 1 u v; have a2 := d_tri 2 u v
  have b0 := d_tri 0 v u; have b1 := d_tri 1 v u; have b2 := d_tri 2 v u
  rw [norm_sub_rev v u] at b0 b1 b2
  have u01 := d_add 0 1 (by decide) u; have u02 := d_add 0 2 (by decide) u
  have u12 := d_add 1 2 (by decide) u
  have v01 := d_add 0 1 (by decide) v; have v02 := d_add 0 2 (by decide) v
  have v12 := d_add 1 2 (by decide) v
  generalize ‖u - v‖ = D at *
  generalize d 0 u = p0 at *; generalize d 1 u = p1 at *; generalize d 2 u = p2 at *
  generalize d 0 v = q0 at *; generalize d 1 v = q1 at *; generalize d 2 v = q2 at *
  rcases one_moves u01 u02 u12 with ⟨h, h'⟩ | ⟨h, h'⟩ | ⟨h, h'⟩ <;>
  rcases one_moves v01 v02 v12 with ⟨k, k'⟩ | ⟨k, k'⟩ | ⟨k, k'⟩ <;>
  simp only [min_eq_right h, min_eq_right h', min_eq_right k, min_eq_right k', sub_self, abs_zero,
    add_zero, zero_add]
  · exact same_move a0 b0
  · exact two_moves hD b0 a1 (by linarith) h k
  · exact two_moves hD b0 a2 (by linarith) h' k
  · rw [add_comm]; exact two_moves hD b1 a0 (by linarith) h k
  · exact same_move a1 b1
  · exact two_moves hD b1 a2 (by linarith) h' k'
  · rw [add_comm]; exact two_moves hD b2 a0 (by linarith) h k'
  · rw [add_comm]; exact two_moves hD b2 a1 (by linarith) h' k'
  · exact same_move a2 b2

/-- 置き方 x で、端 a のまわりの円から出る評価。 -/
lemma S_le (x : N.V → ℂ) (hx : ∀ a, x (N.t a) = corner a) (a : Fin 3) :
    N.S a * (1 / 2) ≤ ∑ e, N.w e *
      |min (d a (x (N.src e))) (1 / 2) - min (d a (x (N.tgt e))) (1 / 2)| := by
  classical
  apply average N _ _ (by norm_num) _ _ (fun _ => d_nonneg _ _) (fun _ => d_nonneg _ _)
  intro s h0 h1
  refine (cuts2_min N a).2 ⟨fun v => d a (x v) < s, ?_, ?_, ?_⟩
  · simpa [hx, d_corner] using h0
  · intro b hb; simp only [hx, d_corner, hb.symm, ite_false]; linarith
  · simp [Net.cut2, chi, dif]

lemma sum_edge_ge (x : N.V → ℂ) (hx : ∀ a, x (N.t a) = corner a) : N.L ≤ ∑ e, N.w e *
    (|min (d 0 (x (N.src e))) (1 / 2) - min (d 0 (x (N.tgt e))) (1 / 2)|
    + |min (d 1 (x (N.src e))) (1 / 2) - min (d 1 (x (N.tgt e))) (1 / 2)|
    + |min (d 2 (x (N.src e))) (1 / 2) - min (d 2 (x (N.tgt e))) (1 / 2)|) := by
  have h0 := S_le N x hx 0; have h1 := S_le N x hx 1; have h2 := S_le N x hx 2
  simp only [mul_add, sum_add_distrib, Net.L]
  linarith

lemma L_le_len (x : N.V → ℂ) (hx : ∀ a, x (N.t a) = corner a) : N.L ≤ N.len x :=
  (sum_edge_ge N x hx).trans <| sum_le_sum fun e _ =>
    mul_le_mul_of_nonneg_left (edge_le _ _) (N.w_nonneg e)

/-- **L ≤ E**。 -/
theorem L_le_E : N.L ≤ N.E :=
  le_csInf (lens_nonempty N) (by rintro c ⟨x, hx, rfl⟩; exact L_le_len N x hx)

/-! ## E の最小値が実現すること -/

/-- 座標を [-1,1] におさめる。 -/
noncomputable def clamp (z : ℂ) : ℂ := ⟨max (-1) (min z.re 1), max (-1) (min z.im 1)⟩

lemma clamp1_sub (a b : ℝ) : (max (-1) (min a 1) - max (-1) (min b 1)) ^ 2 ≤ (a - b) ^ 2 := by
  apply sq_le_sq.2
  calc |max (-1) (min a 1) - max (-1) (min b 1)| ≤ |min a 1 - min b 1| := by
        simpa using abs_max_sub_max_le_max (-1) (min a 1) (-1) (min b 1)
    _ ≤ |a - b| := by simpa using abs_min_sub_min_le_max a 1 b 1

lemma clamp_le (u v : ℂ) : ‖clamp u - clamp v‖ ≤ ‖u - v‖ := by
  rw [Complex.norm_eq_sqrt_sq_add_sq, Complex.norm_eq_sqrt_sq_add_sq]
  exact Real.sqrt_le_sqrt (add_le_add (clamp1_sub _ _) (clamp1_sub _ _))

lemma clamp_corner (a : Fin 3) : clamp (corner a) = corner a := by
  have h := corner_norm a
  have ht : √3 ≤ 3 := Real.sqrt_le_iff.2 ⟨by norm_num, by norm_num⟩
  have h1 := abs_le.1 (Complex.abs_re_le_norm (corner a))
  have h2 := abs_le.1 (Complex.abs_im_le_norm (corner a))
  apply Complex.ext
  · simp only [clamp]; rw [min_eq_left (by linarith), max_eq_right (by linarith)]
  · simp only [clamp]; rw [min_eq_left (by linarith), max_eq_right (by linarith)]

/-- 最適な置き方がある。 -/
lemma lens_min : IsLeast N.lens N.E := by
  set K : Set ℂ := Set.Icc (-1) 1 ×ℂ Set.Icc (-1) 1 with hK
  have hKc : IsCompact K := isCompact_Icc.reProdIm isCompact_Icc
  set A : Set (N.V → ℂ) := Set.univ.pi (fun _ => K) ∩ {x | ∀ a, x (N.t a) = corner a} with hA
  have hAc : IsCompact A := by
    apply (isCompact_univ_pi fun _ => hKc).inter_right
    simp only [Set.ofPred_forall]
    exact isClosed_iInter fun a => isClosed_eq (continuous_apply _) continuous_const
  have hc : ∀ x : N.V → ℂ, (∀ a, x (N.t a) = corner a) → (fun v => clamp (x v)) ∈ A := by
    intro x hx
    refine ⟨fun v _ => ?_, fun a => by simp only [hx, clamp_corner]⟩
    simp [hK, Complex.mem_reProdIm, clamp]
  have hcont : Continuous N.len := by
    unfold Net.len
    exact continuous_finsetSum _ fun e _ => by fun_prop
  obtain ⟨x, hx, hm⟩ := hAc.exists_isMinOn
    ⟨_, hc (extend N corner 0) fun a => extend_t N _ _ a⟩ hcont.continuousOn
  have hl : IsLeast N.lens (N.len x) := by
    refine ⟨⟨x, hx.2, rfl⟩, ?_⟩
    rintro c ⟨y, hy, rfl⟩
    refine (hm (hc y hy)).trans ?_
    exact sum_le_sum fun e _ => mul_le_mul_of_nonneg_left (clamp_le _ _) (N.w_nonneg e)
  rw [Net.E, hl.csInf_eq]; exact hl

/-! ## 三角形の辺の上の点 -/

lemma side_eq {a b : Fin 3} (h : a ≠ b) {z : ℂ} (hs : d a z + d b z = 1) :
    z - corner a = d a z • (corner b - corner a) := by
  have h1 : dist (corner a) z + dist z (corner b) = dist (corner a) (corner b) := by
    rw [dist_eq_norm, dist_eq_norm, dist_eq_norm, corner_dist a b h, norm_sub_rev]; exact hs
  obtain ⟨t, ht, rfl⟩ := dist_add_dist_eq_iff.1 h1
  have : AffineMap.lineMap (corner a) (corner b) t - corner a = t • (corner b - corner a) := by
    simp [AffineMap.lineMap_apply]
  rw [this, d, this, norm_smul, corner_dist b a h.symm, mul_one, Real.norm_of_nonneg ht.1]

lemma side_two {a b c : Fin 3} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) {z : ℂ}
    (h1 : d a z + d b z = 1) (h2 : d a z + d c z = 1) : d a z = 0 := by
  by_contra h
  have h3 := (side_eq hab h1).symm.trans (side_eq hac h2)
  have h4 := sub_left_injective (smul_right_injective ℂ h h3)
  have := corner_dist b c hbc
  rw [h4] at this; simp at this

lemma not_center (z : ℂ) (h0 : d 0 z ≤ 1 / 2) (h1 : d 1 z ≤ 1 / 2) (h2 : d 2 z ≤ 1 / 2) : False := by
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have q : ∀ a, d a z ≤ 1 / 2 → (z.re - (corner a).re) ^ 2 + (z.im - (corner a).im) ^ 2 ≤ 1 / 4 := by
    intro a h
    have h' := mul_self_le_mul_self (d_nonneg a z) h
    rw [d, Complex.norm_mul_self_eq_normSq, Complex.normSq_apply] at h'
    simp only [Complex.sub_re, Complex.sub_im] at h'
    nlinarith
  have q0 := q 0 h0; have q1 := q 1 h1; have q2 := q 2 h2
  obtain ⟨k0, k1, k2⟩ := corner_eq
  rw [k0] at q0; rw [k1] at q1; rw [k2] at q2
  nlinarith [sq_nonneg z.re, sq_nonneg z.im]

/-- 角 a から見て同じ向きにあるなら、片方が辺の上ならもう片方も辺の上。 -/
lemma ray_side {a b : Fin 3} (h : a ≠ b) {u v : ℂ} (hu : d a u + d b u = 1) (hu0 : d a u ≠ 0)
    (hr : |d a u - d a v| = ‖u - v‖) (hv : d a v ≤ 1) : d a v + d b v = 1 := by
  have h1 : SameRay ℝ (u - corner a) (v - corner a) := by
    rw [sameRay_iff_norm_sub, sub_sub_sub_cancel_right]; exact hr.symm
  have h2 : d a u • (v - corner a) = d a v • (u - corner a) := h1.norm_smul_eq
  rw [side_eq h hu, smul_comm] at h2
  have h3 := smul_right_injective ℂ hu0 h2
  beta_reduce at h3
  have h4 : v - corner b = (d a v - 1) • (corner b - corner a) := by
    rw [sub_smul, ← h3, one_smul]; ring
  have h5 : d b v = 1 - d a v := by
    rw [d, h4, norm_smul, corner_dist b a h.symm, mul_one, Real.norm_of_nonpos (by linarith)]; ring
  linarith

/-! ## 等号が成り立つ辺の形 -/

/-- 等号が成り立つ線分の形: 三角形の同じ辺の上にあるか、同じ角のそばで辺を外れているか。 -/
def Shape (u v : ℂ) : Prop :=
  (∃ a b, a ≠ b ∧ d a u + d b u = 1 ∧ d a v + d b v = 1 ∧ |d a u - d a v| ≤ ‖u - v‖) ∨
  (∃ a, (d a u = 0 ∨ (d a u ≤ 1 / 2 ∧ ∀ b, b ≠ a → d a u + d b u ≠ 1)) ∧
        (d a v = 0 ∨ (d a v ≤ 1 / 2 ∧ ∀ b, b ≠ a → d a v + d b v ≠ 1))) ∨ u = v

lemma Shape.symm {u v : ℂ} (h : Shape u v) : Shape v u := by
  rcases h with ⟨a, b, h, h1, h2, h3⟩ | ⟨a, h1, h2⟩ | h
  · exact Or.inl ⟨a, b, h, h2, h1, by rwa [abs_sub_comm, norm_sub_rev]⟩
  · exact Or.inr (Or.inl ⟨a, h2, h1⟩)
  · exact Or.inr (Or.inr h.symm)

lemma shape_core (a b c : Fin 3) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) (u v : ℂ)
    (H : |min (d a u) (1 / 2) - min (d a v) (1 / 2)| + |min (d b u) (1 / 2) - min (d b v) (1 / 2)|
      + |min (d c u) (1 / 2) - min (d c v) (1 / 2)| = ‖u - v‖) (hu : d a u < 1 / 2) : Shape u v := by
  have a1 := d_tri a u v; have a2 := d_tri a v u
  have b1 := d_tri b u v; have c1 := d_tri c u v
  have b2 := d_tri b v u; have c2 := d_tri c v u
  rw [norm_sub_rev v u] at a2 b2 c2
  have ub := d_add a b hab u; have uc := d_add a c hac u
  have vb := d_add a b hab v; have vc := d_add a c hac v
  have e : |d a u - d a v| ≤ ‖u - v‖ := abs_le.2 ⟨by linarith, by linarith⟩
  rw [min_eq_left hu.le, min_eq_right (by linarith : 1 / 2 ≤ d b u),
    min_eq_right (by linarith : 1 / 2 ≤ d c u)] at H
  rcases le_or_gt (d a v) (1 / 2) with h | h
  · rw [min_eq_left h, min_eq_right (by linarith : 1 / 2 ≤ d b v),
      min_eq_right (by linarith : 1 / 2 ≤ d c v)] at H
    simp only [sub_self, abs_zero, add_zero] at H
    by_cases hP : ∃ b, a ≠ b ∧ d a u + d b u = 1 ∧ d a v + d b v = 1
    · obtain ⟨b, h1, h2, h3⟩ := hP
      exact Or.inl ⟨a, b, h1, h2, h3, e⟩
    push_neg at hP
    refine Or.inr (Or.inl ⟨a, ?_, ?_⟩)
    · by_cases h0 : d a u = 0
      · exact Or.inl h0
      · exact Or.inr ⟨hu.le, fun b hb hs => hP b hb.symm hs (ray_side hb.symm hs h0 H (by linarith))⟩
    · by_cases h0 : d a v = 0
      · exact Or.inl h0
      · refine Or.inr ⟨h, fun b hb hs => hP b hb.symm (ray_side hb.symm hs h0 ?_ (by linarith)) hs⟩
        rw [abs_sub_comm, norm_sub_rev]; exact H
  · rw [min_eq_right h.le, abs_of_nonpos (by linarith : d a u - 1 / 2 ≤ 0)] at H
    have d1 : ∀ b, a ≠ b → 1 / 2 - d a u + (1 / 2 - d b v) = ‖u - v‖ → Shape u v := by
      intro b hb hh
      have x1 := d_tri b u v
      have x2 := d_add a b hb u; have x3 := d_add a b hb v
      exact Or.inl ⟨a, b, hb, by linarith, by linarith, e⟩
    rcases lt_or_ge (d b v) (1 / 2) with k | k
    · have := d_add b c hbc v
      rw [min_eq_left k.le, abs_of_nonneg (by linarith : 0 ≤ 1 / 2 - d b v),
        min_eq_right (by linarith : 1 / 2 ≤ d c v)] at H
      exact d1 b hab (by simp at H ⊢; linarith)
    · rw [min_eq_right k] at H
      rcases lt_or_ge (d c v) (1 / 2) with l | l
      · rw [min_eq_left l.le, abs_of_nonneg (by linarith : 0 ≤ 1 / 2 - d c v)] at H
        exact d1 c hac (by simp at H ⊢; linarith)
      · rw [min_eq_right l] at H
        simp at H; linarith

lemma shape (u v : ℂ)
    (H : |min (d 0 u) (1 / 2) - min (d 0 v) (1 / 2)| + |min (d 1 u) (1 / 2) - min (d 1 v) (1 / 2)|
      + |min (d 2 u) (1 / 2) - min (d 2 v) (1 / 2)| = ‖u - v‖) : Shape u v := by
  have key : ∀ u v : ℂ, |min (d 0 u) (1 / 2) - min (d 0 v) (1 / 2)|
      + |min (d 1 u) (1 / 2) - min (d 1 v) (1 / 2)|
      + |min (d 2 u) (1 / 2) - min (d 2 v) (1 / 2)| = ‖u - v‖ →
      (d 0 u < 1 / 2 ∨ d 1 u < 1 / 2 ∨ d 2 u < 1 / 2) → Shape u v := by
    rintro u v H (h | h | h)
    · exact shape_core 0 1 2 (by decide) (by decide) (by decide) u v H h
    · exact shape_core 1 0 2 (by decide) (by decide) (by decide) u v (by linarith) h
    · exact shape_core 2 0 1 (by decide) (by decide) (by decide) u v (by linarith) h
  by_cases hu : d 0 u < 1 / 2 ∨ d 1 u < 1 / 2 ∨ d 2 u < 1 / 2
  · exact key u v H hu
  by_cases hv : d 0 v < 1 / 2 ∨ d 1 v < 1 / 2 ∨ d 2 v < 1 / 2
  · refine (key v u ?_ hv).symm
    rw [norm_sub_rev, ← H]; simp only [abs_sub_comm]
  push_neg at hu hv
  rw [min_eq_right hu.1, min_eq_right hu.2.1, min_eq_right hu.2.2, min_eq_right hv.1,
    min_eq_right hv.2.1, min_eq_right hv.2.2] at H
  simp only [sub_self, abs_zero, add_zero] at H
  exact Or.inr (Or.inr (sub_eq_zero.1 (norm_eq_zero.1 H.symm)))

/-! ## 辺を s の所で切る分け方 -/

open Classical in
/-- 三角形の辺の上は s の所で切り、それ以外は近い角の名前をつける。 -/
noncomputable def lab (s : ℝ) (z : ℂ) : Fin 3 :=
  if d 0 z + d 1 z = 1 then (if d 0 z < s then 0 else 1)
  else if d 1 z + d 2 z = 1 then (if d 1 z < s then 1 else 2)
  else if d 2 z + d 0 z = 1 then (if d 2 z < s then 2 else 0)
  else if d 0 z ≤ 1 / 2 then 0 else if d 1 z ≤ 1 / 2 then 1 else 2

lemma lab01 (s : ℝ) (z : ℂ) (h : d 0 z + d 1 z = 1) : lab s z = if d 0 z < s then 0 else 1 := by
  simp [lab, h]

lemma lab12 (s : ℝ) (h0 : 0 < s) (h1 : s ≤ 1) (z : ℂ) (h : d 1 z + d 2 z = 1) :
    lab s z = if d 1 z < s then 1 else 2 := by
  by_cases k : d 0 z + d 1 z = 1
  · have e := side_two (a := 1) (b := 0) (c := 2) (by decide) (by decide) (by decide)
      ((add_comm _ _).trans k) h
    rw [lab01 s z k, e, if_pos h0, if_neg (by linarith)]
  · simp [lab, h, k]

lemma lab20 (s : ℝ) (h0 : 0 < s) (h1 : s ≤ 1) (z : ℂ) (h : d 2 z + d 0 z = 1) :
    lab s z = if d 2 z < s then 2 else 0 := by
  by_cases k : d 0 z + d 1 z = 1
  · have e := side_two (a := 0) (b := 1) (c := 2) (by decide) (by decide) (by decide) k
      ((add_comm _ _).trans h)
    rw [lab01 s z k, e, if_pos h0, if_neg (by linarith)]
  by_cases l : d 1 z + d 2 z = 1
  · have e := side_two (a := 2) (b := 1) (c := 0) (by decide) (by decide) (by decide)
      ((add_comm _ _).trans l) h
    rw [lab12 s h0 h1 z l, e, if_pos h0, if_neg (by linarith)]
  · simp [lab, h, k, l]

lemma lab_side (a b : Fin 3) (hab : a ≠ b) : ∃ c l m : Fin 3, (c = a ∨ c = b) ∧
    ∀ s z, 0 < s → s ≤ 1 → d a z + d b z = 1 → lab s z = if d c z < s then l else m := by
  have p01 : ∀ s z, 0 < s → s ≤ 1 → d 0 z + d 1 z = 1 → lab s z = if d 0 z < s then 0 else 1 :=
    fun s z _ _ h => lab01 s z h
  fin_cases a <;> fin_cases b
  · exact absurd rfl hab
  · exact ⟨0, 0, 1, Or.inl rfl, p01⟩
  · exact ⟨2, 2, 0, Or.inr rfl, fun s z h0 h1 h => lab20 s h0 h1 z ((add_comm _ _).trans h)⟩
  · exact ⟨0, 0, 1, Or.inr rfl, fun s z h0 h1 h => p01 s z h0 h1 ((add_comm _ _).trans h)⟩
  · exact absurd rfl hab
  · exact ⟨1, 1, 2, Or.inl rfl, fun s z h0 h1 h => lab12 s h0 h1 z h⟩
  · exact ⟨2, 2, 0, Or.inl rfl, fun s z h0 h1 h => lab20 s h0 h1 z h⟩
  · exact ⟨1, 1, 2, Or.inr rfl, fun s z h0 h1 h => lab12 s h0 h1 z ((add_comm _ _).trans h)⟩
  · exact absurd rfl hab

lemma lab_corner (s : ℝ) (h0 : 0 < s) (h1 : s ≤ 1) (a : Fin 3) : lab s (corner a) = a := by
  have : ¬ 1 < s := not_lt.2 h1
  fin_cases a <;> simp [lab, d_corner, h0, this]

lemma lab_near (s : ℝ) (h0 : 0 < s) (h1 : s ≤ 1) (a : Fin 3) (z : ℂ)
    (h : d a z = 0 ∨ (d a z ≤ 1 / 2 ∧ ∀ b, b ≠ a → d a z + d b z ≠ 1)) : lab s z = a := by
  rcases h with h | ⟨h, h'⟩
  · rw [sub_eq_zero.1 (norm_eq_zero.1 h)]; exact lab_corner s h0 h1 a
  have h01 := d_add 0 1 (by decide) z; have h12 := d_add 1 2 (by decide) z
  have h20 := d_add 2 0 (by decide) z
  have nc := not_center z
  have g0 := h' 0; have g1 := h' 1; have g2 := h' 2
  fin_cases a
  · simp only [Fin.zero_eta, ne_eq, not_true, IsEmpty.forall_iff] at *
    have n1 : d 0 z + d 1 z ≠ 1 := g1 (by decide)
    have n2 : d 2 z + d 0 z ≠ 1 := fun k => g2 (by decide) (by linarith)
    have n3 : d 1 z + d 2 z ≠ 1 := fun k => nc h (by linarith) (by linarith)
    simp [lab, n1, n2, n3]; intro k; linarith
  · simp only [Fin.mk_one, ne_eq, not_true, IsEmpty.forall_iff] at *
    have n1 : d 0 z + d 1 z ≠ 1 := fun k => g0 (by decide) (by linarith)
    have n2 : d 1 z + d 2 z ≠ 1 := g2 (by decide)
    have n3 : d 2 z + d 0 z ≠ 1 := fun k => nc (by linarith) h (by linarith)
    have n4 : ¬ d 0 z ≤ 1 / 2 := fun k => n1 (by linarith)
    unfold lab; rw [if_neg n1, if_neg n2, if_neg n3, if_neg n4, if_pos h]
  · simp only [Fin.reduceFinMk, ne_eq, not_true, IsEmpty.forall_iff] at *
    have n1 : d 1 z + d 2 z ≠ 1 := fun k => g1 (by decide) (by linarith)
    have n2 : d 2 z + d 0 z ≠ 1 := g0 (by decide)
    have n3 : d 0 z + d 1 z ≠ 1 := fun k => nc (by linarith) (by linarith) h
    have n4 : ¬ d 0 z ≤ 1 / 2 := fun k => n2 (by linarith)
    have n5 : ¬ d 1 z ≤ 1 / 2 := fun k => n1 (by linarith)
    unfold lab; rw [if_neg n3, if_neg n1, if_neg n2, if_neg n4, if_neg n5]

/-- 等号の形の線分が切れる割合は、長さ以下。 -/
lemma shape_chi {u v : ℂ} (h : Shape u v) : ∃ p q : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ 0 ≤ q ∧ q ≤ 1 ∧
    |p - q| ≤ ‖u - v‖ ∧
    ∀ s, 0 < s → s ≤ 1 → (if lab s u = lab s v then (0 : ℝ) else 1) ≤ chi p q s := by
  classical
  have triv : (∀ s, 0 < s → s ≤ 1 → lab s u = lab s v) → ∃ p q : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ 0 ≤ q ∧
      q ≤ 1 ∧ |p - q| ≤ ‖u - v‖ ∧
      ∀ s, 0 < s → s ≤ 1 → (if lab s u = lab s v then (0 : ℝ) else 1) ≤ chi p q s := fun h =>
    ⟨0, 0, le_rfl, zero_le_one, le_rfl, zero_le_one, by simp, fun s h0 h1 => by
      rw [if_pos (h s h0 h1)]; simp [chi, dif]⟩
  rcases h with ⟨a, b, hab, h1, h2, h3⟩ | ⟨a, h1, h2⟩ | h
  · obtain ⟨c, l, m, hc, H⟩ := lab_side a b hab
    have au := d_nonneg a u; have av := d_nonneg a v
    have bu := d_nonneg b u; have bv := d_nonneg b v
    refine ⟨d c u, d c v, d_nonneg _ _, ?_, d_nonneg _ _, ?_, ?_, fun s h0 h1' => ?_⟩
    · rcases hc with rfl | rfl <;> linarith
    · rcases hc with rfl | rfl <;> linarith
    · rcases hc with rfl | rfl
      · exact h3
      · rw [show d c u - d c v = -(d a u - d a v) by linarith, abs_neg]; exact h3
    · rw [H s u h0 h1' h1, H s v h0 h1' h2]
      by_cases k1 : d c u < s <;> by_cases k2 : d c v < s <;>
        simp only [chi, dif, k1, k2, ite_true, ite_false] <;> (try split_ifs) <;> simp_all
  · exact triv fun s h0 h1' => (lab_near s h0 h1' a u h1).trans (lab_near s h0 h1' a v h2).symm
  · exact triv fun s _ _ => by rw [h]

/-- **E = L と T = L は同じ条件。** -/
theorem E_eq_L_iff_T_eq_L : N.E = N.L ↔ N.T = N.L := by
  constructor
  swap
  · intro h; exact le_antisymm ((E_le_T N).trans h.le) (L_le_E N)
  intro h
  refine le_antisymm ?_ ((L_le_E N).trans (E_le_T N))
  obtain ⟨x, hx, hl⟩ := (lens_min N).1
  rw [← h, ← hl]
  -- 重みが正の辺では、`edge_le` が等号
  have eq : ∀ e, 0 < N.w e → Shape (x (N.src e)) (x (N.tgt e)) := by
    have h1 := sum_edge_ge N x hx
    rw [← h, ← hl] at h1
    have h2 := (sum_eq_sum_iff_of_le (s := univ) fun e _ =>
      mul_le_mul_of_nonneg_left (edge_le (x (N.src e)) (x (N.tgt e))) (N.w_nonneg e)).1
      (le_antisymm (sum_le_sum fun e _ =>
        mul_le_mul_of_nonneg_left (edge_le (x (N.src e)) (x (N.tgt e))) (N.w_nonneg e)) h1)
    intro e he
    exact shape _ _ (mul_left_cancel₀ he.ne' (h2 e (mem_univ _)))
  have pq : ∀ e, ∃ p q : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ 0 ≤ q ∧ q ≤ 1 ∧
      |p - q| ≤ ‖x (N.src e) - x (N.tgt e)‖ ∧ ∀ s, 0 < s → s ≤ 1 →
      N.w e * (if lab s (x (N.src e)) = lab s (x (N.tgt e)) then (0 : ℝ) else 1)
        ≤ N.w e * chi p q s := by
    intro e
    rcases (N.w_nonneg e).eq_or_lt with h0 | h0
    · exact ⟨0, 0, le_rfl, zero_le_one, le_rfl, zero_le_one, by simp, fun s _ _ => by simp [← h0]⟩
    · obtain ⟨p, q, a1, a2, a3, a4, a5, a6⟩ := shape_chi (eq e h0)
      exact ⟨p, q, a1, a2, a3, a4, a5, fun s k0 k1 => mul_le_mul_of_nonneg_left (a6 s k0 k1) h0.le⟩
  choose p q a1 a2 a3 a4 a5 a6 using pq
  have := average N N.T 1 zero_le_one p q a1 a3 fun s h0 h1 =>
    ((cuts_min N).2 ⟨fun v => lab s (x v), fun a => by simp only [hx, lab_corner s h0 h1], rfl⟩).trans
      (sum_le_sum fun e _ => a6 e s h0 h1)
  rw [mul_one] at this
  refine this.trans (sum_le_sum fun e _ => mul_le_mul_of_nonneg_left ?_ (N.w_nonneg e))
  rw [min_eq_left (a2 e), min_eq_left (a4 e)]; exact a5 e

end TriwayMesh

#print axioms TriwayMesh.L_le_E
#print axioms TriwayMesh.E_le_T
#print axioms TriwayMesh.E_le_two_div_sqrt_three_mul_L
#print axioms TriwayMesh.T_le_four_thirds_mul_L
#print axioms TriwayMesh.E_eq_L_iff_T_eq_L
