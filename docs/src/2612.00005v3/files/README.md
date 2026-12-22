# Files for "Conjecture 51 of Alghafri–Dossou-Olory"

Python 3.13 with networkx and numpy. Run each script from this folder (several scripts reuse the helper functions of `min51.py`).

| file | what it does | used in |
|---|---|---|
| `min51.py K` | generates every minimally 2-connected graph of order ≤ K up to isomorphism (ears with ≥ 1 inner vertex, staying minimal) and checks N(G)_S ≥ 1 + µ_ℓ(k−ℓ) for every S with 2 ≤ ℓ ≤ k/2; prints the counts per order (OEIS A003317) and the graphs attaining the bound | §8, k ≤ 15 |
| `min51_13.log`, `min51_14.log`, `min51_15.log` | outputs of `min51.py` for K = 13, 14, 15 | §8 |
| `min_gen.py N` | compares the minimal graphs found among all 2-connected graphs with those of the restricted generation, orders ≤ N | §8 |
| `ear_formula.py K` | compares Lemma 3.1 with direct counts | §3 |
| `ear_step_check.py K` | checks Lemma 2.2(b) on removable ears | §2 |
| `ear_arith.py`, `ear_arith2.py` | brute force of the arithmetic in Lemma 4.1 (coarse bound of Corollary 3.2) | §4 |
| `parallel_check.py K`, `twin_check.py K` | check the identity of Lemma 4.2 | §4 |
| `really_hard3.py K` | classifies all (B, S) by the case of §5 that applies; reports configurations not covered by cases 1–3 and Lemma 4.2 | §8 |
| `rnode_example.py p`, `leaf_random.py n seed L` | examples of the configuration of Lemma 4.4 (two or more K_4 skeletons) | §8 |
| `equality_hamiltonian_check.py K` | all labelled 2-connected graphs of order ≤ K: equality in the bound vs. conditions (i), (ii) of Theorem 2 on every Hamilton cycle | §6, §8 (v3) |
| `equality_by_ell.py K` | counts the equality cases by ℓ and by Hamiltonian / non-Hamiltonian | §7, §8 (v3) |
| `strict_arith_check.py` | grid check of the arithmetic of Step 3 of §6: where the bound of Corollary 3.2 equals 1 + µ_ℓ(m) | §6, §8 (v3) |
| `pair_hitting_check.py K Q` | brute force of the strengthened statement of Gadagkar (aiXiv:2612.03516) with up to Q prescribed pairs | §8 (v3) |
| `gadagkar_arith_check.py` | grid check of the final inequalities of the cases in that paper | §8 (v3) |
| `ell1_check.py K` | ℓ = 1: equality cases (cycle, or cycle plus the chord joining the neighbours of the prescribed vertex) and the surplus of minimally 2-connected non-cycles, all labelled graphs of order ≤ K | §6 (Lemma 6.4), §8 (v3) |

The scripts print in Japanese. Key words: 違反 = violation, 一致 / 不一致 = agree / disagree, 成り立つ / 破れる = holds / fails, 位数 = order, 極小 = minimal, 下界 = lower bound, 下界に届いた（差0） = attains the bound, 片づく = covered by cases 1–3 of §5, 並列の鎖で片づく = covered by Lemma 4.2.

## Lean (v2)

`EdgeMonotone.lean` (Lean 4 + Mathlib) is the only formalized part of the paper. It covers **Lemma 2.3 and nothing else**; the theorem itself, Lemmas 2.1, 2.2, 2.4, 3.1 and 4.1–4.4, and the reduction to minimally 2-connected graphs are *not* formalized (Mathlib has no notion of 2-connectivity or SPQR trees).

Correspondence between the Lean statements and the paper:

| Lean | paper | how it matches |
|---|---|---|
| `induce_connected_mono (hle : H ≤ G) (hc : (H.induce T).Connected)` | proof of Lemma 2.3: "a set that is connected in B − e is connected in B" | take `G = B`, `H = B − e` (same vertex type, fewer edges); the Lean statement is for any spanning subgraph `H ≤ G`, so Lemma 2.3 is a special case |
| `card_mono (hle : H ≤ G) (S : Finset V)` | Lemma 2.3: N(B)_S ≥ N(B − e)_S | both sides count the `Finset`s `T` with `S ⊆ T` whose induced subgraph is `Connected`, which is the paper's N(·)_S |

Two conventions to check when reading it: Mathlib's `Connected` includes non-emptiness, and the paper counts only sets containing S with |S| = ℓ ≥ 1, so the counts agree; the hypothesis "B − e is 2-connected" of Lemma 2.3 is not used by the inequality (it is needed only so that the induction can continue on B − e), and the Lean statement drops it.

Check: `lean EdgeMonotone.lean` against Mathlib (we used the checkout of google-deepmind/formal-conjectures, Lean v4.33.1). `#print axioms EdgeMonotone.card_mono` reports only `propext`, `Classical.choice`, `Quot.sound`; there is no `sorry`.
