"""反応の速さ α を振って、線形の時間平均が選ぶ流量 Q2 と、平均した成長の e 倍の溶解厚 d_e を一緒に出す。

σ(k; Q) = q0(Q) · u*(Q)/ν · S(kν/u*, α/u*)（S は claudin_scan_ratio の x·Re F0）なので、q0 を壁の後退の速さとすると
平均した成長 σ̄(k) = ⟨q0 u*/ν S⟩ を平均の後退の速さ ⟨q0⟩ で割ったものが、溶けた厚さあたりの成長率。
d_e = ⟨q0⟩ / max σ̄ は、模様が e 倍に育つまでに壁が平均で何 cm 溶けるか。Glomdal では 800 年で約 2 cm（Lauritzen ら 1985）。
u* ∝ Q（法則 A）、q0 ∝ Q^mq（実線 1.7、氷河補正 2.0）。流況曲線の端より上の洪水は TAIL 倍の所（lambda_cm）。
出力 data/alpha_scan.json（TAIL ごとに足す）
"""
import json
import pathlib

import numpy as np

import lambda_cm as LC

HERE = pathlib.Path(__file__).parent
NU = LC.NU
kk = np.logspace(-0.5, 3.5, 700)
alphas = np.logspace(-6.5, 0, 14)


def lam_star(u, alpha):
    return 2 * np.pi / kk[np.argmax(LC.S(kk * NU / u, alpha / u))]


rows = []
for fname, mq, label in (("glomdal_fdc.json", 1.7, "raw"), ("glomdal_fdc_glacier.json", 2.0, "glacier")):
    qq, w = LC.flow(fname)
    us = LC.ustar(qq, "A")
    q0 = qq**mq
    mean_q0 = np.trapezoid(w * q0, qq)
    sub = slice(None, None, 25)
    for alpha in alphas:
        sig = np.array([np.trapezoid(w * q0 * us / NU * LC.S(k * NU / us, alpha / us), qq) for k in kk])
        j = int(np.argmax(sig))
        lam = 2 * np.pi / kk[j]
        ls = np.array([lam_star(u, alpha) for u in us[sub]])
        o = np.argsort(ls)
        Q2 = float(np.interp(lam, ls[o], qq[sub][o]))
        d_e = float(mean_q0 / sig[j]) if sig[j] > 0 else float("inf")
        # 洪水（26.2 m³/s）だけが続いたときの e 倍の溶解厚
        u26 = float(np.interp(26.2, qq, us))
        d26 = NU / (u26 * LC.S(kk * NU / u26, alpha / u26).max())
        r = dict(curve=label, tail=LC.TAIL, alpha=float(alpha), lam_cm=lam * 100, Q2=Q2,
                 exceed_pct=float(100 * LC.exceed(fname, Q2)), d_e_cm=d_e * 100, d_e_flood_cm=float(d26 * 100))
        rows.append(r)
        print(f"{label:8s} TAIL={LC.TAIL} α={alpha:8.2e}: λ {r['lam_cm']:5.1f} cm → Q2 {Q2:5.1f}（超過 {r['exceed_pct']:4.1f}%）"
              f"  e倍の溶解厚 平均 {r['d_e_cm']:7.2f} cm、洪水だけ {r['d_e_flood_cm']:7.2f} cm", flush=True)
p = HERE / "data" / "alpha_scan.json"
old = json.load(open(p)) if p.exists() else []
old = [r for r in old if r["tail"] != LC.TAIL]
json.dump(old + rows, open(p, "w"), indent=0)
