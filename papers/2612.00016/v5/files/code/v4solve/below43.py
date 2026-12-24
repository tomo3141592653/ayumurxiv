"""補題 II と合わせて 4/3 より下に行くための帰着の確かめ（pack.hpp と別の書き方）。M(S) ≥ θ1|S| を状態の閉包で決める。
形はどれも弱い形: B2・B3・B4 は間なし（B2・B3 は x−1∉S も）、T013・T014 は間なし、S と C は無条件、B2L は x−1,x,x+2 ∈ S, x+1 ∉ S で区間 [x−5,x+1]。"""
import sys
from collections import deque
from fractions import Fraction as Fr
def closure(V, th, cap=10**6):
    th = Fr(th); D = th.denominator; T = th.numerator; V = {k: v * D for k, v in V.items()}
    s0 = (0,) * 6, (0,) * 9; best = {s0: 0}; par = {s0: None}; todo = deque([s0])
    while todo:
        k = todo.popleft(); m, d = k
        for a in (0, 1):
            z = 0
            if a:
                z = d[4] + V["s"]; g = next((i + 1 for i in range(4) if m[i]), 0)
                if g == 1:
                    if not m[1]: z = max(z, d[5] + V["b1"])
                    else: z = max(z, d[6] + V["c"])
                if g == 2: z = max(z, d[6] + (V.get("b2L", -9**9) if m[2] else V["b2"]))
                if g == 3 and not m[3]: z = max(z, d[7] + V["b3"])
                if g == 4: z = max(z, d[8] + V["b4"])
                if g == 2 and m[2] and "t013" in V: z = max(z, d[7] + V["t013"])
                if g == 3 and m[3] and "t014" in V: z = max(z, d[8] + V["t014"])
                z = max(z, 0)
            v = best[k] + z - T * a
            if v < 0:
                b = [a]
                while par[k]: k, x = par[k]; b.append(x)
                b = b[::-1]; o = b.index(1); return False, len(best), [i - o for i, t in enumerate(b) if t]
            n = ((a,) + m[:5], (0,) + tuple(t - z for t in d[:8]))
            if n not in best or v < best[n]: best[n] = v; par[n] = (k, a); todo.append(n)
            if len(best) > cap: return None, len(best), []
    return True, len(best), []
DATA = dict(s=3, b1=10, b2=9, b3=7, b4=9, c=17, b2L=28, t013=29, t014=15)
c_of = lambda t: (2 + 9 * Fr(t)) / (1 + 7 * Fr(t))
if __name__ == "__main__":
    for name, V, th in [("7本 9,8,6,6,15,T013=12", dict(s=3, b1=9, b2=8, b3=6, b4=6, c=15, t013=12), 2), ("データの最小", DATA, Fr(25, 12)), ("データの最小", DATA, Fr(13, 6)), ("データの最小", DATA, Fr(11, 5))]:
        print(name, "θ1 =", th, closure(V, th), "c =", c_of(th), float(c_of(th)), flush=True)
    for k in ("s", "b1", "b2", "b3", "b4", "c", "t013", "t014"):          # θ1 = 25/12 に最低いくつ要るか（ほかはデータの最小）
        W = dict(DATA); 
        while W[k] > 0:
            W[k] -= 1; r = closure(W, Fr(25, 12))
            if r[0] is not True: break
        print("θ1 = 25/12 に要る", k, "≥", W[k] + 1, r[1:] if r[0] is not True else "", flush=True)
