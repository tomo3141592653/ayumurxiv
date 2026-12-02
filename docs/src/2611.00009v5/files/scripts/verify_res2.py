"""verify_res.py と同じ確かめを、メモリを食わない形で行う（N = 12 以上用）。
- h は 10^-9 刻みに切り上げた整数 H（h = H/10^9）。倍率 SCALE は最後に掛ける（G は h について線形）。
- 変わり目 u = e/k を浮動小数で並べる。真の大小が浮動小数の並びと食い違うのは相対差 1e-15 未満の点どうしだけなので、
  相対差 1e-12 以内に並ぶ点を一塊にまとめる。塊の中では、下がる変化を全部先に当てた値を下界とする（順序によらず正しい）。
- 項 k の増分 ΔH/(k·10^9) は 10^-18 単位の整数に直す（増える側は切り捨て、減る側は切り上げ）。
- u < u1 は verify_res.py と同じく L_d − u·W で抑える。
使い方: python -u verify_res2.py N r J udiv [倍率]
# no-test: 証明用の検算
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, mpf, log as mlog

mp.dps = 40
N, r, J, udiv = map(int, sys.argv[1:5])
SCALE = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(1)
divs = [d for d in range(1, N + 1) if N % d == 0]; di = {d: i for i, d in enumerate(divs)}
x = np.load(f"rfull_N{N}_r{r}_J{J}_u{udiv}.npy")
Ef = sorted({Fr(r * j + s, r * j * (j + 1)) for j in range(1, J + 1) for s in range(r + 1)})
nc = len(Ef) - 1
assert len(x) == len(divs) * nc
SC = 10**9
H = [[(math.ceil(v * SC - 1e-6) if v > 1e-12 else 0) for v in x[t * nc:(t + 1) * nc]] for t in range(len(divs))]
h = [[Fr(H[t][i], SC) * SCALE for i in range(nc)] for t in range(len(divs))]
logs = [mlog(mpf(Ef[i + 1].numerator) / Ef[i + 1].denominator / (mpf(Ef[i].numerator) / Ef[i].denominator)) for i in range(nc)]
I = [sum(mpf(h[t][i].numerator) / h[t][i].denominator * logs[i] for i in range(nc) if h[t][i]) for t in range(len(divs))]
cnt = [sum(1 for c in range(N) if math.gcd(c, N) == d) for d in divs]
B = sum(cnt[t] * I[t] for t in range(len(divs))) / N
Ld = [sum(I[di[math.gcd(k * d, N)]] for k in range(N)) / N for d in divs]
W = N * sum(h[t][i] / Ef[i] for t in range(len(divs)) for i in range(nc) if h[t][i])
slack = min(Ld) - 1
print(f"N={N} scale={float(SCALE)}: bound B ≈ {mp.nstr(B, 12)}  min L_d − 1 = {mp.nstr(slack, 6)}  W = {float(W):.1f}", flush=True)
assert slack > 0, "極限の条件に余裕がない"
u1 = (Fr(mp.nstr(slack, 15)) - Fr(1, 10**12)) / W
u1f = float(u1)
print(f"u1 = {u1f:.3e}", flush=True)
E = np.array([float(e) for e in Ef])
need = Fr(1) / SCALE          # 倍率前の G の下界がこれ以上なら、倍率後は 1 以上
NEED = math.ceil(need * 10**18)
allok = True
for d in divs:
    pos_l, dl_l, ei_l, k_l = [], [], [], []
    for t in range(len(divs)):
        g = divs[t]
        ks_all = np.arange(1, int(1 / u1f) + 2, dtype=np.int64)
        kmask = np.array([math.gcd(int(k) * d, N) == g for k in range(1, min(N, len(ks_all)) + 1)])
        # gcd(kd, N) は k mod N で決まる
        sel_mod = np.where(kmask)[0] + 1   # 1..N のうち該当する k mod N（N は N 自身 = 0 mod N）
        for i in range(len(Ef)):
            hb = H[t][i - 1] if i >= 1 else 0
            ha = H[t][i] if i < nc else 0
            if hb == ha: continue
            kmax = math.floor(Ef[i] / u1)
            if kmax < 1: continue
            ks = np.arange(1, kmax + 1, dtype=np.int64)
            ks = ks[np.isin(((ks - 1) % N) + 1, sel_mod)]
            if len(ks) == 0: continue
            D = hb - ha                       # 整数（10^-9 単位）
            num = D * 10**9                   # 10^-18 単位での分子
            if num >= 0: dl = num // ks       # 切り捨て
            else: dl = -((-num + ks - 1) // ks)   # 切り上げ（絶対値）
            pos_l.append(E[i] / ks.astype(np.float64)); dl_l.append(dl.astype(np.int64)); ei_l.append(np.full(len(ks), i, dtype=np.int64)); k_l.append(ks)
    pos = np.concatenate(pos_l); dl = np.concatenate(dl_l); ei = np.concatenate(ei_l); kk = np.concatenate(k_l)
    order = np.argsort(-pos, kind="stable"); pos = pos[order]; dl = dl[order]; ei = ei[order]; kk = kk[order]
    # 塊に分ける: 隣との相対差が 1e-12 を超えたら新しい塊
    brk = np.ones(len(pos), dtype=bool); brk[1:] = (pos[:-1] - pos[1:]) > 1e-12 * pos[:-1]
    gid = np.cumsum(brk) - 1
    ng = gid[-1] + 1
    tot = np.zeros(ng, dtype=object)
    tot_i = np.bincount(gid, weights=None, minlength=ng)  # 個数（使わない）
    # 整数の和は int64 で足りる（各増分 < 1e19 / 塊は小さい）が、累積は Python int で
    s_all = np.zeros(ng, dtype=np.int64); np.add.at(s_all, gid, dl)
    s_neg = np.zeros(ng, dtype=np.int64); np.add.at(s_neg, gid, np.minimum(dl, 0))
    G = 0; mn = None; at = None
    cum = np.cumsum(s_all.astype(object))   # 塊を通過した後の値
    prev = np.concatenate([[0], cum[:-1]])
    low = prev + s_neg.astype(object)        # 塊の中での下界
    # u ≤ 1 の最初の塊（u = 1 の変わり目）より前は u > 1 なので見ない: 最初の塊の low は使わない
    low[0] = cum[0]
    # 符号の混じる塊は、正確な値 e/k で並べ直して塊の中の最小を正確に出す
    s_pos = s_all - s_neg
    mixed = np.where((s_neg < 0) & (s_pos > 0))[0]
    starts = np.searchsorted(gid, np.arange(ng)); ends = np.append(starts[1:], len(gid))
    for g_ in mixed:
        a, b = starts[g_], ends[g_]
        items = sorted(((Ef[int(ei[q])] / int(kk[q]), int(dl[q])) for q in range(a, b)), key=lambda z: -z[0])
        cur = int(prev[g_]); m_ = None; q = 0
        while q < len(items):
            v = items[q][0]
            while q < len(items) and items[q][0] == v:
                cur += items[q][1]; q += 1
            if m_ is None or cur < m_: m_ = cur
        low[g_] = m_ if g_ > 0 else cur
    print(f"    (d={d}: mixed-sign groups {len(mixed)})", flush=True)
    j = int(np.argmin(np.array([int(v) for v in low], dtype=object)))
    mn = int(low[j]); at = pos[np.searchsorted(gid, j)]
    ok = mn >= NEED
    allok &= ok
    print(f"  d={d}: events {len(pos)}, groups {ng}, min lower bound of G (unscaled) on [u1,1] = {mn / 10**18:.12f} at u≈{at:.4g}; need {float(need):.12f}  {'OK' if ok else 'FAIL'}", flush=True)
print("結論:", f"R(x) ≤ {mp.nstr(B + mpf(10)**-12, 10)} + o(1)" if allok else "条件を満たさない u がある", flush=True)
