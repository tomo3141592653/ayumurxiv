"""洞窟のスカラップ: 成長率の時間平均で選ばれる波長は、流況曲線のどこを写すか（最初の試し計算）。

成長率の形 g(x), x = kν/u* は Claudin, Durán & Andreotti 2017 (JFM 832 R2) の図3a
（β_ν=10³, R_d=10, α/u* が小さい極限）を目で読んだ点を、log-log で線形補間したもの。
図の縦軸は νσ/(q0 α)。負の部分（点線）は −σ が描かれている。

仮定（試し計算の段）:
- 満管で管の形は固定。u* ∝ Q。
- 反応律速の極限（Claudin の図3a の条件）: σ = (q0 α/ν) g(kν/u*)、q0 = α Δc(Q)。
  → 成長率の大きさは u* に依らず、Δc(Q) だけで重みが変わる。
- 輸送律速の形（Carpy 2023 の三法則）: σ ∝ q0 u*/ν · g、q0 ∝ u* Δc → 重み Q² Δc。
  （g の形は同じものを流用。Claudin の図7b では最大成長の波数は二つの極限で少ししか変わらない）
- Δc(Q) ∝ Q^m（m は未飽和度が流量でどう変わるか。m>0 で洪水ほど未飽和）。

出すもの: H1 = 溶解量で重み付けした平均流量 Q1 = E[Q q0]/E[q0]、
H2 = 時間平均の成長率を最大にする波数を、定常流で最大成長になる流量に読み替えた Q2。
それぞれ、流況曲線で超えられる時間の割合（%）。
"""
import json
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent

# Claudin 2017 図3a を読んだ点 (x=kν/u*, νσ/(q0α))。負は符号つき。
# 読み方: 横 1e-6→px272, 1e2→px972 (87.5 px/桁)、縦 1e2→px632, 1e10→px60 (71.5 px/桁)。400 dpi の画像から手で読んだ。
NEG_LEFT = [(1e-6, 4e10), (4.6e-6, 2.7e9), (2.9e-5, 2.9e8), (1.07e-4, 4e7), (1.8e-4, 1.6e7), (2.2e-4, 3e6)]
POS = [(2.3e-4, 1e6), (2.6e-4, 8e6), (3.5e-4, 1.6e7), (5.5e-4, 2.0e7), (1.0e-3, 1.2e7),
       (1.9e-3, 4.4e6), (3.6e-3, 1.2e6), (5.6e-3, 3.3e5), (8.0e-3, 1.3e4), (9.9e-3, 1e3)]
NEG_RIGHT = [(1.0e-2, 1e4), (1.1e-2, 1.3e5), (2.0e-2, 3.5e5), (7.6e-2, 9e4), (0.28, 7e3),
             (1.0, 5.4e2), (2.5, 1.9e2), (15, 7.4e2), (100, 1.1e3)]


def g(x):
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    for pts, sign in ((NEG_LEFT, -1), (POS, 1), (NEG_RIGHT, -1)):
        xs = np.log10([p[0] for p in pts]); ys = np.log10([p[1] for p in pts])
        lx = np.log10(np.clip(x, 1e-12, None))
        m = (lx >= xs[0]) & (lx <= xs[-1])
        out[m] = sign * 10 ** np.interp(lx[m], xs, ys)
    out[np.log10(np.clip(x, 1e-12, None)) < np.log10(NEG_LEFT[0][0])] = -NEG_LEFT[0][1]
    return out


def flow_pdf():
    d = json.load(open(HERE / "data" / "glomdal_fdc.json"))
    q = np.array(d["Q_m3s"]); F = np.array(d["F_nonexceed"])
    qq = np.linspace(0.2, 40, 4000)
    Fq = np.interp(qq, q, F)
    w = np.gradient(Fq, qq); w = np.clip(w, 0, None); w /= np.trapezoid(w, qq)
    return qq, w, q, F


def exceed(Q, q, F):
    return 100 * (1 - np.interp(Q, q, F))


def run(weight_power, m, qq, w, q, F, kgrid):
    # weight_power: 0 = 反応律速（σ の大きさが u* に依らない）、2 = 輸送律速（Q² Δc）
    dc = qq ** m
    amp = dc * qq ** weight_power
    # x = k ν / u*(Q)、u* ∝ Q で k を「Q=1 の流れの単位」で測る: x = k / Q
    sig = np.array([np.trapezoid(w * amp * g(k / qq), qq) for k in kgrid])
    i = np.argmax(sig)
    xm = POS[3][0]
    Q2 = kgrid[i] / xm  # 定常流で最大成長が k になる流量
    q0 = dc * qq ** (1 if weight_power == 2 else 0)  # 溶解速度: 輸送律速は u*Δc、反応律速は Δc
    Q1 = np.trapezoid(w * q0 * qq, qq) / np.trapezoid(w * q0, qq)
    return Q1, Q2, sig[i] > 0


if __name__ == "__main__":
    qq, w, q, F = flow_pdf()
    print("平均流量", round(np.trapezoid(w * qq, qq), 2), "m3/s")
    kgrid = np.logspace(-4, -1, 600)
    print("観測: scallop の流量 26.2±8.9 m3/s →", round(exceed(26.2, q, F), 2), "% の時間で超える")
    for wp, name in ((0, "反応律速"), (2, "輸送律速")):
        for m in (0, 0.5, 1, 1.5, 2, 3):
            Q1, Q2, ok = run(wp, m, qq, w, q, F, kgrid)
            print(f"{name} m={m}: H1 Q1={Q1:5.2f} ({exceed(Q1,q,F):5.1f}%)  H2 Q2={Q2:5.2f} ({exceed(Q2,q,F):5.1f}%)  成長>0:{ok}")
    # 二流量の例（査読の一手）: 平水 Q=1 が95%、洪水 4Q が5%
    for pf in (0.0, 0.05, 0.2):
        ks = np.logspace(-4.5, -1.5, 800)
        s = (1 - pf) * g(ks / 1) + pf * g(ks / 4)
        print(f"二流量 洪水割合 {pf}: 最大の k/xm = {ks[np.argmax(s)]/POS[3][0]:.2f}（1=平水の波長, 4=洪水の波長）")
