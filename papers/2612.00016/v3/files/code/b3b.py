"""(B₃) Case B（s_y < d_x）を機械で確かめる（Type II なし [x−7, x+3]、x+1, x+2 ∉ T₁）。目標 Σ_{x−5}^{x+2} c ≥ K（値 7）。

y = x+3。W = [s_y, d_x)（x+1 から、高さ ≤ x+1、d_x − 1 は x±1）、post = [d_x, d_y]（d_x, x−1, x, … , d_y は x+3）。
窓の和: Σ_{[s_y, d_y+1)} (u − (x+1)) = −1。
下り: W の下りは時刻 > s_y ≥ f_{x+1} なので x−1 以下も Lemma F′ で D₂ でない。x+1, x+2 は T₁ でも T₂ でもないので D₂ なし、
 x の D₂ は d_x だけ。よって W・post の d_x, d_y 以外の下りは全部単位（払われなければ 4）。post の下りは 1 と数える（弱いが健全）。
下界: ILP（s_y より前、L_k = x+2−k、T = s_y は L_1、要求は W の下りの証人と s_x）＋ W ＋ post、
      I1（時刻 ≤ d_x の [x−5, x−1] で 4）＋ W の x, x+1 の単位 ＋ post。
python3 b3b.py K MAXD MAXP"""
import sys, itertools, functools
from ladder_ilp import solve
K = int(sys.argv[1]) if len(sys.argv) > 1 else 7
MAXD = int(sys.argv[2]) if len(sys.argv) > 2 else 4
MAXP = int(sys.argv[3]) if len(sys.argv) > 3 else 2
MAXREQ = 3

@functools.lru_cache(None)
def before(reqs):
    if not reqs: return 0
    r = solve(list(reqs), zero=(1, 2), H=7, Hmin=1, count=range(1, 8), fresh=True)
    return r[0] if r[0] is not None else 99

def Wwords():
    out = []
    def rec(seq, downs):
        h = seq[-1]
        if abs(h) == 1 and (len(seq) >= 1):
            if not (len(seq) == 1 and h != 1): out.append(tuple(seq))
        for dh in (1, -1):
            nh = h + dh
            if nh > 1: continue
            nd = downs + (dh < 0)
            if nd > MAXD: continue
            rec(seq + [nh], nd)
    rec([1], 0)
    return [w for w in out if w[-1] in (1, -1)]

def posts():
    # d_x+2 は x（0）から d_y（3、次は下り）まで。高さ ≤ 4（d_y < f_{x+5}）、余分な下り ≤ MAXP（d_y は除く）
    out = []
    def rec(seq, downs):
        h = seq[-1]
        if h == 3: out.append(tuple(seq))   # ここを d_y とする
        if len(seq) > 30: return
        for dh in (1, -1):
            nh = h + dh
            if nh > 4 or nh < -5: continue
            nd = downs + (dh < 0)
            if nd > MAXP: continue
            rec(seq + [nh], nd)
    rec([0], 0)
    return [(0, -1) + p for p in out]   # d_x, d_x+1 を前に

def opts(full, L, P):
    """full = W + post。W の下り（位置 < L）と post の下り（d_x = L、d_y = 末尾 を除く）の選択肢。"""
    res = []
    for i in range(len(full) - 1):
        if full[i+1] >= full[i]: continue
        if i == L or i == len(full) - 1: continue   # d_x, d_y
        r = full[i]
        if r > 2 or r < -5: continue   # 窓 [x−5, x+2] の外
        inW = i < L
        j = next((q for q in range(i+1, len(full)) if full[q] == r), None)
        if j is None or not inW:
            res.append((r, inW, [(1, None)])); continue
        base = r - 2; up = j - 1
        inner = any(full[t] == base and sum(full[q] - base for q in range(t, up)) == -1 for t in range(0, up))
        if inner:
            res.append((r, inW, [(1, None)])); continue
        k = 2 - base; S = 1 + sum(full[q] - base for q in range(0, up))
        o = [(4, None), (1, (k, S) if k <= 7 else None)]
        if r == 1: o.append((1, None))   # B（x+3 への記録の up）
        res.append((r, inW, o))
    return res

PS = posts()
bad = 0; n = 0
for w in Wwords():
    sw = sum(h - 1 for h in w)
    for p in PS:
        full = list(w) + list(p)
        L = len(w)
        if sw + sum(h - 1 for h in p) != -1: continue
        # d_y はちょうど 1 回目の x+3 の下りでなくてよいが、full の末尾を d_y とする
        n += 1
        # s_x: d_x の戻り（d_x+1 の上り）の証人、高さ x−2
        up = L + 1; base = -2
        inner = any(full[t] == base and sum(full[q] - base for q in range(t, up)) == -1 for t in range(0, up))
        sreq = None if inner else (4, 1 + sum(full[q] - base for q in range(0, up)))
        dopts = opts(full, L, p)
        worst = None
        for combo in itertools.product(*[o for _, _, o in dopts]):
            wu = sum(c[0] for (r, inW, _), c in zip(dopts, combo) if inW)
            wxx = sum(c[0] for (r, inW, _), c in zip(dopts, combo) if inW and r >= 0)
            pu = sum(c[0] for (r, inW, _), c in zip(dopts, combo) if not inW)
            reqs = [c[1] for c in combo if c[1] is not None]
            if sreq: reqs = [sreq] + reqs
            reqs = tuple(sorted(set(reqs), key=lambda q: -abs(q[1]))[:MAXREQ])
            b_ilp = before(reqs) + wu + pu
            b_i1 = 4 + wxx + pu
            tot = max(b_ilp, b_i1)
            if worst is None or tot < worst[0]: worst = (tot, combo, b_ilp, b_i1)
        if worst[0] < K:
            bad += 1
            print('届かない W', ' '.join(map(str, w)), 'post', ' '.join(map(str, p)), '合計', worst[0], '払い', worst[1], 'ILP/I1', worst[2:], flush=True)
print('組の数', n, '届かない', bad)
