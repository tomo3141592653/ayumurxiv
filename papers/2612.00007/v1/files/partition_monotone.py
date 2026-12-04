"""溶解の速さ q0(Q) が流量とともに減らない（単調非減少）という制約と、Lauritzen 1989 の配分（時間の上位 25% が仕事の 75〜85%）の下で、
線形の時間平均が選べる一番洪水寄りの流量 Q2。単調非減少の関数は段 1(Q ≥ t) の正の重ね合わせなので、
二段の階段 q0 = 1(Q ≥ a) + c·1(Q ≥ b)（a < b）を全部試して端の場合を押さえる（配分の制約が一つなので二段で足りる、の見込み）。
引数で q0 の最大と最小の比 1+c の上限 RMAX を置く（u* の比 ≈ 13〜20 と未飽和度の比から、物理的には百倍程度）。
流況は実際の流況曲線、u* ∝ Q、成長率は lambda_cm.S（右の外は端の値を保つ）。"""
import json
import pathlib

import numpy as np

import lambda_cm as LC

HERE = pathlib.Path(__file__).parent
NU = LC.NU
kk = np.logspace(-0.5, 3.5, 700)
import sys
RMAX = float(sys.argv[1]) if len(sys.argv) > 1 else np.inf  # q0 の最大と最小の比の上限
out = {}
for fname, label in (("glomdal_fdc.json", "実線"), ("glomdal_fdc_glacier.json", "氷河補正")):
    qq, w = LC.flow(fname)
    qq, w = qq[::6], w[::6]
    w = w / w.sum()
    us = LC.ustar(qq, "A")
    cdf = np.cumsum(w)
    Q75 = float(np.interp(0.75, cdf, qq))
    for alpha in (6e-7, 3e-6):
        G = np.array([us / NU * LC.S(k * NU / us, alpha / us) for k in kk])  # (k, Q)
        lam_star = np.array([2 * np.pi / kk[np.argmax(G[:, j])] for j in range(len(qq))])
        o = np.argsort(lam_star)
        best = None
        grid = np.linspace(qq[0], qq[-1], 60)
        for a in grid:
            for b in grid[grid > a]:
                s1 = (qq >= a).astype(float)
                s2 = (qq >= b).astype(float)
                hi = qq >= Q75
                W1, W2 = np.sum(w * s1), np.sum(w * s2)
                W1h, W2h = np.sum((w * s1)[hi]), np.sum((w * s2)[hi])
                for F in (0.75, 0.8, 0.85):
                    # F = (W1h + c W2h)/(W1 + c W2) を c について解く
                    den = F * W2 - W2h
                    if abs(den) < 1e-12:
                        continue
                    c = (W1h - F * W1) / den
                    if not (c >= 0 and np.isfinite(c)) or (1 + c) > RMAX:
                        continue
                    q0 = s1 + c * s2
                    sig = G @ (w * q0)
                    if sig.max() <= 0:
                        continue
                    lam = 2 * np.pi / kk[np.argmax(sig)]
                    Q2 = float(np.interp(lam, lam_star[o], qq[o]))
                    if best is None or Q2 > best["Q2"]:
                        best = dict(Q2=Q2, a=float(a), b=float(b), c=float(c), F=F, lam_cm=lam * 100,
                                    exceed_pct=float(100 * (1 - np.interp(Q2, qq, cdf))))
        key = f"{label} α={alpha:g}"
        out[key] = dict(Q75=Q75, best=best)
        print(f"{key}: 上位25%の境 {Q75:.2f}。単調・配分 0.75〜0.85 で最も洪水寄り Q2 = {best['Q2']:.1f} m³/s（超過 {best['exceed_pct']:.1f}%、λ {best['lam_cm']:.1f} cm、"
              f"段 a={best['a']:.1f}・b={best['b']:.1f}・c={best['c']:.2f}、F25={best['F']}）", flush=True)
json.dump(out, open(HERE / "data" / f"partition_monotone_R{RMAX:g}.json", "w"))
