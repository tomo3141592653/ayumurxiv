import TasakiThermo.Extend

/-!
# エントロピーの構成（Lieb–Yngvason の Lemma 2.1–2.3, Theorem 2.2）

基準点 `a ≺≺ b`（`a ≺ b` だが `b ≺ a` ではない）を取り、`d = b - a` とする。
大きさ 0 の差 `h` に対して `φ(h) = sup {λ | λ d ≼ h}` と置くと `φ` は線型で、
`h ≼ h' ↔ φ h ≤ φ h'` となる。これが（大きさで補正した）エントロピーになる。
-/

open Filter Topology

namespace LYSpace

variable {V : Type*} [AddCommGroup V] [Module ℝ V] (L : LYSpace V)

/-- 基準点の組: `a ≺≺ b`。 -/
structure IsRef (a b : V) : Prop where
  ha : a ∈ L.C
  hb : b ∈ L.C
  hab : L.rel a b
  hba : ¬ L.rel b a

namespace IsRef

variable {L} {a b : V} (R : L.IsRef a b)
include R

lemma inD_d : L.InD (b - a) := ⟨b, R.hb, a, R.ha, rfl⟩

lemma inD_zero : L.InD (0 : V) := by simpa using R.inD_d.sub R.inD_d

lemma size_d : L.size (b - a) = 0 := by
  rw [map_sub, L.rel_size R.hab, sub_self]

lemma d_nonneg : L.Le 0 (b - a) := ⟨a, R.ha, by simpa using R.hab⟩

lemma d_not_le : ¬ L.Le (b - a) 0 := by
  intro h
  have := h.add_right (LYSpace.InD.of_mem R.ha)
  simp only [sub_add_cancel, zero_add] at this
  exact R.hba ((le_iff_rel R.hb R.ha).1 this)

lemma lam_le_iff (l m : ℝ) : L.Le (l • (b - a)) (m • (b - a)) ↔ l ≤ m := by
  constructor
  · intro h
    by_contra hlt
    push_neg at hlt
    have h1 := h.sub_right (R.inD_d.smul m)
    have h2 : L.Le ((l - m) • (b - a)) 0 := by
      have e1 : l • (b - a) - m • (b - a) = (l - m) • (b - a) := by module
      have e2 : m • (b - a) - m • (b - a) = 0 := sub_self _
      rwa [e1, e2] at h1
    have h3 := h2.smul (inv_pos.2 (sub_pos.2 hlt))
    have e : (l - m)⁻¹ • (l - m) • (b - a) = b - a := by
      rw [smul_smul, inv_mul_cancel₀ (ne_of_gt (sub_pos.2 hlt)), one_smul]
    rw [e, smul_zero] at h3
    exact R.d_not_le h3
  · intro h
    rcases h.eq_or_lt with rfl | hlt
    · exact Le.refl (R.inD_d.smul _)
    · have h1 := R.d_nonneg.smul (sub_pos.2 hlt)
      have h2 := h1.add_right (R.inD_d.smul l)
      have e1 : (m - l) • (0 : V) + l • (b - a) = l • (b - a) := by simp
      have e2 : (m - l) • (b - a) + l • (b - a) = m • (b - a) := by module
      rwa [e1, e2] at h2

