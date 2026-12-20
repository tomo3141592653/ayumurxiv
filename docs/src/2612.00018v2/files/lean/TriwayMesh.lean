/-
三角の網目から3つの端へ糸を張った網 W_k（一辺 k+1 点）について
  * `triway_mesh`      : 三方カットの最小値はちょうど 2(k+1)
  * `euclid_mesh_one`  : W_1（頂点6・辺9）のユークリッドの置き方の費用の最小値は 3(1+√13)/4
  * `star_not_extremal`: 「三方カット ≤ (2/√3)・ユークリッド」は一般には成り立たない
-/
import Mathlib

open Finset

namespace TriwayMesh

/-! ## 一般の網 -/

/-- 3つの端 `t 0, t 1, t 2` を持つ、重みつき有限多重グラフ。 -/
structure Net where
  V : Type
  ι : Type
  fι : Fintype ι
  src : ι → V
  tgt : ι → V
  w : ι → ℝ
  w_nonneg : ∀ e, 0 ≤ w e
  t : Fin 3 → V
  t_inj : Function.Injective t

attribute [instance] Net.fι

/-- 頂点を3つの領地に分けたとき、領地をまたぐ辺の重みの和。 -/
noncomputable def Net.cut (N : Net) (f : N.V → Fin 3) : ℝ :=
  ∑ e, N.w e * (if f (N.src e) = f (N.tgt e) then 0 else 1)

/-- 頂点を平面に置いたときの、辺の長さの重みつきの和。 -/
noncomputable def Net.len (N : Net) (x : N.V → ℂ) : ℝ :=
  ∑ e, N.w e * ‖x (N.src e) - x (N.tgt e)‖

/-- 一辺1の正三角形の角（重心が原点）。 -/
noncomputable def corner : Fin 3 → ℂ :=
  ![⟨0, 1 / √3⟩, ⟨-1 / 2, -1 / (2 * √3)⟩, ⟨1 / 2, -1 / (2 * √3)⟩]

/-- 端 a が領地 a に入る分け方の費用の集合。 -/
def Net.cuts (N : Net) : Set ℝ := {c | ∃ f : N.V → Fin 3, (∀ a, f (N.t a) = a) ∧ N.cut f = c}
/-- 端 a を三角形の角 a に置く置き方の費用の集合。 -/
def Net.lens (N : Net) : Set ℝ := {c | ∃ x : N.V → ℂ, (∀ a, x (N.t a) = corner a) ∧ N.len x = c}

/-- 三方カット。 -/
noncomputable def Net.T (N : Net) : ℝ := sInf N.cuts
/-- ユークリッドの置き方の費用。 -/
noncomputable def Net.E (N : Net) : ℝ := sInf N.lens

/-! ## 網 W_k -/

