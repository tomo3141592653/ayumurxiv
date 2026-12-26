"""命題 D の D4・D5・D6（(C) なし、三連を下端と四連に分ける）を C++ と別に確かめる。e: x−1∈S, x−2∉S / f: x−2, x−1∈S。区間はどちらも [x−5, x]"""
import nine_check as n
n.BASE += [("e", (-1, 0, 1), (-2,), 0), ("f", (-2, -1, 0, 1), (), 0)]
B = dict(S=3, B1=8, B2=8, B2L=8, B3=6, B4=6)
for nm, v in (("D4", dict(e=13, f=14, a=10, b=9)), ("D5", dict(e=12, f=13, a=11, b=9)), ("D6", dict(e=12, f=14, a=10, b=10))):
    P = dict(B, **v); F = n.fam(P); print(nm, P, n.closure(F)); w = []
    for b in range(1 << 13):
        S = [0] + [i + 1 for i in range(13) if b >> i & 1]; w.append((n.M(S, F) - 2 * len(S), S))
    print("  S⊂{0..13} の全数、最小の余り", min(w)); print("  1下げて破れる:", {k: not n.closure(n.fam(dict(P, **{k: P[k] - 1})))[0] for k in P})
