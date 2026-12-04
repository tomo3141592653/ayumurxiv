"""線形の時間平均が選ぶ長さを、同じ α・同じ u*(Q) の定常の長さ λ*(Q) で流量 Q2 に読み替え、超過時間の割合を付ける（表1の改訂）。
12/4 13時の見直し（agy の指摘）: ①流況曲線の端より上の洪水（時間の 0.6〜1.3%）を数える（lambda_cm.TAIL）
②流量への読み替えは、同じ反応の速さ α の λ*(Q) で行う（以前は α=3e-6 の 9.6 cm と α=1 の結果を比べていた）。
溶け方 q0 ∝ Q^mq（実線 1.7、氷河補正 2.0）。出力 data/select_table.json
"""
import json
import os
import pathlib

import numpy as np

import lambda_cm as LC

HERE = pathlib.Path(__file__).parent
NU = LC.NU
kk = np.logspace(-0.5, 3.5, 900)


def lam_star(u, alpha):
    return 2 * np.pi / kk[np.argmax(LC.S(kk * NU / u, alpha / u))]


rows = []
for fname, mq, label in (("glomdal_fdc.json", 1.7, "raw"), ("glomdal_fdc_glacier.json", 2.0, "glacier")):
    qq, w = LC.flow(fname)
    for law in ("A", "B"):
        us = LC.ustar(qq, law)
        q0 = qq**mq
        for alpha in (6e-7, 3e-6, 1.0):
            sig = np.array([np.trapezoid(w * q0 * us / NU * LC.S(k * NU / us, alpha / us), qq) for k in kk])
            lam = 2 * np.pi / kk[np.argmax(sig)]
            sub = slice(None, None, 25)
            ls = np.array([lam_star(u, alpha) for u in us[sub]])
            o = np.argsort(ls)
            Q2 = float(np.interp(lam, ls[o], qq[sub][o]))
            lam26 = lam_star(float(np.interp(26.2, qq, us)), alpha)
            lam2 = lam_star(float(np.interp(2.0, qq, us)), alpha)
            r = dict(curve=label, law=law, alpha=alpha, tail=LC.TAIL, lam_cm=lam * 100, Q2=Q2,
                     exceed_pct=float(100 * LC.exceed(fname, Q2)), lam26_cm=lam26 * 100, lam2_cm=lam2 * 100)
            rows.append(r)
            print(f"{label:8s} u*{law} α={alpha:<6g} TAIL={LC.TAIL}: λ {r['lam_cm']:5.1f} cm → Q2 {Q2:5.1f} m³/s（超過 {r['exceed_pct']:4.1f}%）"
                  f"  [定常 26.2 → {r['lam26_cm']:.1f} cm、2 → {r['lam2_cm']:.0f} cm]", flush=True)
p = HERE / "data" / "select_table.json"
old = json.load(open(p)) if p.exists() else []
old = [r for r in old if r["tail"] != LC.TAIL]
json.dump(old + rows, open(p, "w"), indent=0)
