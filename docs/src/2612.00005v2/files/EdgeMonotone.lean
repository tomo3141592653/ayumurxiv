import Mathlib.Combinatorics.SimpleGraph.Connectivity.Subgraph

/-!
# 辺を減らすと「S を含む連結集合の数」は増えない（予想51の極小2連結グラフへの還元）

`H ≤ G`（`H` は `G` の辺の一部だけを持つ、同じ頂点のグラフ）なら、`H` で誘導部分グラフとして
連結な集合は `G` でも連結。よって `S` を含む連結集合の数は `H` のほうが多くない。
予想51の下界は位数と `|S|` だけで決まるので、辺を除いても2連結のままのグラフについては、
辺を除き切った極小2連結グラフで示せば足りる。
-/

open SimpleGraph

namespace EdgeMonotone

variable {V : Type*} {G H : SimpleGraph V}

theorem induce_connected_mono (hle : H ≤ G) {T : Set V} (hc : (H.induce T).Connected) :
    (G.induce T).Connected := by
  have hhom : (H.induce T) ≤ (G.induce T) := fun a b h => hle h
  exact hc.mono hhom

open Classical in
theorem card_mono [Fintype V] (hle : H ≤ G) (S : Finset V) :
    (Finset.univ.filter (fun T : Finset V => S ⊆ T ∧ (H.induce (T : Set V)).Connected)).card ≤
    (Finset.univ.filter (fun T : Finset V => S ⊆ T ∧ (G.induce (T : Set V)).Connected)).card := by
  apply Finset.card_le_card
  intro T hT
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hT ⊢
  exact ⟨hT.1, induce_connected_mono hle hT.2⟩

end EdgeMonotone

