import TasakiThermo.Basic

/-!
# 状態の「差」への順序の拡張

キャンセル則により、`X ≺ Y` は `(X + Z) ≺ (Y + Z)` と同値になる。
この形で `u ≼ v` を、状態の差 `u = x - y ∈ D` 全体に拡張する。
-/

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (L : LYSpace V)

/-- 拡張された順序 `u ≼ v`: ある状態 `z` を足すと `≺` になる。 -/
def Le (u v : V) : Prop := ∃ z ∈ L.C, L.rel (u + z) (v + z)

/-- 状態の差で書けるベクトル全体 -/
def InD (u : V) : Prop := ∃ x ∈ L.C, ∃ y ∈ L.C, u = x - y

variable {L}

lemma InD.add {u v : V} (hu : L.InD u) (hv : L.InD v) : L.InD (u + v) := by
  obtain ⟨x, hx, y, hy, rfl⟩ := hu
  obtain ⟨x', hx', y', hy', rfl⟩ := hv
  exact ⟨x + x', L.C_add hx hx', y + y', L.C_add hy hy', by abel⟩

lemma InD.neg {u : V} (hu : L.InD u) : L.InD (-u) := by
  obtain ⟨x, hx, y, hy, rfl⟩ := hu
  exact ⟨y, hy, x, hx, by abel⟩

lemma InD.sub {u v : V} (hu : L.InD u) (hv : L.InD v) : L.InD (u - v) := by
  rw [sub_eq_add_neg]; exact hu.add hv.neg

lemma InD.smul {u : V} (hu : L.InD u) (r : ℝ) : L.InD (r • u) := by
  obtain ⟨x, hx, y, hy, rfl⟩ := hu
  rcases lt_trichotomy r 0 with hr | rfl | hr
  · exact ⟨(-r) • y, L.C_smul (by linarith) hy, (-r) • x, L.C_smul (by linarith) hx, by module⟩
  · exact ⟨x, hx, x, hx, by simp⟩
  · exact ⟨r • x, L.C_smul hr hx, r • y, L.C_smul hr hy, by module⟩

lemma InD.of_mem {x : V} (hx : x ∈ L.C) : L.InD x := ⟨x + x, L.C_add hx hx, x, hx, by abel⟩

lemma Le.of_rel {x y : V} (h : L.rel x y) : L.Le x y :=
  ⟨x, (L.rel_mem h).1, L.rel_add h (L.rel_refl (L.rel_mem h).1)⟩

lemma le_iff_rel {x y : V} (hx : x ∈ L.C) (hy : y ∈ L.C) : L.Le x y ↔ L.rel x y :=
  ⟨fun ⟨z, hz, h⟩ => L.cancel hx hy hz h, Le.of_rel⟩

lemma Le.refl {u : V} (hu : L.InD u) : L.Le u u := by
  obtain ⟨x, hx, y, hy, rfl⟩ := hu
  refine ⟨y, hy, ?_⟩
  have : x - y + y = x := by abel
  rw [this]; exact L.rel_refl hx

lemma Le.trans {u v w : V} (h₁ : L.Le u v) (h₂ : L.Le v w) : L.Le u w := by
  obtain ⟨z₁, hz₁, h₁⟩ := h₁
  obtain ⟨z₂, hz₂, h₂⟩ := h₂
  refine ⟨z₁ + z₂, L.C_add hz₁ hz₂, ?_⟩
  have a := L.rel_add h₁ (L.rel_refl hz₂)
  have b := L.rel_add h₂ (L.rel_refl hz₁)
  have e1 : v + z₁ + z₂ = v + z₂ + z₁ := by abel
  rw [e1] at a
  have := L.rel_trans a b
  convert this using 1 <;> abel

