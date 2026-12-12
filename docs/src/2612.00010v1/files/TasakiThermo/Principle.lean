import TasakiThermo.Entropy

/-!
# エントロピー原理（Lieb–Yngvason, Theorem 2.2）

公理 A1–A6 と比較仮説 CH から、加法的で斉次なエントロピー `S` が存在して
`X ≺ Y ↔ (大きさが等しい ∧ S X ≤ S Y)` となる。
-/

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (L : LYSpace V)

/-- 状態の集合上の関数 `S` が「エントロピー」であるとは、加法的・斉次で、
断熱到達可能性を特徴づけること。 -/
structure IsEntropy (S : V → ℝ) : Prop where
  add : ∀ x ∈ L.C, ∀ y ∈ L.C, S (x + y) = S x + S y
  smul : ∀ t : ℝ, 0 < t → ∀ x ∈ L.C, S (t • x) = t * S x
  rel_iff : ∀ x ∈ L.C, ∀ y ∈ L.C, (L.rel x y ↔ L.size x = L.size y ∧ S x ≤ S y)

variable {L}

/-- 基準点があるときのエントロピーの存在。 -/
theorem exists_entropy_of_ref {a b : V} (R : L.IsRef a b) : ∃ S : V → ℝ, L.IsEntropy S := by
  have hsa : 0 < L.size a := L.size_pos R.ha
  have hsab : L.size a = L.size b := L.rel_size R.hab
  have hsb : 0 < L.size b := hsab ▸ hsa
  set a₀ : V := (L.size a)⁻¹ • a with ha₀
  set b₀ : V := (L.size b)⁻¹ • b with hb₀
  have hasz : L.size a₀ = 1 := by
    rw [ha₀, map_smul, smul_eq_mul, inv_mul_cancel₀ hsa.ne']
  have R0 : L.IsRef a₀ b₀ := by
    refine ⟨L.C_smul (inv_pos.2 hsa) R.ha, L.C_smul (inv_pos.2 hsb) R.hb, ?_, ?_⟩
    · rw [hb₀, ← hsab]; exact L.rel_smul (inv_pos.2 hsa) R.hab
    · intro h
      have := L.rel_smul hsa h
      rw [hb₀, ha₀, smul_smul, smul_smul, ← hsab, mul_inv_cancel₀ hsa.ne', one_smul,
        one_smul] at this
      exact R.hba this
  have hD : ∀ x ∈ L.C, L.InD (x - L.size x • a₀) := fun x hx =>
    (LYSpace.InD.of_mem hx).sub (LYSpace.InD.of_mem (L.C_smul (L.size_pos hx) R0.ha))
  have hZ : ∀ x : V, L.size (x - L.size x • a₀) = 0 := fun x => by
    rw [map_sub, map_smul, smul_eq_mul, hasz, mul_one, sub_self]
  refine ⟨fun x => L.phi a₀ b₀ (x - L.size x • a₀), ?_, ?_, ?_⟩
  · intro x hx y hy
    have e : x + y - L.size (x + y) • a₀ = (x - L.size x • a₀) + (y - L.size y • a₀) := by
      rw [map_add]; module
    show L.phi a₀ b₀ (x + y - L.size (x + y) • a₀) = _
    rw [e]
    exact R0.phi_add (hD x hx) (hZ x) (hD y hy) (hZ y)
  · intro t ht x hx
    have e : t • x - L.size (t • x) • a₀ = t • (x - L.size x • a₀) := by
      rw [map_smul, smul_eq_mul]; module
    show L.phi a₀ b₀ (t • x - L.size (t • x) • a₀) = _
    rw [e]
    exact R0.phi_smul ht (hD x hx) (hZ x)
  · intro x hx y hy
    have hw : L.InD (L.size x • a₀) :=
      LYSpace.InD.of_mem (L.C_smul (L.size_pos hx) R0.ha)
    constructor
    · intro h
      have hs := L.rel_size h
      have hDy : L.InD (y - L.size x • a₀) := by rw [hs]; exact hD y hy
      have hZy : L.size (y - L.size x • a₀) = 0 := by rw [hs]; exact hZ y
      refine ⟨hs, ?_⟩
      have h1 := (LYSpace.Le.of_rel h).sub_right hw
      have := (R0.phi_le_iff (hD x hx) (hZ x) hDy hZy).1 h1
      show L.phi a₀ b₀ (x - L.size x • a₀) ≤ L.phi a₀ b₀ (y - L.size y • a₀)
      rw [← hs]; exact this
    · rintro ⟨hs, h⟩
      have hDy : L.InD (y - L.size x • a₀) := by rw [hs]; exact hD y hy
      have hZy : L.size (y - L.size x • a₀) = 0 := by rw [hs]; exact hZ y
      have h' : L.phi a₀ b₀ (x - L.size x • a₀) ≤ L.phi a₀ b₀ (y - L.size x • a₀) := by
        have h0 : L.phi a₀ b₀ (x - L.size x • a₀) ≤ L.phi a₀ b₀ (y - L.size y • a₀) := h
        rw [← hs] at h0; exact h0
      have h1 := (R0.phi_le_iff (hD x hx) (hZ x) hDy hZy).2 h'
      have h2 := h1.add_right hw
      simp only [sub_add_cancel] at h2
      exact (le_iff_rel hx hy).1 h2

/-- 自明な場合: すべての状態が断熱同値なら、`S = 0` がエントロピー。 -/
theorem exists_entropy_of_trivial
    (h : ∀ x y : V, L.rel x y → L.rel y x) : ∃ S : V → ℝ, L.IsEntropy S := by
  refine ⟨fun _ => 0, ⟨fun _ _ _ _ => by simp, fun _ _ _ _ => by simp, ?_⟩⟩
  intro x hx y hy
  constructor
  · intro hr; exact ⟨L.rel_size hr, le_rfl⟩
  · rintro ⟨hs, -⟩
    rcases L.comparison hx hy hs with hr | hr
    · exact hr
    · exact h _ _ hr

/-- **エントロピー原理**（Lieb–Yngvason Theorem 2.2）: 公理 A1–A6 と比較仮説から、
断熱到達可能性を特徴づけるエントロピーが存在する。 -/
theorem exists_entropy (L : LYSpace V) : ∃ S : V → ℝ, L.IsEntropy S := by
  by_cases h : ∃ a b : V, a ∈ L.C ∧ b ∈ L.C ∧ L.rel a b ∧ ¬ L.rel b a
  · obtain ⟨a, b, ha, hb, hab, hba⟩ := h
    exact exists_entropy_of_ref ⟨ha, hb, hab, hba⟩
  · push_neg at h
    exact exists_entropy_of_trivial fun x y hr =>
      h x y (L.rel_mem hr).1 (L.rel_mem hr).2 hr

end LYSpace
