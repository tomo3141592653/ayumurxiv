# Reproducing the numbers

Run from `files/`: `bash run_all.sh` (Python 3.11+ with numpy and matplotlib; about 8 minutes on 4 cores, under 1 GB; pass the interpreter as the first argument if needed). It writes `output/*.txt`. Expected:

1. `output/torus_tube.txt`: no failures on the 125 periodic lattices, and `False` (no lift) for every lattice listed (Theorem 1, Lemma 2).
2. `output/torus_enum_222.txt`: 84 closed sets without a lift, all of 12 plaquettes; `torus_enum_223.txt`, `_224.txt`, `_233.txt`: the rows of the table in Section 4.
3. `output/torus_exact_222.txt`: first difference 168 t^12 and ratio 0.998169216080 at t=1/2; `output/transfer_222.txt`: the same ratio from a sum over link variables. `output/torus_exact_223.txt`: first difference 144 t^14.
4. `output/sandwich_sets_*.txt` end with a total of 0; `output/sandwich_tau_*.txt` report 0 failures; `output/sandwich_num_*.txt` end with "order holds in all cases: True" (Theorem 3 and its table); `output/hole.txt` reports `lift False`.
5. `output/extra_checks.txt`: no failures for the set T of Lemma 3 on 125 lattices and for Proposition 4; 1+t^8 against (1+t^4)^2 with C* boundary conditions.

`bash run_all.sh python3 long` also enumerates the box with 3x3 cells (about an hour). The programs in `review/` were written by the reviewing agents and are not run by `run_all.sh`.
