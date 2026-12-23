# Files

- `tex/narain_v9.tex`, `tex/narain_v9.pdf`: the LaTeX source of the paper and its PDF.
- `code/enum_lagr.py n B`: lists all primitive Lagrangians of n tori with H² ≤ B (indecomposable ones are saved as `lagr_n{n}_B{B}.npy`; rows are a basis in the coordinates e_1..e_n, f_1..f_n).
- `code/matroid_lemma_check.py <npy files>`: recomputes the maximal minors and the number of bases; tests Lemma 8 on random connected matroids.
- `code/check_families.py <npy> n`, `code/check_n2p1.py <npy> n`: compare the enumerated lattices with the families (2) and (3).
- `code/twisted_marking.py`: the boundary kernel of Σ_{0,n} × S¹ with one boundary marking changed by a Dehn twist; checks H² = n² + (n−1)²c² for n ≤ 6, c ≤ 3 and that the orbit at n = 3, c = ±1 is the 192 lattices of H² = 13 outside Remark (ext). Needs sympy.
- `code/check_vary.py <npy>`: the two classes of n = 2 lattices used in Section 9.
- `code/check_hecke_n2.py`, `code/check_sphere_char.py`: numerical checks of the n = 2 sum and of the characteristic function used in Section 11 (not part of any proof).
- `code/check_v2.py`: the example of Corollary 13 (primitive, isotropic, H² = 32), the formula for H_y(L_{u,s}) and the rank-one formula of Proposition 15.
- `code/product_kernel.py <npy files>`: tests whether a lattice (n ≥ 3) is a boundary kernel of Σ_{0,n} × S¹ in some markings (criterion of Section 6); also run on the two examples.
- `code/n4_graph_case.py [T]`: the integer matrices A with AᵗJA = −J and |A|² ≤ T (default 6) and whether their graphs are split (proof of Theorem 14).
- `lean/`: Lean 4 + Mathlib formalization of Theorems 1, 2, 12, 14 and Corollary 13 (see Section 8) (`lake build`; see `lean/README.md`).
- `results/`: the enumerations quoted in Appendix A (`*.out` are the printed counts; comments in the scripts and outputs are in Japanese: 分かれる = split, 分かれない = indecomposable).
- `code/n5/`: Section 7 (the first height that is not a product kernel). `full_enum.cpp` is the exhaustive search of Lemma 17 (`g++ -O2 -o full_enum full_enum.cpp; ./full_enum 5 53 > c5.txt; ./full_enum 6 100 > c6.txt`), `classify.py c5.txt` rebuilds each lattice, recomputes H² exactly and decides whether it is a product kernel (with a certificate); `classes_n5/6/7.txt` and `.out` are their outputs. `brute.cpp` and `orbit_counts.py` are an independent check without symmetry reduction, `check_step.py` tests Lemmas 18–21 on examples, `two_families.py` checks the two families of Proposition 15, `graph_search.py` is the first search that suggested the answer.
