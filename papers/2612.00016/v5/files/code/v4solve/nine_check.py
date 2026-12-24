"""12/22 夜の組を C++ と別に確かめる。形は集合で書く: (名, S に要る高さ, S に無い高さ, 区間の上端, 値)。高さは x から、区間は [x−5, x+上端]。
使い方: nine_check.py closure | lower | brute N | rand 個数 種"""
import sys, random
BASE = [("S", (0,), (), -1), ("B1", (0, 1), (-1,), 0), ("B2", (0, 2), (-1, 1), 1), ("B2L", (-1, 0, 2), (1,), 1), ("B3", (0, 3), (-1, 1, 2), 2),
        ("B4", (0, 4), (1, 2, 3), 3), ("C", (0, 1, 2), (), 1), ("a", (-2, 0, 1), (-1,), 0), ("b", (-3, 0, 1), (-1, -2), 0), ("c1", (-1, 0, 1), (), 0)]
P15 = dict(S=3, B1=8, B2=8, B2L=8, B3=6, B4=6, C=15, a=10, b=9)
P14 = dict(P15, C=14, c1=12)
def fam(v): return [(n, need, forb, top, v[n]) for n, need, forb, top in BASE if v.get(n)]
def closure(F, theta=2):
    """掃く向きは下から上。r[k] = 最適(高さ<=h-1-k まで) − 最適(高さ<=h-1)、k=0..9。高さ h を見るとき、h が最高の送り手である実例（区間の上端 h−1）を足す"""
    L = 10; start = ((0,) * L, (0,) * 6); best = {start: 0}; par = {start: None}; todo = [start]
    while todo:
        nxt = []
        for s in todo:
            r, bits = s; b = best[s]
            for a in (0, 1):
                gain = 0
                if a:
                    has = lambda t: t == 0 or bits[-t - 1]          # t<0: 高さ h+t
                    for n, need, forb, top, v in F:
                        g = max(need); assert g == top + 1
                        if all(has(t - g) for t in need) and not any(has(t - g) for t in forb): gain = max(gain, r[5 + g] + v)
                val = b + gain - theta * a
                # 次: 最適(<=h-1) が gain 増える。r'[0]=0 は「高さ h まで」。r'[1] は gain を足した後の「h−1 まで」なので 0。k>=1 は r'[k+1]=r[k]−gain
                t = ((0, 0) + tuple(z - gain for z in r[1:L - 1]), (a,) + bits[:5])
                if val < 0:
                    S = [a]; q = s
                    while par[q]: q, x = par[q]; S.append(x)
                    S = S[::-1]; T = [i for i, x in enumerate(S) if x]; return False, len(best), [i - T[0] for i in T]
                if t not in best or val < best[t]: best[t] = val; par[t] = (s, a); nxt.append(t)
        todo = nxt
    return True, len(best), min(best.values())
def M(S, F):
    """定義どおり: 実例を全部並べ、重ならない区間の値の和の最大"""
    T = set(S); I = {}
    for x in S:
        for n, need, forb, top, v in F:
            if all(x + t in T for t in need) and not any(x + t in T for t in forb): I.setdefault(x + top, []).append((x - 5, v))
    best = {}; cur = 0; lo = min(S) - 7
    for h in range(lo, max(S) + 1):
        for l, v in I.get(h, ()): cur = max(cur, best.get(l - 1, 0) + v)
        best[h] = cur
    return cur
if __name__ == "__main__":
    m = sys.argv[1]
    for nm, P in (("(C)=15 の組", P15), ("(C)=14 と三連の短い区間 12 の組", P14)):
        F = fam(P)
        if m == "closure": print(nm, P, closure(F))
        if m == "lower":
            for k in P: print(nm, k, "を", P[k] - 1, "に →", closure(fam(dict(P, **{k: P[k] - 1}))))
        if m == "brute":
            N = int(sys.argv[2]); w = []
            for b in range(1 << N): 
                S = [0] + [i + 1 for i in range(N) if b >> i & 1]; w.append((M(S, F) - 2 * len(S), S))
            print(nm, "S⊂{0..%d}" % N, len(w), "通り、最小の余り", min(w))
        if m == "rand":
            R = random.Random(int(sys.argv[3])); w = min((M(S, F) - 2 * len(S), len(S)) for S in ([i for i in range(R.randint(10, 60)) if R.random() < p] or [0] for p in (R.uniform(.2, .95) for _ in range(int(sys.argv[2])))))
            print(nm, "無作為", sys.argv[2], "最小の余りと |S|", w)
