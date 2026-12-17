# Reproducing the computations

The Code and data folder has the layout of our working directory: programs and logs in `code/`, and `cB_word17s.txt`, `ld_c3_15.out` and `lemmas.md` at the top. Run everything from the top folder. Python 3.11 or later with `highspy`, `ortools` 9.12 and `numpy`; C with `gcc -O2`. The logs are in Japanese where they print words ("届く" = reached, "届かない" = not reached, "破れ" = violations, "最大" = maximum).

## §3, W ≤ (3/2)D on all short words

```
gcc -O2 -o code/d2check code/d2check.c
for n in 23 24 25 26 27 28 29 30; do code/d2check $n | tail -3; done
```
One run per length n. The last line of each run reports the number of violations (0) and the maximum of D_2 − (D_0 + D_1) over all words of length n and both choices of the B-charged down (0). Our output is `code/d2check.txt`.

## §4, T(7) = 67

```
gcc -O2 -o code/tsolve_p code/tsolve.c
code/tsolve_p 6 42                     # T(2), ..., T(6) = 2, 5, 14, 29, 42
bash code/run_t7p.sh                   # six parts for H = 7, L = 53, 55, ..., 67
```
The arguments are the target height, the largest length, and optionally the number of parts, the part, and the first length. Each line of `code/t7p_<id>.err` reads `H=7 L=… 届かない nodes=…` or `届く`. For L ≤ 65 no part reaches 7; at L = 67 five parts print a play to `code/t7p_<id>.txt`.

Independent check against a brute-force search (no detour aggregation, no pruning):
```
bash code/run_brute_check.sh 1 42 10   # each L: brute force in 10 parts, merged, compared with tsolve.c -DCOUNT
```
Each line of `code/brute_check.txt` reads `L=… R=… N行… 一致 窪みの補題成立 数える版の警告0行 …秒`: 一致 means the first-arrival counts agree for every (h, t), 窪みの補題成立 means the dip bound held at every node, and the warnings count detours outside {m, …, m²} or of weight 0. On 10 cores L = 40 takes about 14 minutes and L = 42 about 54 minutes. The last line, `L=42 R=6`, confirms T(6) = 42 without tsolve.c.

## §5, the local certificate (second choice of Theorem 5.2)

```
python code/localdual.py 4 --i1v=3 --noRD --noP --pair8 --run3 --q4 --tri --tv=14 --pv=8,8,7 --r3v=16 --q4v=8 --q1noL
python code/exactcheck.py localdual_R4_i1v=3_noRD_noP_pair8_run3_q4_tri_tv=14_pv=8-8-7_r3v=16_q4v=8_q1noL.json
python code/verifydual.py localdual_R4_i1v=3_noRD_noP_pair8_run3_q4_tri_tv=14_pv=8-8-7_r3v=16_q4v=8_q1noL.json
```
`localdual.py` writes the certificate as JSON (our copy is in `code/`); `exactcheck.py` prints the minimum share per sender in exact integer arithmetic (≥ 2).

## §6, the inequality (S)

```
python code/check_S_typeIIfree.py 2 20000      # Proposition 6.1: random words (seed, count)
python code/check_S_typeII.py                   # Propositions 6.2 and 6.3 on all collected words (*.txt, code/*.txt)
python code/check_S_typeII_tools.py 0 20000     # Lemmas G, H, S at every height
python code/anneal_S_typeII.py 5 1 120000       # more hard words with T_2 ∩ [x−6, x−2] = {x−5} (Q, seed, iterations)
```
`check_S_typeII.py` prints the minima of the left-hand side per case and the number of violations of each claim (keys `FAIL_…`); there are none.

## Appendix A, the 17-head

```
python code/direct_cpsat_17.py check1          # the CP-SAT model against a direct implementation
python code/direct_cpsat_17.py check2          # against exhaustive enumeration on small intervals
sh code/run_cpsat_17_cases.sh                  # band sum ≤ 16 is infeasible: F = 30, 36, 40, and F = 44 by the last down L = 334..337
python code/enum_cpsat_17.py 36 17 3000 14000  # statement (3): all words with F = 36 and band sum ≤ 17
```
