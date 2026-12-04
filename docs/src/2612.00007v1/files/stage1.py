"""一段目（平らな壁の線形の段）の終わり。各波数の振幅 A_k を、時間平均の成長率で育てる。
起伏の粗さ d = 2 max_k A_k（山から谷）で R_d(Q) = d u*(Q)/ν が R_c を超えた流量の正の成長は数えない（負は残す）。
u*(Q) = 0.087 (Q/26.2) m/s（Glomdal、u* ∝ Q）、ν = 1.67e-6 m²/s（2 °C）。成長率の形は自分の解（R_d=10）。
時間は無次元（流況の揺れより十分遅い段なので、成長率は流況で平均してよい）。"""
import json, sys, numpy as np
import avg_v2 as A

NU, RC = 1.67e-6, 44.0
key = sys.argv[1] if len(sys.argv) > 1 else "ratio=1e-06,Rd=10"
mq = float(sys.argv[2]) if len(sys.argv) > 2 else 1.7
fdc = sys.argv[3] if len(sys.argv) > 3 else "data/glomdal_fdc.json"
wp = 0 if key.startswith("ratio=1e-06") else 2
g, xm = A.make_g(key)
d = json.load(open(fdc)); q = np.array(d["Q_m3s"]); F = np.array(d["F_nonexceed"])
qq = np.linspace(0.2, 40, 1500); w = np.clip(np.gradient(np.interp(qq, q, F), qq), 0, None); w /= np.trapezoid(w, qq)
us = 0.087 * qq / 26.2
lam = np.geomspace(0.01, 3.0, 300)           # 波長 [m]
k = 2 * np.pi / lam
amp = qq**mq * (us / us.max() if wp == 2 else 1)
G = np.array([g(k_ * NU / us) for k_ in k])   # 形 (波長, 流量)
G = G / np.abs(G[G > 0]).max()
lnA = np.full(k.size, np.log(1e-5))           # 初めの起伏 10 µm
dt = 0.02
for step in range(200000):
    dd = 2 * np.exp(lnA).max()
    ok = (dd * us / NU) < RC                   # この流量で不安定が生きているか
    Gg = np.where(G > 0, G * ok[None, :], G)
    sbar = (Gg * (w * amp)[None, :]).sum(1) * (qq[1] - qq[0])
    if sbar.max() <= 0:
        break
    lnA += dt * sbar / np.abs(sbar).max()
i = np.argmax(lnA)
Qeq = 2200 * NU / lam[i] / 0.087 * 26.2         # Curl の Re*=2200 で、その波長を定常で作る流量
print(f"{key} q0∝Q^{mq} {fdc.split('/')[-1]}: 止まった step={step}, 高さ d={2*np.exp(lnA.max())*100:.2f} cm, 最大の波長 {lam[i]*100:.1f} cm → 定常で作る流量 {Qeq:.1f} m³/s")
ok_last = (2 * np.exp(lnA.max()) * us / NU) < RC
print("   まだ不安定が生きている流量の上限:", round(qq[ok_last].max(), 2) if ok_last.any() else "なし")
