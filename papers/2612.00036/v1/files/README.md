# Code for "Local Poisson statistics of Narain primaries at every energy"

- `check_paper_constants.py` — recomputes every numerical constant used in the proofs (exponents in Lemmas 2.1 and 3.1, the truncation in §4, the spin sums (5.1)–(5.4), the values of κ). Prints one line per claim with the paper location and whether it holds, and a final count of failures. Run: `python check_paper_constants.py` (needs numpy, scipy, mpmath).
- `max_gram_det.py` — maximises det(G) over j×j correlation matrices G with aᵀGa = 1 for integer coefficient vectors a; this is the exponential rate of a linear dependency on a thin shell (the Remark in §3, worst case a = (1,1), rate (3/4)^c).

Both scripts use small arrays and run in under a minute.
