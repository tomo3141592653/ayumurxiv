# Reproduction files for "The error term of Σφ(⌊n/k⌋) is Ω±(n log log n)"

- `lemma_F_rigorous.py` — exact rational computation of the bounds C_F ≤ 0.2593 and C'_F ≤ 0.1061 (Lemmas 5–6), of π_1000 and ζ(5), and of the two brackets in §5. Standard library only. Run: `python3 lemma_F_rigorous.py` (a few minutes).
- `lemma_F_rigorous.out` — its output (bounds per range of b, totals, constants, brackets).
- `check_density.py`, `check_density_shift.py` — numerical checks of the mean-value formula (Lemma 4) for n = Qt and n = Qt − 1.
