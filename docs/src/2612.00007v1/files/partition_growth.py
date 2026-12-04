"""表2（partition_lp.py）の解について、選ばれた波数の平均した成長を溶解厚あたりで出し、2 cm 溶けるあいだの増幅を求める（codex 12/4 13:41）。
d_e = ⟨q0⟩ / σ̄(k0)、増幅 = exp(0.02 m / d_e)。あわせて配分によらない上限 exp(0.02 · max(S/(α/u*)) · α/ν) も出す。"""
import glob
import json

import numpy as np

import lambda_cm as LC

NU = LC.NU
kk = np.logspace(-0.5, 3.5, 400)
smax = max(LC.tab[r][1].max() / r for r in LC.ratios)  # 表の行での S/(α/u*) の最大
for f in sorted(glob.glob("data/partition_lp_R*.json")):
    d = json.load(open(f))
    for key, v in d.items():
        b = v["best"]
        if not b:
            continue
        alpha = float(key.split("α=")[1])
        Q, q0 = np.array(b["Q"]), np.array(b["q0"])
        fname = "glomdal_fdc.json" if key.startswith("実線") else "glomdal_fdc_glacier.json"
        LC.TAIL = v["tail"]
        qf, wf = LC.flow(fname)
        edges = np.linspace(qf[0], qf[-1], 201)
        idx = np.clip(np.searchsorted(edges, qf) - 1, 0, 199)
        w = np.bincount(idx, weights=wf, minlength=200); w = w / w.sum()
        qq = 0.5 * (edges[1:] + edges[:-1]); keep = w > 0; w = w[keep]
        us = LC.ustar(Q, "A")
        sig = np.array([np.sum(w * q0 * us / NU * LC.S(k * NU / us, alpha / us)) for k in kk])
        d_e = np.sum(w * q0) / sig.max()
        bound = np.exp(0.02 * smax * alpha / NU)
        print(f"{f[5:]:28s} {key:16s} Q2 {b['Q2']:5.1f}  d_e {d_e:6.2f} m  2 cm で ×{np.exp(0.02 / d_e):.3f}（上限 ×{bound:.3f}）")
