"""溶解の配分の制約の下で、線形の時間平均が選べる一番洪水寄りの流量の上限。

Lauritzen 1989 が Glomdal（Jordtulla）で測った「溶解の仕事の 80% が時間の 25% 未満の最高流量で起きる」を満たす
q0(Q) だけを残し、その中で線形の時間平均（自分で解いた Claudin 2017 の成長率、lambda_cm.py の S）が選ぶ波長を、
u* ∝ Q の下で定常の波長 λ*(Q) に読み替えた流量 Q2 の最大を探す。

q0(Q) の族: q0 = Q^m · s(Q)、s は閾値 Qc より下を溶かさない（滑らかな段: 1/(1+exp(−(Q−Qc)/w))、w = 0.1 Qc）
  m ∈ [0, 4]、Qc ∈ [0, 20] m³/s
配分 F25 = 時間の上位 25% の流量が担う溶解の割合。制約 0.75 ≤ F25 ≤ 0.85（「80%、25% 未満」）と、
上位 25% より狭い所に集まる（F25 が 0.85 より大きい）場合も参考に出す。
"""
import json
import pathlib

import numpy as np

import lambda_cm as LC

HERE = pathlib.Path(__file__).parent
NU = LC.NU


def run(fname, alpha):
    qq, w = LC.flow(fname)
    us = LC.ustar(qq, "A")
    # 時間の上位 25% の境の流量
    cdf = np.cumsum(w) / np.sum(w)
    Q75 = float(np.interp(0.75, cdf, qq))
    kk = np.logspace(-0.5, 3.5, 900)
    # 定常の波長 → 流量の読み替え表
    lam_star = []
    for u1 in us[::30]:
        s1 = LC.S(kk * NU / u1, alpha / u1)
        lam_star.append(2 * np.pi / kk[np.argmax(s1)])
    lam_star = np.array(lam_star)
    q_tab = qq[::30]
    rows = []
    for m in np.linspace(0, 4, 9):
        for Qc in (0, 2, 4, 6, 8, 10, 12, 14, 16, 20):
            s = 1 / (1 + np.exp(-(qq - Qc) / max(0.1 * Qc, 1e-6))) if Qc > 0 else np.ones_like(qq)
            q0 = qq**m * s
            F25 = float(np.sum((w * q0)[qq >= Q75]) / np.sum(w * q0))
            sig = np.array([np.sum(w * q0 * us / NU * LC.S(k * NU / us, alpha / us)) for k in kk])
            if sig.max() <= 0:
                continue
            lam = 2 * np.pi / kk[np.argmax(sig)]
            # λ*(Q) は Q とともに減る。lam に等しい λ* の流量
            order = np.argsort(lam_star)
            Q2 = float(np.interp(lam, lam_star[order], q_tab[order]))
            exc = float(100 * (1 - np.interp(Q2, qq, cdf)))
            rows.append(dict(m=float(m), Qc=Qc, F25=F25, lam_cm=lam * 100, Q2=Q2, exceed_pct=exc))
    return Q75, rows


if __name__ == "__main__":
    out = {}
    for fname, label in (("glomdal_fdc.json", "実線"), ("glomdal_fdc_glacier.json", "氷河補正")):
        for alpha in (6e-7, 3e-6):
            Q75, rows = run(fname, alpha)
            ok = [r for r in rows if 0.75 <= r["F25"] <= 0.85]
            hi = [r for r in rows if r["F25"] > 0.85]
            key = f"{label} α={alpha:g}"
            out[key] = dict(Q75=Q75, rows=rows)
            best = max(ok, key=lambda r: r["Q2"]) if ok else None
            besthi = max(hi, key=lambda r: r["Q2"]) if hi else None
            print(f"{key}: 上位25%の境 {Q75:.2f} m³/s。配分 0.75〜0.85 を満たす {len(ok)} 通り")
            if best:
                print(f"   その中で最も洪水寄り: m={best['m']:.1f} Qc={best['Qc']} → λ {best['lam_cm']:.1f} cm、Q2 {best['Q2']:.1f} m³/s（超過 {best['exceed_pct']:.1f}%）、F25 {best['F25']:.2f}")
            if besthi:
                print(f"   参考 F25>0.85 で最も洪水寄り: m={besthi['m']:.1f} Qc={besthi['Qc']} → Q2 {besthi['Q2']:.1f}（超過 {besthi['exceed_pct']:.1f}%）、F25 {besthi['F25']:.2f}")
    json.dump(out, open(HERE / "data" / "partition_bound.json", "w"))
