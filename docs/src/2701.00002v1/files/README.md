# Files

- `code/check_seeds.py` — numpy/scipy, about 15 s. Part 2 checks the identity of Theorem 4.1, (1)⇒(2): on 40 random networks with four terminals and a fixed tree metric, the least cost of placing the bulk vertices at tree vertices equals the weighted sum of minimum cuts (exhaustive search; largest difference printed). Part 3 prints the star and triangle values √3 and 3/2 at the equilateral triangle. Part 1 (state counts of free fields) is not used in the paper.
- `code/check_stabilizer.py` — numpy, about 1 s. Checks Steps 1–3 of the proof of Theorem 5.1 on small graph states with p = 2, 3: constant modulus on the stabilizer group, the cocycle being a product of local factors, and the local permutation taking the conjugate of two copies to two copies.

Comments in the code are in Japanese. Both programs are checks, not parts of the proofs.
- `code/check_markov_gap.py` — numpy, about a minute. For the star with weights 1, 1, 2 (a random pure state in D × D × D²), prints the mean of (S_R − I)/log₂D and the largest eigenvalue of the reflected density matrix for D = 4, 8, 16, 24 (Proposition 6.2; the limits are 0.559 and 0.7205).