/-- 網目の点 (i,j,l), i+j+l=k。 -/
abbrev Pt (k : ℕ) := {p : ℕ × ℕ × ℕ // p.1 + p.2.1 + p.2.2 = k}

/-- 網目の辺は、上向きの小三角形 (a,b,c), a+b+c=k-1 の3辺（重み 1/2）。
端への線は、各辺の k+1 点から（重み 1）。 -/
noncomputable def mesh (k : ℕ) : Net where
  V := Pt k ⊕ Fin 3
  ι := ((Σ a : Fin k, Fin (k - a)) × Fin 3) ⊕ (Fin (k + 1) × Fin 3)
  fι := inferInstance
  src := Sum.elim
    (fun e => Sum.inl <| match e with
      | (⟨a, b⟩, 0) => ⟨(a, b + 1, k - 1 - a - b), by have := a.2; have := b.2; simp only; omega⟩
      | (⟨a, b⟩, 1) => ⟨(a + 1, b, k - 1 - a - b), by have := a.2; have := b.2; simp only; omega⟩
      | (⟨a, b⟩, 2) => ⟨(a + 1, b, k - 1 - a - b), by have := a.2; have := b.2; simp only; omega⟩)
    (fun e => Sum.inl <| match e with
      | (j, 0) => ⟨(0, j, k - j), by have := j.2; simp only; omega⟩
      | (j, 1) => ⟨(j, 0, k - j), by have := j.2; simp only; omega⟩
      | (j, 2) => ⟨(j, k - j, 0), by have := j.2; simp only; omega⟩)
  tgt := Sum.elim
    (fun e => Sum.inl <| match e with
      | (⟨a, b⟩, 0) => ⟨(a, b, k - 1 - a - b + 1), by have := a.2; have := b.2; simp only; omega⟩
      | (⟨a, b⟩, 1) => ⟨(a, b, k - 1 - a - b + 1), by have := a.2; have := b.2; simp only; omega⟩
      | (⟨a, b⟩, 2) => ⟨(a, b + 1, k - 1 - a - b), by have := a.2; have := b.2; simp only; omega⟩)
    (fun e => Sum.inr e.2)
  w := Sum.elim (fun _ => 1 / 2) (fun _ => 1)
  w_nonneg := by rintro (_ | _) <;> norm_num
  t := Sum.inr
  t_inj := Sum.inr_injective

/-! ## 糸の数え上げ -/

/-- 名前が違えば 1。 -/
def ne3 (a b : Fin 3) : ℕ := if a = b then 0 else 1

lemma ne3_tri (a b c : Fin 3) : ne3 a c ≤ ne3 a b + ne3 b c := by
  revert a b c; decide

lemma path_le (g : ℕ → Fin 3) (m : ℕ) : ne3 (g 0) (g m) ≤ ∑ j ∈ range m, ne3 (g j) (g (j + 1)) := by
  induction m with
  | zero => simp [ne3]
  | succ m ih => rw [sum_range_succ]; exact (ne3_tri _ (g m) _).trans (by omega)

/-- 両端が `a`, `b` の糸が切れる回数。 -/
def str (a b : Fin 3) (g : ℕ → Fin 3) (m : ℕ) : ℕ :=
  ne3 (g 0) a + ∑ j ∈ range m, ne3 (g j) (g (j + 1)) + ne3 (g m) b

lemma str_ge_one {a b : Fin 3} (h : a ≠ b) (g m) : 1 ≤ str a b g m := by
  have h1 := path_le g m
  have h2 := ne3_tri a (g 0) b
  have h3 := ne3_tri (g 0) (g m) b
  have h4 : ne3 a (g 0) = ne3 (g 0) a := by simp [ne3, eq_comm]
  have h5 : ne3 a b = 1 := by simp [ne3, h]
  unfold str; omega

/-- 途中に第三の名前があれば2回以上切れる。 -/
lemma str_ge_two {a b c : Fin 3} (hca : c ≠ a) (hcb : c ≠ b) (g m) {j : ℕ} (hj : j ≤ m)
    (hg : g j = c) : 2 ≤ str a b g m := by
  have h1 := path_le g j
  have h2 := path_le (fun i => g (j + i)) (m - j)
  have h3 : ∑ i ∈ range m, ne3 (g i) (g (i + 1)) = ∑ i ∈ range j, ne3 (g i) (g (i + 1))
      + ∑ i ∈ range (m - j), ne3 (g (j + i)) (g (j + i + 1)) := by
    rw [← sum_range_add]; congr 2; omega
  have h4 := ne3_tri (g j) (g 0) a
  have h5 := ne3_tri (g j) (g m) b
  have h6 : ne3 (g j) (g 0) = ne3 (g 0) (g j) := by simp [ne3, eq_comm]
  have h7 : ne3 (g j) a = 1 := by simp [ne3, hg, hca]
  have h8 : ne3 (g j) b = 1 := by simp [ne3, hg, hcb]
  simp only [Nat.add_zero, Nat.add_sub_cancel' hj, ← Nat.add_assoc] at h2
  unfold str; omega

/-- p+q+r=k となる組が無い P,Q,R ⊂ {0..k} は、合わせて 2(k+1) 個以下。 -/
lemma card_triple (k : ℕ) (P Q R : Finset ℕ) (hP : P ⊆ range (k + 1)) (hQ : Q ⊆ range (k + 1))
    (hR : R ⊆ range (k + 1)) (h : ∀ p ∈ P, ∀ q ∈ Q, ∀ r ∈ R, p + q + r ≠ k) :
    #P + #Q + #R ≤ 2 * (k + 1) := by
  have cP := card_le_card hP
  have cQ := card_le_card hQ
  have cR := card_le_card hR
  rw [card_range] at cP cQ cR
  rcases P.eq_empty_or_nonempty with rfl | hne
  · simp; omega
  set p0 := P.min' hne with hp0
  have hp0P : p0 ∈ P := P.min'_mem hne
  have hp0k : p0 ≤ k := by have := hP hp0P; simp at this; omega
  have c1 : #P ≤ k + 1 - p0 := by
    have : P ⊆ Ico p0 (k + 1) := fun x hx => by
      have h1 := P.min'_le x hx
      have h2 := hP hx
      simp only [mem_range, mem_Ico] at *; omega
    simpa using card_le_card this
  -- Q' = Q ∩ [0,k-p0] と R は、r = k - p0 - q で重ならない
  have c2 : #Q ≤ #(Q.filter (· ≤ k - p0)) + p0 := by
    rw [← card_filter_add_card_filter_not (s := Q) (· ≤ k - p0)]
    have : Q.filter (fun x => ¬ x ≤ k - p0) ⊆ Ico (k - p0 + 1) (k + 1) := fun x hx => by
      have h2 := hQ (mem_filter.1 hx).1
      have h3 := (mem_filter.1 hx).2
      simp only [mem_range, mem_Ico] at *; omega
    have := card_le_card this
    simp only [Nat.card_Ico] at this
    omega
  have c3 : #(Q.filter (· ≤ k - p0)) + #R ≤ k + 1 := by
    have hinj : #((Q.filter (· ≤ k - p0)).image (fun q => k - p0 - q))
        = #(Q.filter (· ≤ k - p0)) := by
      apply card_image_of_injOn
      intro x hx y hy hxy
      simp only [coe_filter, Set.mem_ofPred_eq] at hx hy
      simp only at hxy; omega
    have hd : Disjoint ((Q.filter (· ≤ k - p0)).image (fun q => k - p0 - q)) R := by
      rw [disjoint_left]
      intro r hr hrR
      obtain ⟨q, hq, rfl⟩ := mem_image.1 hr
      obtain ⟨hq1, hq2⟩ := mem_filter.1 hq
      exact h p0 hp0P q hq1 _ hrR (by omega)
    rw [← hinj, ← card_union_of_disjoint hd, ← card_range (k + 1)]
    apply card_le_card
    apply union_subset _ hR
    intro r hr
    obtain ⟨q, hq, rfl⟩ := mem_image.1 hr
    simp only [mem_range]; omega
  omega

/-- 三角形の添字の足し直し。 -/
lemma tri_comm (k : ℕ) (F : ℕ → ℕ → ℕ) :
    ∑ a ∈ range k, ∑ b ∈ range (k - a), F a b = ∑ b ∈ range k, ∑ a ∈ range (k - b), F a b := by
  apply sum_comm'
  intro x y; simp only [mem_range]; omega

lemma tri_diag (k : ℕ) (F : ℕ → ℕ → ℕ) :
    ∑ a ∈ range k, ∑ b ∈ range (k - a), F a b
      = ∑ c ∈ range k, ∑ a ∈ range (k - c), F a (k - 1 - c - a) := by
  rw [← tri_comm k (fun a c => F a (k - 1 - c - a))]
  apply sum_congr rfl
  intro a ha
  rw [← sum_range_reflect]
  apply sum_congr rfl
  intro b hb
  simp only [mem_range] at ha hb
  congr 1; omega

/-- 費用の2倍を、自然数の和で書いたもの。 -/
def cost2 (k : ℕ) (f : ℕ → ℕ → ℕ → Fin 3) : ℕ :=
  ∑ a ∈ range k, ∑ b ∈ range (k - a),
    (ne3 (f a (b + 1) (k - 1 - a - b)) (f a b (k - 1 - a - b + 1))
      + ne3 (f (a + 1) b (k - 1 - a - b)) (f a b (k - 1 - a - b + 1))
      + ne3 (f (a + 1) b (k - 1 - a - b)) (f a (b + 1) (k - 1 - a - b)))
  + 2 * ∑ j ∈ range (k + 1), (ne3 (f 0 j (k - j)) 0 + ne3 (f j 0 (k - j)) 1 + ne3 (f j (k - j) 0) 2)

lemma ne3_comm (a b : Fin 3) : ne3 a b = ne3 b a := by simp [ne3, eq_comm]

/-- 費用は、3(k+1) 本の糸の切れる回数の和。 -/
lemma cost2_eq (k : ℕ) (f : ℕ → ℕ → ℕ → Fin 3) :
    cost2 k f = ∑ i ∈ range (k + 1), str 1 2 (fun j => f i j (k - i - j)) (k - i)
      + ∑ j ∈ range (k + 1), str 0 2 (fun i => f i j (k - j - i)) (k - j)
      + ∑ l ∈ range (k + 1), str 0 1 (fun i => f i (k - l - i) l) (k - l) := by
  have e1 : ∑ a ∈ range k, ∑ b ∈ range (k - a),
      ne3 (f a (b + 1) (k - 1 - a - b)) (f a b (k - 1 - a - b + 1))
      = ∑ i ∈ range (k + 1), ∑ j ∈ range (k - i), ne3 (f i j (k - i - j)) (f i (j + 1) (k - i - (j + 1))) := by
    rw [sum_range_succ]; simp only [Nat.sub_self, range_zero, sum_empty, add_zero]
    refine sum_congr rfl fun a ha => sum_congr rfl fun b hb => ?_
    simp only [mem_range] at ha hb
    rw [ne3_comm]; congr 2 <;> omega
  have e2 : ∑ a ∈ range k, ∑ b ∈ range (k - a),
      ne3 (f (a + 1) b (k - 1 - a - b)) (f a b (k - 1 - a - b + 1))
      = ∑ j ∈ range (k + 1), ∑ i ∈ range (k - j), ne3 (f i j (k - j - i)) (f (i + 1) j (k - j - (i + 1))) := by
    rw [tri_comm, sum_range_succ]; simp only [Nat.sub_self, range_zero, sum_empty, add_zero]
    refine sum_congr rfl fun a ha => sum_congr rfl fun b hb => ?_
    simp only [mem_range] at ha hb
    rw [ne3_comm]; congr 2 <;> omega
  have e3 : ∑ a ∈ range k, ∑ b ∈ range (k - a),
      ne3 (f (a + 1) b (k - 1 - a - b)) (f a (b + 1) (k - 1 - a - b))
      = ∑ l ∈ range (k + 1), ∑ i ∈ range (k - l), ne3 (f i (k - l - i) l) (f (i + 1) (k - l - (i + 1)) l) := by
    rw [tri_diag, sum_range_succ]; simp only [Nat.sub_self, range_zero, sum_empty, add_zero]
    refine sum_congr rfl fun a ha => sum_congr rfl fun b hb => ?_
    simp only [mem_range] at ha hb
    rw [ne3_comm]; congr 2 <;> omega
  have r : ∀ F : ℕ → ℕ, ∑ j ∈ range (k + 1), F (k - j) = ∑ j ∈ range (k + 1), F j := fun F => by
    have := sum_range_reflect F (k + 1); simpa using this
  have c1 : ∑ l ∈ range (k + 1), ne3 (f 0 (k - l) l) 0 = ∑ j ∈ range (k + 1), ne3 (f 0 j (k - j)) 0 := by
    rw [← r]; refine sum_congr rfl fun j hj => ?_
    simp only [mem_range] at hj
    rw [show k - (k - j) = j by omega]
  have c2 : ∑ l ∈ range (k + 1), ne3 (f (k - l) 0 l) 1 = ∑ j ∈ range (k + 1), ne3 (f j 0 (k - j)) 1 := by
    rw [← r]; refine sum_congr rfl fun j hj => ?_
    simp only [mem_range] at hj
    rw [show k - (k - j) = j by omega]
  have c3 : ∑ j ∈ range (k + 1), ne3 (f (k - j) j 0) 2 = ∑ j ∈ range (k + 1), ne3 (f j (k - j) 0) 2 := by
    rw [← r]; refine sum_congr rfl fun j hj => ?_
    simp only [mem_range] at hj
    rw [show k - (k - j) = j by omega]
  simp only [cost2, str, sum_add_distrib, Nat.sub_zero, Nat.sub_self]
  rw [e1, e2, e3, c1, c2, c3]; ring

/-- 下からの評価。 -/
theorem cost2_ge (k : ℕ) (f : ℕ → ℕ → ℕ → Fin 3) : 4 * (k + 1) ≤ cost2 k f := by
  classical
  set P := (range (k + 1)).filter fun i => ∀ j ≤ k - i, f i j (k - i - j) ≠ 0 with hP
  set Q := (range (k + 1)).filter fun j => ∀ i ≤ k - j, f i j (k - j - i) ≠ 1 with hQ
  set R := (range (k + 1)).filter fun l => ∀ i ≤ k - l, f i (k - l - i) l ≠ 2 with hR
  have hc := card_triple k P Q R (filter_subset _ _) (filter_subset _ _) (filter_subset _ _) (by
    intro p hp q hq r hr h
    have h1 := (mem_filter.1 hp).2 q (by omega)
    have h2 := (mem_filter.1 hq).2 p (by omega)
    have h3 := (mem_filter.1 hr).2 p (by omega)
    rw [show k - p - q = r by omega] at h1
    rw [show k - q - p = r by omega] at h2
    rw [show k - r - p = q by omega] at h3
    generalize f p q r = c at h1 h2 h3
    revert c; decide)
  have key : ∀ (s : ℕ → ℕ) (S : Finset ℕ), S ⊆ range (k + 1) →
      (∀ i ∈ range (k + 1), 1 ≤ s i) → (∀ i ∈ range (k + 1), i ∉ S → 2 ≤ s i) →
      2 * (k + 1) ≤ ∑ i ∈ range (k + 1), s i + #S := by
    intro s S hS h1 h2
    have : #S = ∑ i ∈ range (k + 1), if i ∈ S then 1 else 0 := by
      rw [← card_filter, filter_mem_eq_inter, inter_eq_right.2 hS]
    rw [this, ← sum_add_distrib]
    calc 2 * (k + 1) = ∑ _i ∈ range (k + 1), 2 := by simp [mul_comm]
      _ ≤ _ := sum_le_sum fun i hi => by
        by_cases hp : i ∈ S
        · have := h1 i hi; simp [hp]; omega
        · simpa [hp] using h2 i hi hp
  have k1 := key (fun i => str 1 2 (fun j => f i j (k - i - j)) (k - i)) P (filter_subset _ _)
    (fun i _ => str_ge_one (by decide) _ _) (by
      intro i hi h
      simp only [hP, mem_filter, hi, true_and, not_forall, not_not] at h
      obtain ⟨j, hj, h⟩ := h
      exact str_ge_two (c := 0) (by decide) (by decide) _ _ hj h)
  have k2 := key (fun j => str 0 2 (fun i => f i j (k - j - i)) (k - j)) Q (filter_subset _ _)
    (fun i _ => str_ge_one (by decide) _ _) (by
      intro i hi h
      simp only [hQ, mem_filter, hi, true_and, not_forall, not_not] at h
      obtain ⟨j, hj, h⟩ := h
      exact str_ge_two (c := 1) (by decide) (by decide) _ _ hj h)
  have k3 := key (fun l => str 0 1 (fun i => f i (k - l - i) l) (k - l)) R (filter_subset _ _)
    (fun i _ => str_ge_one (by decide) _ _) (by
      intro i hi h
      simp only [hR, mem_filter, hi, true_and, not_forall, not_not] at h
      obtain ⟨j, hj, h⟩ := h
      exact str_ge_two (c := 2) (by decide) (by decide) _ _ hj h)
  rw [cost2_eq]; omega

/-! ## 三方カットの値 -/

/-- 網目の点の分け方を、三つの自然数の関数に延ばす。 -/
def ext (k : ℕ) (f : (mesh k).V → Fin 3) (i j l : ℕ) : Fin 3 :=
  if h : i + j + l = k then f (Sum.inl ⟨(i, j, l), h⟩) else 0

lemma ext_eq (k : ℕ) (f : (mesh k).V → Fin 3) (i j l : ℕ) (h : i + j + l = k) :
    f (Sum.inl ⟨(i, j, l), h⟩) = ext k f i j l := by simp [ext, h]

lemma ne3_cast (a b : Fin 3) : (if a = b then (0 : ℝ) else 1) = (ne3 a b : ℝ) := by
  unfold ne3; split_ifs <;> simp

lemma cut_eq (k : ℕ) (f : (mesh k).V → Fin 3) (hf : ∀ a, f ((mesh k).t a) = a) :
    (mesh k).cut f = (cost2 k (ext k f) : ℝ) / 2 := by
  have hf' : ∀ a, f (Sum.inr a) = a := hf
  have h1 : ∀ F : ℕ → ℕ → ℕ, (∑ x : (Σ a : Fin k, Fin (k - a)), (F x.1 x.2 : ℝ))
      = ((∑ a ∈ range k, ∑ b ∈ range (k - a), F a b : ℕ) : ℝ) := by
    intro F
    rw [Fintype.sum_sigma]
    push_cast
    rw [← Fin.sum_univ_eq_sum_range (fun a => ∑ b ∈ range (k - a), (F a b : ℝ))]
    refine sum_congr rfl fun a _ => ?_
    exact Fin.sum_univ_eq_sum_range (fun b => (F a b : ℝ)) (k - a)
  have h2 : ∀ F : ℕ → ℕ, (∑ x : Fin (k + 1), (F x : ℝ)) = ((∑ a ∈ range (k + 1), F a : ℕ) : ℝ) := by
    intro F; push_cast; exact Fin.sum_univ_eq_sum_range (fun b => (F b : ℝ)) (k + 1)
  unfold Net.cut
  simp only [ne3_cast]
  change ∑ e : ((Σ a : Fin k, Fin (k - a)) × Fin 3) ⊕ (Fin (k + 1) × Fin 3), _ = _
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type, Fintype.sum_prod_type]
  simp only [Fin.sum_univ_three, mesh, Sum.elim_inl, Sum.elim_inr, hf', ext_eq]
  unfold cost2
  push_cast [← h1, ← h2]
  rw [add_div, sum_div, mul_div_assoc, mul_comm (2 : ℝ), div_mul_cancel₀ _ two_ne_zero]
  congr 1
  · exact sum_congr rfl fun x _ => by ring
  · exact sum_congr rfl fun x _ => by ring

/-- 内部を全部 A にした分け方。 -/
lemma cut_allA (k : ℕ) : (mesh k).cut (Sum.elim (fun _ => 0) id) = 2 * (k + 1) := by
  unfold Net.cut
  change ∑ e : ((Σ a : Fin k, Fin (k - a)) × Fin 3) ⊕ (Fin (k + 1) × Fin 3), _ = _
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type, Fintype.sum_prod_type]
  simp [Fin.sum_univ_three, mesh]
  ring

/-- **定理 1.** 一辺 k+1 点の網目では、三方カットの最小値はちょうど 2(k+1)。 -/
theorem triway_mesh (k : ℕ) : IsLeast (mesh k).cuts (2 * (k + 1)) := by
  refine ⟨⟨_, fun a => rfl, cut_allA k⟩, ?_⟩
  rintro c ⟨f, hf, rfl⟩
  rw [cut_eq k f hf]
  have := cost2_ge k (ext k f)
  have h : ((4 * (k + 1) : ℕ) : ℝ) ≤ cost2 k (ext k f) := by exact_mod_cast this
  push_cast at h; linarith

/-! ## 頂点6個の網のユークリッドの費用 -/

lemma norm_ge (z : ℂ) (p q : ℝ) (h : p ^ 2 + q ^ 2 = 1) : z.re * p + z.im * q ≤ ‖z‖ := by
  rw [Complex.norm_eq_sqrt_sq_add_sq]
  apply Real.le_sqrt_of_sq_le
  nlinarith [sq_nonneg (z.re * q - z.im * p)]

lemma norm_val (z : ℂ) (c : ℝ) (hc : 0 ≤ c) (h : z.re ^ 2 + z.im ^ 2 = c ^ 2) : ‖z‖ = c := by
  rw [Complex.norm_eq_sqrt_sq_add_sq, h, Real.sqrt_sq hc]

/-- 内側の3点 y0=(1,0,0), y1=(0,1,0), y2=(0,0,1) で書いた費用。 -/
noncomputable def len1 (y0 y1 y2 : ℂ) : ℝ :=
  1 / 2 * ‖y1 - y2‖ + 1 / 2 * ‖y0 - y2‖ + 1 / 2 * ‖y0 - y1‖
    + (‖y2 - corner 0‖ + ‖y2 - corner 1‖ + ‖y1 - corner 2‖)
    + (‖y1 - corner 0‖ + ‖y0 - corner 1‖ + ‖y0 - corner 2‖)

lemma len_mesh_one (x : (mesh 1).V → ℂ) (hx : ∀ a, x ((mesh 1).t a) = corner a) :
    (mesh 1).len x = len1 (x (Sum.inl ⟨(1, 0, 0), rfl⟩)) (x (Sum.inl ⟨(0, 1, 0), rfl⟩))
      (x (Sum.inl ⟨(0, 0, 1), rfl⟩)) := by
  have hx' : ∀ a, x (Sum.inr a) = corner a := hx
  unfold Net.len
  change ∑ e : ((Σ a : Fin 1, Fin (1 - a)) × Fin 3) ⊕ (Fin (1 + 1) × Fin 3), _ = _
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type, Fintype.sum_prod_type, Fintype.sum_sigma]
  have ha : ∀ F : Fin (1 - ((0 : Fin 1) : ℕ)) → ℝ, ∑ y, F y = F ⟨0, by decide⟩ :=
    fun F => Fin.sum_univ_one (M := ℝ) F
  have hb : ∀ F : Fin (1 + 1) → ℝ, ∑ y, F y = F 0 + F 1 := fun F => Fin.sum_univ_two F
  simp only [Fin.sum_univ_three, Fin.sum_univ_one, ha, hb, mesh, Sum.elim_inl,
    Sum.elim_inr, hx', len1, one_mul]
  rw [← add_assoc]
  rfl

lemma corner_eq : corner 0 = ⟨0, √3 / 3⟩ ∧ corner 1 = ⟨-1 / 2, -√3 / 6⟩
    ∧ corner 2 = ⟨1 / 2, -√3 / 6⟩ := by
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hi : 1 / √3 = √3 / 3 := by field_simp; linarith
  have hi2 : -1 / (2 * √3) = -√3 / 6 := by field_simp; linarith
  refine ⟨?_, ?_, ?_⟩ <;> simp only [corner, hi, hi2, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val]

/-- 点検: `corner` は一辺 1 の正三角形。 -/
lemma corner_dist (a b : Fin 3) (h : a ≠ b) : ‖corner a - corner b‖ = 1 := by
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  obtain ⟨k0, k1, k2⟩ := corner_eq
  apply norm_val _ _ zero_le_one
  fin_cases a <;> fin_cases b <;> first
    | exact absurd rfl h
    | (simp only [Fin.zero_eta, Fin.mk_one, Fin.reduceFinMk, k0, k1, k2, Complex.sub_re,
        Complex.sub_im]; nlinarith)

/-- 点検: W_1 の辺は9本。 -/
example : Fintype.card (mesh 1).ι = 9 := by
  change Fintype.card (((Σ a : Fin 1, Fin (1 - a)) × Fin 3) ⊕ (Fin (1 + 1) × Fin 3)) = 9
  decide

lemma len1_ge (y0 y1 y2 : ℂ) : 3 * (1 + √13) / 4 ≤ len1 y0 y1 y2 := by
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hs : √13 ^ 2 = 13 := Real.sq_sqrt (by norm_num)
  obtain ⟨k0, k1, k2⟩ := corner_eq
  unfold len1
  rw [k0, k1, k2]
  generalize √3 = t at *
  generalize √13 = s at *
  have a1 := norm_ge (y1 - y2) 1 0 (by norm_num)
  have a2 := norm_ge (y0 - y2) (1 / 2) (-t / 2) (by nlinarith)
  have a3 := norm_ge (y0 - y1) (-1 / 2) (-t / 2) (by nlinarith)
  have b1 := norm_ge (y1 - ⟨0, t / 3⟩) ((s - 3) / 8) (-t * (s + 1) / 8) (by ring_nf; rw [ht, hs]; ring)
  have b2 := norm_ge (y2 - ⟨0, t / 3⟩) (-(s - 3) / 8) (-t * (s + 1) / 8) (by ring_nf; rw [ht, hs]; ring)
  have b3 := norm_ge (y0 - ⟨-1 / 2, -t / 6⟩) (s / 4) (t / 4) (by ring_nf; rw [ht, hs]; ring)
  have b4 := norm_ge (y0 - ⟨1 / 2, -t / 6⟩) (-s / 4) (t / 4) (by ring_nf; rw [ht, hs]; ring)
  have b5 := norm_ge (y2 - ⟨-1 / 2, -t / 6⟩) ((s + 3) / 8) (t * (s - 1) / 8) (by ring_nf; rw [ht, hs]; ring)
  have b6 := norm_ge (y1 - ⟨1 / 2, -t / 6⟩) (-(s + 3) / 8) (t * (s - 1) / 8) (by ring_nf; rw [ht, hs]; ring)
  simp only [Complex.sub_re, Complex.sub_im] at a1 a2 a3 b1 b2 b3 b4 b5 b6
  have hts : t ^ 2 * s = 3 * s := by rw [ht]
  nlinarith [ht, hs]

/-- 費用を最小にする置き方。内側の3点は重心から r だけ離れる。 -/
lemma len1_opt : ∃ y0 y1 y2 : ℂ, len1 y0 y1 y2 = 3 * (1 + √13) / 4 := by
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hs : √13 ^ 2 = 13 := Real.sq_sqrt (by norm_num)
  have hs0 : (0 : ℝ) ≤ √13 := Real.sqrt_nonneg _
  have hs1 : √13 ≤ 4 := by nlinarith
  obtain ⟨k0, k1, k2⟩ := corner_eq
  unfold len1
  rw [k0, k1, k2]
  generalize √3 = t at *
  generalize √13 = s at *
  refine ⟨⟨0, -(t / 6 - t * s / 26)⟩, ⟨(1 / 4 - 3 * s / 52), (t / 6 - t * s / 26) / 2⟩,
    ⟨-(1 / 4 - 3 * s / 52), (t / 6 - t * s / 26) / 2⟩, ?_⟩
  rw [norm_val _ (1 / 2 - 3 * s / 26), norm_val _ (1 / 2 - 3 * s / 26),
    norm_val _ (1 / 2 - 3 * s / 26), norm_val _ (2 * s / 13), norm_val _ (2 * s / 13),
    norm_val _ (2 * s / 13), norm_val _ (2 * s / 13), norm_val _ (2 * s / 13),
    norm_val _ (2 * s / 13)]
  · ring
  all_goals first
    | linarith
    | (simp only [Complex.sub_re, Complex.sub_im]
       ring_nf <;> simp only [ht, hs] <;> ring)

/-- **定理 2.** 頂点6・辺9の網 W_1 では、ユークリッドの置き方の費用の最小値は 3(1+√13)/4。 -/
theorem euclid_mesh_one : IsLeast (mesh 1).lens (3 * (1 + √13) / 4) := by
  constructor
  · obtain ⟨y0, y1, y2, h⟩ := len1_opt
    let x : (mesh 1).V → ℂ :=
      Sum.elim (fun p => if p.1 = (1, 0, 0) then y0 else if p.1 = (0, 1, 0) then y1 else y2) corner
    exact ⟨x, fun a => rfl, (len_mesh_one x fun a => rfl).trans (by simpa [x] using h)⟩
  · rintro c ⟨x, hx, rfl⟩
    rw [len_mesh_one x hx]; exact len1_ge _ _ _

/-- W_1 の比の値。 -/
theorem ratio_mesh_one : (mesh 1).T / (mesh 1).E = 4 * (√13 - 1) / 9 := by
  rw [Net.T, Net.E, (triway_mesh 1).csInf_eq, euclid_mesh_one.csInf_eq]
  have hs : √13 ^ 2 = 13 := Real.sq_sqrt (by norm_num)
  have hs0 : (0 : ℝ) ≤ √13 := Real.sqrt_nonneg _
  rw [div_eq_div_iff (by positivity) (by norm_num)]
  push_cast; nlinarith

/-- **定理 3.** 「三方カット ≤ (2/√3)・ユークリッド」（星形が最悪）は成り立たない。 -/
theorem star_not_extremal : ¬ ∀ N : Net, N.T ≤ 2 / √3 * N.E := by
  intro h
  have h1 := h (mesh 1)
  rw [Net.T, Net.E, (triway_mesh 1).csInf_eq, euclid_mesh_one.csInf_eq] at h1
  have ht : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hi : 2 / √3 = 2 * √3 / 3 := by field_simp; linarith
  have b1 : √3 < 1.7321 := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have b2 : √13 < 3.6056 := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have b3 : (0 : ℝ) ≤ √3 := Real.sqrt_nonneg _
  have b4 : (0 : ℝ) ≤ √13 := Real.sqrt_nonneg _
  rw [hi] at h1
  push_cast at h1
  nlinarith [mul_nonneg (sub_nonneg.2 b1.le) (add_nonneg zero_le_one b4)]

end TriwayMesh

#print axioms TriwayMesh.triway_mesh
#print axioms TriwayMesh.euclid_mesh_one
#print axioms TriwayMesh.ratio_mesh_one
#print axioms TriwayMesh.star_not_extremal
