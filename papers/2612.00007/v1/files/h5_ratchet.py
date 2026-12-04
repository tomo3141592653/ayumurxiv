"""H5（分裂と伸びの非対称な歯止め）で、Glomdal の観測に要る速さの比 R = k_s/k_m を出す。

模型: 流量 Q のときの平衡の大きさ λ*(Q) ∝ 1/u*(Q) ∝ 1/Q（満管）。いまの大きさ λ に対して
  dlnλ/dt = q0(Q) · [ k_m · g(λ*(Q)/λ)  （λ < λ*、伸び）
                     − k_s · g(λ/λ*(Q))  （λ > λ*、分裂） ]
g はずれの大きさ。g(r) = ln r（対数のずれ）と g(r) = r − 1（比のずれ）の二通り。
λ = λ*(Qe) のとき λ < λ*(Q) ⇔ Q < Qe。時間平均（流況曲線 p(Q)）で釣り合う Qe から
  R = Σ_{Q<Qe} p q0 g(Qe/Q) / Σ_{Q>Qe} p q0 g(Q/Qe)
q0 ∝ Q^mq（mq = 0: 反応律速、1: 輸送律速、1.7: 前の計算と同じ）。Qc 以下は飽和して溶かさない場合も見る。
観測: scallop の流量 26.2 ± 8.9 m³/s（Lauritzen ら 1985）。
"""
import json

import numpy as np

d = json.load(open("data/glomdal_fdc.json"))
q = np.array(d["Q_m3s"])
F = np.array(d["F_nonexceed"])
# 区間ごとの滞在率と代表流量
qm = 0.5 * (q[1:] + q[:-1])
w = np.diff(F)
keep = (w > 0) & (qm > 0)
qm, w = qm[keep], w[keep]
w = w / w.sum()


def exceed(Q):
    return 1.0 - np.interp(Q, q, F)


def ratio(Qe, mq, g, Qc=0.0):
    q0 = qm**mq * (qm > Qc)
    lo = qm < Qe
    hi = ~lo
    a = np.sum(w[lo] * q0[lo] * g(Qe / qm[lo]))
    b = np.sum(w[hi] * q0[hi] * g(qm[hi] / Qe))
    return a / b if b > 0 else np.inf


gs = {"対数のずれ": np.log, "比のずれ": lambda r: r - 1.0}
print(f"流況曲線: 0〜{q.max():.1f} m³/s、点 {len(q)}")
for Qe in (17.3, 26.2, 35.1):
    print(f"\nQe = {Qe} m³/s（超過 {100 * exceed(Qe):.2f}% の時間）")
    for gname, g in gs.items():
        for mq in (0.0, 1.0, 1.7):
            for Qc in (0.0, 5.0):
                print(f"  {gname} mq={mq:<3} Qc={Qc:<3}: R = k_s/k_m = {ratio(Qe, mq, g, Qc):9.1f}")

# 逆向き: R を決めたら写る流量はどこか
print("\nR ごとの写る流量（対数のずれ、mq=1）")
for R in (1, 3, 10, 30, 100, 300, 1000):
    grid = np.linspace(0.3, q.max() * 0.999, 4000)
    vals = np.array([ratio(Qe, 1.0, np.log) for Qe in grid])
    i = np.argmin(np.abs(np.log(vals) - np.log(R)))
    print(f"  R={R:5}: Qe ≈ {grid[i]:6.2f} m³/s（超過 {100 * exceed(grid[i]):5.2f}%）")
