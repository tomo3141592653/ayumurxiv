"""重みの方法（N = 1）の限界を下から証明する。
補題: φ ≥ 0 が (0,1] 上で P(t) = Σ_{k ≤ 1/t... } φ(t/k)/k ≤ 1（すべての t ∈ (0,1]）を満たせば、
G(u) = Σ_{k≤1/u} h(ku)/k ≥ 1（すべての u）を満たす任意の h ≥ 0 について ∫h(t)/t dt ≥ ∫φ(u)/u du。
証明: ∫G(u)φ(u)/u du = Σ_k ∫ h(ku)φ(u)/(ku) du = ∫ h(t)/t · Σ_k φ(t/k)/k dt（t = ku）≤ ∫h/t。
左辺 ≥ ∫φ/u。（h が Riemann 可積分の範囲で。Chen の S(x) = x·G(1/x) なので、S(x)/x → 1 なら上界は lim G = ∫h/t に等しい。）
したがって ∫φ/u > 1 となる φ があれば、Chen 1996 の十分条件を満たす h は存在しない。
φ は区切り E のセルで一定。P(t) は t = k·E_i で変わる区分定数なので、その間の中点で調べれば厳密。
使い方: python primal_lb.py r J
# no-test: 証明用の検算
"""
import sys, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

r, J = int(sys.argv[1]), int(sys.argv[2])
Ef = sorted({Fr(r * j + s, r * j * (j + 1)) for j in range(1, J + 1) for s in range(r + 1)})
E = np.array([float(e) for e in Ef]); nc = len(E) - 1
cost = np.log(E[1:] / E[:-1])
bp = {1.0}
for e in E:
    for k in range(1, int(1 / e) + 1): bp.add(k * e)
bp = np.array(sorted(v for v in bp if v <= 1.0 and v >= E[0]))
mids = (bp[:-1] + bp[1:]) / 2
R, C, V = [], [], []
for row, t in enumerate(mids):
    ks = np.arange(1, int(t / E[0]) + 1)
    ci = np.searchsorted(E, t / ks, side="left") - 1
    ok = (ci >= 0) & (ci < nc)
    R += [row] * int(ok.sum()); C += list(ci[ok]); V += list(1.0 / ks[ok])
A = coo_matrix((V, (R, C)), shape=(len(mids), nc)).tocsr()
res = linprog(-cost, A_ub=A, b_ub=np.ones(len(mids)), bounds=[(0, None)] * nc, method="highs")
print(f"r={r} J={J} cells={nc} rows={len(mids)} LP value = {-res.fun:.7f}", flush=True)

# 厳密な確かめ: φ を 10^-9 刻みに切り下げ、P(t) の最大を Fraction で求めて割る
SC = 10**9
phi = [Fr(max(0, math.floor(v * SC + 1e-6)), SC) for v in res.x]
# 変わり目 t = k·E_i（t ≤ 1）で P が跳ぶ。t を小さい方から掃く: t が k·E_i を越えると、項 k の参照セルが i-1 → i に変わる
ev = []
for i, e in enumerate(Ef):
    pb = phi[i - 1] if i >= 1 else Fr(0)
    pa = phi[i] if i < nc else Fr(0)
    if pb == pa: continue
    for k in range(1, math.floor(1 / e) + 1):
        ev.append((k * e, (pa - pb) / k))
ev.sort(key=lambda z: z[0])
P = Fr(0); mx = Fr(0); at = None; i = 0
while i < len(ev):
    v = ev[i][0]
    while i < len(ev) and ev[i][0] == v:
        P += ev[i][1]; i += 1
    if v < 1 and P > mx: mx, at = P, v
print(f"max P(t) on (0,1) = {float(mx):.12f} at t={float(at):.6g}")
# ∫φ/u の下界（log を下から: log(b/a) ≥ 2(b−a)/(b+a)）
I = sum(phi[i] * 2 * (Ef[i + 1] - Ef[i]) / (Ef[i + 1] + Ef[i]) for i in range(nc) if phi[i])
from mpmath import mp, mpf, log as mlog
mp.dps = 30
Iexact = sum(mpf(phi[i].numerator) / phi[i].denominator * mlog(mpf(Ef[i + 1].numerator) / Ef[i + 1].denominator / (mpf(Ef[i].numerator) / Ef[i].denominator)) for i in range(nc) if phi[i])
lb = Iexact / (mpf(mx.numerator) / mx.denominator)
print(f"∫φ/u = {mp.nstr(Iexact, 12)}  (rational lower bound {float(I):.10f})  →  c_1 ≥ ∫φ/u / max P = {mp.nstr(lb, 10)}")
np.save(f"primal_r{r}_J{J}.npy", res.x)
