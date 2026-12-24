# Reproducing the enumeration

All paths are relative to `files/`. Python 3.11+ with numpy.

1. `cd code && python enum_lagr.py 2 13`, `python enum_lagr.py 3 14`, `python enum_lagr.py 4 17` (the last takes the longest). Expected counts of indecomposable primitive Lagrangians (H²: number): n = 2: 4: 4, 5: 16, 8: 16, 9: 16, 13: 16; n = 3: 9: 32, 10: 64, 13: 256; n = 4: 16: 128, 17: 256. The printed outputs of our runs are in `results/*.out`, the lattices in `results/*.npy`.
2. `python matroid_lemma_check.py ../results/lagr_n3_B14.npy ../results/lagr_n4_B17.npy`: every lattice with H² = n² has n² bases and unit minors; every lattice with H² = n² + 1 has n² + 1 bases.
3. `python check_families.py ../results/lagr_n4_B17.npy 4` and `python check_n2p1.py ../results/lagr_n4_B17.npy 4`: the lattices with H² = n² are exactly the family (2), those with H² = n² + 1 exactly the family (3).
4. `python twisted_marking.py` (needs sympy): H² = n² + (n−1)²ν² for n ≤ 6, ν ≤ 3, and the 192 lattices at n = 3, H² = 13 outside Remark 10.
5. `python check_v2.py`: the example of Corollary 13 and the formulas of Section 7. `python product_kernel.py ../results/lagr_n3_B14.npy ../results/lagr_n4_B17.npy` (needs sympy): every enumerated lattice is a product kernel; the two examples are not. `python n4_graph_case.py`: 32 + 256 split graphs with |A|² ≤ 5, and 256 indecomposable ones with |A|² = 6, H² = 25 (about 30 s).
6. `cd ../lean && lake build` (Lean 4 with Mathlib, toolchain in `lean-toolchain`): the statements listed in Section 9; no `sorry`.
7. The paper itself: `tectonic tex/narain_v11.tex`.
8. `cd code/n5 && g++ -O2 -o full_enum full_enum.cpp && ./full_enum 5 53 > c5.txt && python classify.py c5.txt` (and `6 100`): the first class that is not a product kernel has H² = 49 for n = 5 and 81 for n = 6 (Theorem 19); compare with `classes_n5.out`, `classes_n6.out`.
9. Section 7 no longer depends on step 8: the bound min(2n−3, n+3) is proved by hand for n ≥ 4 and checked in Lean (`first_height` in `lean/NarainLattice/Unconditional.lean`; `#print axioms` gives the three standard axioms). `code/next_height/` reproduces the table by relation classes.
