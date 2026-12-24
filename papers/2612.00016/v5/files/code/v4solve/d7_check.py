"""みつごの問い（e ≤ 11 で通る組）: D7〜D9 と、e=8・(C)=14 の D10・D11。C++（d13b, d13c）と別の閉包と全数で"""
import sys, nine_check as n
n.BASE += [("e", (-1, 0, 1), (-2,), 0), ("f", (-2, -1, 0, 1), (), 0)]
B = dict(S=3, B1=8, B2=8, B2L=8, B3=6, B4=6)
T = dict(D7=dict(e=9, f=14, a=14, b=10), D8=dict(e=11, f=14, a=12, b=10), D9=dict(e=11, f=14, a=13, b=9), D10=dict(C=14, e=8, f=12, a=10, b=9), D11=dict(C=14, e=8, f=10, a=10, b=12))
for nm in sys.argv[1:]:
    P = dict(B, **T[nm]); F = n.fam(P); w = min((n.M(S, F) - 2 * len(S), S) for S in ([0] + [i + 1 for i in range(12) if b >> i & 1] for b in range(1 << 12)))
    print(nm, P, n.closure(F), "S⊂{0..12} 最小", w, "1下げても通る値:", [k for k in P if n.closure(n.fam(dict(P, **{k: P[k] - 1})))[0]], flush=True)
    if nm in ("D10", "D11"):
        for k in ("e",): P.pop(k); print("  e を外す:", n.closure(n.fam(P)), "1下げても通る値:", [k for k in P if n.closure(n.fam(dict(P, **{k: P[k] - 1})))[0]], flush=True)
