"""配分の制約（仕事の割合 W_hi が時間の上位 25% の流量に、残りがそれより下に）の下で、溶解を二つの流量に集めた極端な場合。
σ̄(k) = W_hi · u*(Q_hi)/ν · S(k ν/u*_hi) + (1−W_hi) · u*(Q_lo)/ν · S(k ν/u*_lo)（仕事 = 時間×溶解の速さ で重みをつける）
Q_lo ≤ Q75 ≤ Q_hi を走査して、選ばれる波長を u* ∝ Q の定常の波長に読み替えた流量 Q2 の最大を出す。"""
import numpy as np

import lambda_cm as LC

NU = LC.NU
kk = np.logspace(-0.5, 3.5, 900)


def ust(Q):
    return 0.087 * Q / 26.2


def lam_of(Q, alpha):
    u = ust(Q)
    return 2 * np.pi / kk[np.argmax(LC.S(kk * NU / u, alpha / u))]


for Q75, label in ((3.55, "実線"), (6.04, "氷河補正")):
    for alpha in (6e-7, 3e-6):
        qgrid = np.linspace(0.5, 40, 300)
        lams = np.array([lam_of(Q, alpha) for Q in qgrid])
        o = np.argsort(lams)
        best = None
        for Whi in (0.75, 0.8, 0.85):
            for Qlo in np.linspace(0.5, Q75, 12):
                for Qhi in np.linspace(Q75, 40, 30):
                    ul, uh = ust(Qlo), ust(Qhi)
                    sig = Whi * uh / NU * LC.S(kk * NU / uh, alpha / uh) + (1 - Whi) * ul / NU * LC.S(kk * NU / ul, alpha / ul)
                    lam = 2 * np.pi / kk[np.argmax(sig)]
                    Q2 = float(np.interp(lam, lams[o], qgrid[o]))
                    if best is None or Q2 > best[0]:
                        best = (Q2, Whi, Qlo, Qhi, lam * 100)
        print(f"{label} α={alpha:g}: 二点の極端で最も洪水寄り Q2 = {best[0]:.1f} m³/s（W_hi {best[1]}、Q_lo {best[2]:.2f}、Q_hi {best[3]:.1f}、λ {best[4]:.1f} cm）")
