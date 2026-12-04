"""溶け方の法則 q0(Q) についての厳密な上限（線形計画）。partition_monotone.py（二段の階段を試す探索）の置き換え。

平均した成長率 σ̄(k) = Σ_i w_i q0_i G(k, Q_i) は q0 について線形。だから「波数 k0 が σ̄ の最大になる q0 があるか」は
線形の不等式だけの実行可能性の問題になる:
  q0_i ≥ 0、q0_i ≤ q0_{i+1}（流量とともに減らない）、Σ w q0 = 1（規格化）、
  Σ_{上位25%} w q0 ≥ 0.80（Lauritzen 1989 の配分。上限は置かない）、q0_max ≤ R · q0_min（最大と最小の比）、
  σ̄(k0) ≥ σ̄(k) すべての k。
洪水側（k の大きい側）から k0 を下げていき、最初に実行可能になった k0 が、選べる一番洪水寄りの波長。
これを u* ∝ Q の下の定常の波長 λ*(Q) で流量 Q2 に読み替える。離散化（流量 200 区間・波数 400 点）の範囲で厳密。
引数: R（既定 100。inf で比の制約なし）。環境変数 TAIL は lambda_cm.py（曲線の端より上の洪水の置き場）。
"""
import json
import os
import pathlib
import sys

import numpy as np
from scipy.optimize import linprog

import lambda_cm as LC

HERE = pathlib.Path(__file__).parent
NU = LC.NU
R = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0
# 配分の制約。Lauritzen 1989 の「仕事の 80% が時間の 25% 未満で起きる」から言えるのは「上位 25% が 80% 以上」だけ（codex 12/4 13:34）。
# 12/4 13時台までは 0.75〜0.85 と上限も置いていた（原文に無い）。既定を 0.80 以上・上限なしにする
FMIN = float(os.environ.get("FMIN", "0.80"))
FMAX = float(os.environ.get("FMAX", "1.0"))
kk = np.logspace(-0.5, 3.5, 400)
out = {}
for fname, label in (("glomdal_fdc.json", "実線"), ("glomdal_fdc_glacier.json", "氷河補正")):
    qf, wf = LC.flow(fname)
    # 区間に分けて時間の重みを足し合わせる
    edges = np.linspace(qf[0], qf[-1], 201)
    idx = np.clip(np.searchsorted(edges, qf) - 1, 0, 199)
    w = np.bincount(idx, weights=wf, minlength=200)
    w = w / w.sum()
    qq = 0.5 * (edges[1:] + edges[:-1])
    keep = w > 0
    qq, w = qq[keep], w[keep]
    n = len(qq)
    us = LC.ustar(qq, "A")
    cdf = np.cumsum(w)
    hi = cdf > 0.75 + 1e-12  # 時間の上位 25%（境の区間は上に含める）
    for alpha in (6e-7, 3e-6):
        G = np.array([us / NU * LC.S(k * NU / us, alpha / us) for k in kk])  # (k, Q)
        Gw = G * w  # σ̄(k) = Gw @ q0
        lam_star = np.array([2 * np.pi / kk[np.argmax(G[:, j])] for j in range(n)])
        o = np.argsort(lam_star)
        A_ub, b_ub = [], []
        for i in range(n - 1):  # q0_i − q0_{i+1} ≤ 0
            r = np.zeros(n); r[i], r[i + 1] = 1, -1; A_ub.append(r); b_ub.append(0)
        r = np.zeros(n); r[hi] = w[hi]
        if FMAX < 1:
            A_ub.append(r); b_ub.append(FMAX)
        A_ub.append(-r); b_ub.append(-FMIN)
        if np.isfinite(R):
            r = np.zeros(n); r[-1], r[0] = 1, -R; A_ub.append(r); b_ub.append(0)  # q0_n ≤ R q0_1（単調なので最大と最小）
        A_base, b_base = np.array(A_ub), np.array(b_ub)
        found = None
        for j0 in range(len(kk) - 1, -1, -1):
            A = np.vstack([A_base, Gw - Gw[j0]])  # σ̄(k) − σ̄(k0) ≤ 0
            b = np.concatenate([b_base, np.zeros(len(kk))])
            res = linprog(np.zeros(n), A_ub=A, b_ub=b, A_eq=w[None, :], b_eq=[1.0], bounds=[(0, None)] * n, method="highs")
            if res.status == 0 and Gw[j0] @ res.x > 0:
                lam = 2 * np.pi / kk[j0]
                Q2 = float(np.interp(lam, lam_star[o], qq[o]))
                q0 = res.x
                found = dict(Q2=Q2, exceed_pct=float(100 * LC.exceed(fname, Q2)), lam_cm=lam * 100,
                             q0_ratio=float(q0[-1] / q0[0]) if q0[0] > 0 else float("inf"),
                             F25=float(np.sum((w * q0)[hi])),
                             q0=[float(x) for x in q0], Q=[float(x) for x in qq])
                break
        key = f"{label} α={alpha:g}"
        out[key] = dict(best=found, R=R, tail=LC.TAIL)
        if found is None:
            print(f"{key} R={R:g} TAIL={LC.TAIL}: 配分の制約を満たす q0 が無い（比 R が小さすぎる）", flush=True)
            continue
        print(f"{key} R={R:g} TAIL={LC.TAIL}: 一番洪水寄り Q2 = {found['Q2']:.1f} m³/s（超過 {found['exceed_pct']:.1f}%、"
              f"λ {found['lam_cm']:.1f} cm、q0 の比 {found['q0_ratio']:.3g}、F25 {found['F25']:.2f}）", flush=True)
tag = f"R{R:g}" + ("" if LC.TAIL == 1.5 else f"_tail{LC.TAIL:g}") + ("" if (FMIN, FMAX) == (0.80, 1.0) else f"_F{FMIN:g}-{FMAX:g}")
json.dump(out, open(HERE / "data" / f"partition_lp_{tag}.json", "w"))