lemma Le.add {u v u' v' : V} (h : L.Le u v) (h' : L.Le u' v') : L.Le (u + u') (v + v') := by
  obtain ⟨z₁, hz₁, h₁⟩ := h
  obtain ⟨z₂, hz₂, h₂⟩ := h'
  refine ⟨z₁ + z₂, L.C_add hz₁ hz₂, ?_⟩
  have := L.rel_add h₁ h₂
  convert this using 1 <;> abel

lemma Le.smul {t : ℝ} (ht : 0 < t) {u v : V} (h : L.Le u v) : L.Le (t • u) (t • v) := by
  obtain ⟨z, hz, h⟩ := h
  refine ⟨t • z, L.C_smul ht hz, ?_⟩
  have := L.rel_smul ht h
  convert this using 1 <;> module

lemma Le.size_eq {u v : V} (h : L.Le u v) : L.size u = L.size v := by
  obtain ⟨z, hz, h⟩ := h
  have := L.rel_size h
  simpa using this

lemma Le.sub_right {u v : V} (h : L.Le u v) {w : V} (hw : L.InD w) :
    L.Le (u - w) (v - w) := by
  have := h.add (Le.refl hw.neg)
  simpa [sub_eq_add_neg] using this

lemma Le.add_right {u v : V} (h : L.Le u v) {w : V} (hw : L.InD w) :
    L.Le (u + w) (v + w) := h.add (Le.refl hw)

lemma Le.of_add_right {u v w : V} (hw : L.InD w) (h : L.Le (u + w) (v + w)) : L.Le u v := by
  have := h.add (Le.refl hw.neg)
  simpa using this

/-- 比較仮説の拡張: 同じ大きさの差の間には必ず順序がつく。 -/
lemma Le.total {u v : V} (hu : L.InD u) (hv : L.InD v) (hs : L.size u = L.size v) :
    L.Le u v ∨ L.Le v u := by
  obtain ⟨x, hx, y, hy, rfl⟩ := hu
  obtain ⟨x', hx', y', hy', rfl⟩ := hv
  have hs' : L.size (x + y') = L.size (x' + y) := by
    simp only [map_sub, map_add] at hs ⊢; linarith
  have hz := L.C_add hy hy'
  rcases L.comparison (L.C_add hx hy') (L.C_add hx' hy) hs' with h | h
  · left; refine ⟨y + y', hz, ?_⟩
    convert h using 1 <;> abel
  · right; refine ⟨y + y', hz, ?_⟩
    convert h using 1 <;> abel

/-- 安定性（A6）の拡張: アルキメデス性。 -/
lemma Le.arch {u v w : V} (hu : L.InD u) (hv : L.InD v) (hw : L.InD w) (ε : ℕ → ℝ)
    (hε : ∀ n, 0 < ε n) (hlim : Filter.Tendsto ε Filter.atTop (nhds 0))
    (h : ∀ n, L.Le (u + ε n • w) v) : L.Le u v := by
  obtain ⟨x, hx, y, hy, rfl⟩ := hu
  obtain ⟨x', hx', y', hy', rfl⟩ := hv
  obtain ⟨w₁, hw₁, w₂, hw₂, rfl⟩ := hw
  have key : ∀ n, L.rel (x + y' + ε n • w₁) (x' + y + ε n • w₂) := by
    intro n
    obtain ⟨z, hz, hr⟩ := h n
    have hc : y + y' + ε n • w₂ ∈ L.C :=
      L.C_add (L.C_add hy hy') (L.C_smul (hε n) hw₂)
    have a := L.rel_add hr (L.rel_refl hc)
    have hA : x + y' + ε n • w₁ ∈ L.C := L.C_add (L.C_add hx hy') (L.C_smul (hε n) hw₁)
    have hB : x' + y + ε n • w₂ ∈ L.C := L.C_add (L.C_add hx' hy) (L.C_smul (hε n) hw₂)
    refine L.cancel hA hB hz ?_
    convert a using 1 <;> module
  have := L.stability (x := x + y') (y := x' + y) (z₀ := w₁) (z₁ := w₂) ε (L.C_add hx hy') (L.C_add hx' hy) hw₁ hw₂ hε hlim key
  refine ⟨y + y', L.C_add hy hy', ?_⟩
  convert this using 1 <;> abel

end LYSpace