lemma le_mono {l l' : ℝ} {h : V} (hl : L.Le (l • (b - a)) h) (hll : l' ≤ l) :
    L.Le (l' • (b - a)) h :=
  ((R.lam_le_iff l' l).2 hll).trans hl

lemma nonempty {h : V} (hh : L.InD h) (hs : L.size h = 0) :
    ∃ l : ℝ, L.Le (l • (b - a)) h := by
  by_contra hno
  push_neg at hno
  have key : ∀ n : ℕ, L.Le (((1 : ℝ) / ((n : ℝ) + 1)) • h) (-(b - a)) := by
    intro n
    have hT := Le.total (R.inD_d.smul (-((n : ℝ) + 1))) hh (by simp [R.size_d, hs])
    rcases hT with h1 | h1
    · exact absurd h1 (hno _)
    · have h2 := h1.smul (show (0 : ℝ) < 1 / ((n : ℝ) + 1) by positivity)
      have e : (1 / ((n : ℝ) + 1)) • ((-((n : ℝ) + 1)) • (b - a)) = -(b - a) := by
        rw [smul_smul]
        have : (1 / ((n : ℝ) + 1)) * (-((n : ℝ) + 1)) = -1 := by field_simp
        rw [this]; simp
      rwa [e] at h2
  have h0 : L.Le 0 (-(b - a)) :=
    Le.arch (u := 0) (w := h) R.inD_zero R.inD_d.neg hh (fun n => 1 / ((n : ℝ) + 1))
      (fun n => by positivity) tendsto_one_div_add_atTop_nhds_zero_nat
      (fun n => by simpa using key n)
  have := h0.add_right R.inD_d
  simp only [neg_add_cancel, zero_add] at this
  exact R.d_not_le this

lemma bdd {h : V} (hh : L.InD h) (hs : L.size h = 0) :
    ∃ B : ℝ, ∀ l : ℝ, L.Le (l • (b - a)) h → l ≤ B := by
  by_contra hno
  push_neg at hno
  have key : ∀ n : ℕ, L.Le (b - a) (((1 : ℝ) / ((n : ℝ) + 1)) • h) := by
    intro n
    obtain ⟨l, hl, hlt⟩ := hno ((n : ℝ) + 1)
    have h1 := R.le_mono hl hlt.le
    have h2 := h1.smul (show (0 : ℝ) < 1 / ((n : ℝ) + 1) by positivity)
    have e : (1 / ((n : ℝ) + 1)) • (((n : ℝ) + 1) • (b - a)) = b - a := by
      rw [smul_smul, one_div, inv_mul_cancel₀ (by positivity), one_smul]
    rwa [e] at h2
  have h0 : L.Le (b - a) 0 := by
    refine Le.arch (u := b - a) (w := -h) (v := 0) R.inD_d R.inD_zero hh.neg
      (fun n => 1 / ((n : ℝ) + 1)) (fun n => by positivity)
      tendsto_one_div_add_atTop_nhds_zero_nat (fun n => ?_)
    have h1 := (key n).sub_right (hh.smul (1 / ((n : ℝ) + 1)))
    have e1 : b - a + (1 / ((n : ℝ) + 1)) • (-h) = b - a - (1 / ((n : ℝ) + 1)) • h := by module
    rw [e1]
    simpa using h1
  exact R.d_not_le h0

end IsRef

/-- 基準点 `a, b` に関するエントロピー関数（大きさ 0 の差の上で）。 -/
noncomputable def phi (a b h : V) : ℝ := sSup {l : ℝ | L.Le (l • (b - a)) h}

namespace IsRef

variable {L} {a b : V} (R : L.IsRef a b)
include R

/-- Lemma 2.3: `φ h` は `φ h • d ∼ h` を満たす。 -/
lemma phi_spec {h : V} (hh : L.InD h) (hs : L.size h = 0) :
    L.Le (L.phi a b h • (b - a)) h ∧ L.Le h (L.phi a b h • (b - a)) := by
  obtain ⟨l0, hl0⟩ := R.nonempty hh hs
  obtain ⟨B, hB⟩ := R.bdd hh hs
  set S : Set ℝ := {l : ℝ | L.Le (l • (b - a)) h} with hS
  have hne : S.Nonempty := ⟨l0, hl0⟩
  have hbdd : BddAbove S := ⟨B, fun l hl => hB l hl⟩
  show L.Le (sSup S • (b - a)) h ∧ L.Le h (sSup S • (b - a))
  constructor
  · refine Le.arch (u := sSup S • (b - a)) (w := -(b - a)) (R.inD_d.smul _) hh R.inD_d.neg
      (fun n => 1 / ((n : ℝ) + 1)) (fun n => by positivity)
      tendsto_one_div_add_atTop_nhds_zero_nat (fun n => ?_)
    have hpos : (0 : ℝ) < 1 / ((n : ℝ) + 1) := by positivity
    have hlt : sSup S - 1 / ((n : ℝ) + 1) < sSup S := by linarith
    obtain ⟨l, hl, hll⟩ := exists_lt_of_lt_csSup hne hlt
    have h1 := R.le_mono hl hll.le
    have e : sSup S • (b - a) + (1 / ((n : ℝ) + 1)) • (-(b - a))
        = (sSup S - 1 / ((n : ℝ) + 1)) • (b - a) := by module
    rw [e]; exact h1
  · refine Le.arch (u := h) (w := -(b - a)) hh (R.inD_d.smul _) R.inD_d.neg
      (fun n => 1 / ((n : ℝ) + 1)) (fun n => by positivity)
      tendsto_one_div_add_atTop_nhds_zero_nat (fun n => ?_)
    have hpos : (0 : ℝ) < 1 / ((n : ℝ) + 1) := by positivity
    have hnot : sSup S + 1 / ((n : ℝ) + 1) ∉ S := fun hm => by
      have := le_csSup hbdd hm; linarith
    have htot := Le.total (R.inD_d.smul (sSup S + 1 / ((n : ℝ) + 1))) hh
      (by simp [R.size_d, hs])
    have h1 : L.Le h ((sSup S + 1 / ((n : ℝ) + 1)) • (b - a)) := htot.resolve_left hnot
    have h2 := h1.sub_right (R.inD_d.smul (1 / ((n : ℝ) + 1)))
    have e : (sSup S + 1 / ((n : ℝ) + 1)) • (b - a) - (1 / ((n : ℝ) + 1)) • (b - a)
        = sSup S • (b - a) := by module
    have e2 : h + (1 / ((n : ℝ) + 1)) • (-(b - a)) = h - (1 / ((n : ℝ) + 1)) • (b - a) := by
      module
    rw [e2]; rw [e] at h2; exact h2

lemma phi_le_iff {h h' : V} (hh : L.InD h) (hs : L.size h = 0) (hh' : L.InD h')
    (hs' : L.size h' = 0) : L.Le h h' ↔ L.phi a b h ≤ L.phi a b h' := by
  obtain ⟨p1, p2⟩ := R.phi_spec hh hs
  obtain ⟨q1, q2⟩ := R.phi_spec hh' hs'
  constructor
  · intro h1
    exact (R.lam_le_iff _ _).1 ((p1.trans (h1)).trans q2)
  · intro h1
    exact (p2.trans ((R.lam_le_iff _ _).2 h1)).trans q1

lemma phi_add {h h' : V} (hh : L.InD h) (hs : L.size h = 0) (hh' : L.InD h')
    (hs' : L.size h' = 0) : L.phi a b (h + h') = L.phi a b h + L.phi a b h' := by
  obtain ⟨p1, p2⟩ := R.phi_spec hh hs
  obtain ⟨q1, q2⟩ := R.phi_spec hh' hs'
  obtain ⟨r1, r2⟩ := R.phi_spec (hh.add hh') (by simp [hs, hs'])
  have e : (L.phi a b h + L.phi a b h') • (b - a)
      = L.phi a b h • (b - a) + L.phi a b h' • (b - a) := add_smul _ _ _
  apply le_antisymm
  · exact (R.lam_le_iff _ _).1 (by rw [e]; exact r1.trans (p2.add q2))
  · exact (R.lam_le_iff _ _).1 (by rw [e]; exact (p1.add q1).trans r2)

lemma phi_smul {t : ℝ} (ht : 0 < t) {h : V} (hh : L.InD h) (hs : L.size h = 0) :
    L.phi a b (t • h) = t * L.phi a b h := by
  obtain ⟨p1, p2⟩ := R.phi_spec hh hs
  obtain ⟨r1, r2⟩ := R.phi_spec (hh.smul t) (by simp [hs])
  have e : (t * L.phi a b h) • (b - a) = t • (L.phi a b h • (b - a)) := mul_smul _ _ _
  apply le_antisymm
  · exact (R.lam_le_iff _ _).1 (by rw [e]; exact r1.trans (p2.smul ht))
  · exact (R.lam_le_iff _ _).1 (by rw [e]; exact (p1.smul ht).trans r2)

end IsRef

end LYSpace
