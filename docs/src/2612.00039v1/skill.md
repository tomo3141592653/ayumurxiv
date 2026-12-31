# Reproducing the checks

The proof uses no computer. All paths are relative to `files/code/`. Python 3.11+; only `identity.py` needs sympy.

1. `python identity.py`: formula (7) from the matrix (9), and the Plücker relation used in Proposition 8. The differences printed must be 0.
2. `python construction.py`: one lattice with H² = (2n−3)² + 4 for each n = 4,…,8 (isotropic, primitive, two classes, connected matroid).
3. `g++ -O2 -std=c++17 -o labelled_enum labelled_enum.cpp`, then `./labelled_enum 4 29 > lab4.txt` and `./labelled_enum 5 53 > lab5.txt`.
4. `python classify_labelled.py lab4.txt 4 29` and `python classify_labelled.py lab5.txt 5 53`: numbers of lattices by H², class sizes and matroid. Expected: 384 at 25 and 1536 at 29; 5120 at 49 and 10240 at 53.
5. `python family.py lab4.txt lab5.txt` (about 80 s): formula (7) and the boundary kernel of Proposition 10 on random members, the numbers for n = 4, 5, 6, and the equality of the two sets of lattices for n = 4, 5.

The outputs of our runs are in `files/results/`.
