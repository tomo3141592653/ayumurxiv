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

## Version 4: the reduction with eight inequalities (for Theorem 5.2 of version 5 see the last section)

```
python code/dp_reduction/dp_closure.py     # exhaustive state exploration
python code/dp_reduction/brute_sets.py 17  # M(S) from the definition for all S ⊂ {0..16} with 0 ∈ S
python code/dp_reduction/witness.py        # the sets S of the table in §5.3
python code/dp_reduction/lp_check.py 3000  # LP minimum of Σf on random S (needs scipy)
python code/dp_reduction/eps_check.py      # lowering a value by 1/100: first periodic set with M(S) < 2|S| (prints k, |S|, slack at the theorem's values, slack after lowering)
```
`dp_closure.py` prints `(m, n)` per line: m is the minimum over all reached states of Q − 2·(number of senders) and n the number of states; `None` means that a negative value was reached, i.e. the reduction fails. The first line (the values of Theorem 5.2) must read `(0, 65740)`; the next seven lines (one value lowered by 1) read `None`, and the last (`s=2`) reads `(0, 8083)`. `brute_sets.py` prints the smallest M(S) − 2|S| and a set attaining it, first for the values of the theorem (0 at [0, 3, 6]) and then with each value lowered by 1 ("を1下げる" = lowered by 1). `witness.py` prints, for each lowered value, a set S with M(S) < 2|S| ("詰め込みの最大" = M(S); "破れない" = no failure). Our outputs are `code/dp_reduction/*.txt`.

## §5.2 and the comparison in §5.3: the local certificate of version 2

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

## Version 5: Theorem 5.2 with nine inequalities, and the six computer-assisted inequalities

```
python3 code/v5/witness9.py          # 9 s: the exploration (52,958 states with four bits, 62,158 with six), the table of §5.3, all S ⊂ {0..15}
python3 code/v5/variants.py          # §5.4
python3 code/v5/data_min.py code/v4solve/ledger.tsv    # needs numpy; about 3 minutes
```

(a9), (q11), (b10) (about 4, 93 and 54 minutes on one core; each output file ends with a line "下限 K 以上", lower bound ≥ K):
```
cd code/last2/back
g++ -O3 -march=native -o hs5 hs.cpp; g++ -O3 -march=native -DLOH=-6 -o hs6 hs.cpp; g++ -O3 -march=native -DLOH=-7 -o hs7 hs.cpp
./run_all.sh ./hs5 -5 -2,0,1 -1 9 a9_new; ./run_all.sh ./hs6 -6 -2,0,1 -1 11 q11_new 2 1; ./run_all.sh ./hs7 -7 -3,0,1 -1,-2 10 b10_new 2 1
python3 summary.py a9_new -5 -2,0,1 -1 9; python3 summary.py q11_new -6 -2,0,1 -1 11; python3 summary.py b10_new -7 -3,0,1 -1,-2 10
```
`summary.py` prints 証明側: 全部そろった ("complete") when every pair (Q, order) is present with the stated hypothesis and target. The hash in the first line of each output depends on the compiler; the stored outputs were made with the binaries named in code/last2/proof.md §4.

(C) and (f) (44 hours and 0.4 hours in total): code/c/proof.md §7 and code/c/back/run_all.sh. (B_1°): code/b1/proof.md §5 (`BIN=./back1_v6 ./run_all.sh 8 out.txt 3`, 18 minutes on 3 cores). (B_2): code/b2/proof.md §5.

## Version 6: the second program for (C), (f), (a9), (q11), (b10)

```
cd code/second
g++ -O3 -march=native -o ws_v2 src_v2/ws.cpp -lpthread; g++ -O3 -march=native -o ws_v4 src_v4/ws.cpp -lpthread
./ws_v4 -5 -2,0,1 -1 - 1 9 bits=22 path          # one pair: LO, senders, not senders, Q, order, K; less than a minute
python3 summary.py a9 9 compare                   # counts the stored outputs and compares them with those of the first program
python3 summary.py f 12 compare; python3 summary.py b10 10 compare; python3 summary.py q11 11 compare; python3 summary.py C 14 compare
```
`run_all.py` skips every pair whose output exists. To repeat the runs, move `out/` away first:
```
mv out out_stored
WS=./ws_v2 SRC=src_v2 python3 run_all.py a9 9 26      # about 3 minutes
WS=./ws_v2 SRC=src_v2 python3 run_all.py f 12 26      # 5 minutes
WS=./ws_v2 SRC=src_v2 python3 run_all.py b10 10 26    # 11 minutes
WS=./ws_v2 SRC=src_v2 python3 run_all.py q11 11 27    # 17 minutes
WS=./ws_v4 SRC=src_v4 python3 run_all.py C 14 26      # 3.1 hours
```
The third argument is the logarithm of the number of entries (16 bytes each) of the memory table: 26 means 1 GB. A smaller table changes only the time. The options of the program are listed in `runMain` of `ws.cpp`.

Real words, and a version made too strong (the first line must report 切れた 0, "cut 0"):
```
cp ws_v4 ws
./ws guide -5 0,1,2 - pool.txt bits=20
./mut.sh pool.txt 6
```
