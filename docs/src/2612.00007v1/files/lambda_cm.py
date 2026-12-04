"""線形の段の時間平均が選ぶ波長を cm で出し、観測の L32（Lauritzen 1985 表1、3.5〜10.5 cm）と比べる。
流量の読み替え（Curl の式・u*(Q) の不確かさ）を通さずに、波長どうしで比べるため（codex の指摘 12/4 05:54）。

σ(k; Q) = q0(Q) · u*(Q)/ν · S(x = kν/u*(Q); r = α/u*(Q))
  S は自分で解いた Claudin 2017 の成長率（data/claudin_scan_ratio.json、R_d=1、β_ν=10³、x·Re F0）
σ̄(k) = ∫ p(Q) σ(k; Q) dQ の最大の k から λ = 2π/k。

振るもの:
  流況曲線: 実線（data/glomdal_fdc.json）と氷河補正（glomdal_fdc_glacier.json）
  u*(Q): (A) Q に比例、(B) Lauritzen 1985 式12 の見かけの摩擦係数 f(Q) = 5.99 e^{−0.414Q} + 0.116 で u* ∝ Q √f
         どちらも u*(26.2 m³/s) = 8.7 cm/s（表1の I・III・IV の平均）に合わせる
  α: 6×10⁻⁷、3×10⁻⁶ m/s（Covington 2014 の PWP に合わせた範囲）、輸送律速の極限として 1 m/s
  q0 ∝ Q^mq（実線 1.7、氷河補正 2.0。Lauritzen 1989 の溶解の配分に合わせた値）
"""
import json
import os
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).parent
NU = 1.67e-6  # 2 °C
scan = json.load(open(HERE / "data" / "claudin_scan_ratio.json"))
rows = [r for r in scan["rows"] if r.get("status", 0) == 0 and "ReF0" in r]
ratios = np.array(sorted({r["ratio"] for r in rows}))
tab = {}
for rt in ratios:
    d = sorted((r["x"], r["x"] * r["ReF0"]) for r in rows if r["ratio"] == rt)
    tab[rt] = (np.log10([a for a, _ in d]), np.array([b for _, b in d]))


R_C = 1.22e-3  # 輸送律速の S の山 4e-3 を、反応律速の傾き S/r ≈ 3.27 で割った値（反応と輸送の切り替わり）


def S(x, r):
    """成長率の形。x の表の外は 0。r は log で線形補間（表の端で打ち切り）。"""
    lr = np.log10(np.clip(r, ratios[0], ratios[-1]))
    lrs = np.log10(ratios)
    j = np.clip(np.searchsorted(lrs, lr) - 1, 0, len(ratios) - 2)
    t = (lr - lrs[j]) / (lrs[j + 1] - lrs[j])
    lx = np.log10(np.clip(x, 1e-12, None))

    def one(rt):
        tx, tv = tab[rt]
        out = np.interp(lx, tx, tv)  # 右の外（短い波）は端の値を保つ: 表の端 x=0.02 で既に山の十数倍の強い負で、さらに深くなる
        return np.where(lx < tx[0], 0.0, out)  # （12/4 11時台まで 0 と置いていた。平水の短い波の減衰を消して洪水に有利にする誤り）

    # r の行のあいだは、S·(r + R_C)/r（反応律速でも輸送律速でもほぼ一定の形）を log r で補間して S に戻す。
    # 12/4 13時台まで S そのものを補間していて、S ∝ r の反応律速では行のあいだで S/r が最大2倍に膨らんでいた（成長を過大に見積もる）
    V = np.array([one(rt) * (rt + R_C) / rt for rt in ratios])  # (表の行, 要素)
    idx = np.arange(np.size(lx))
    j = np.broadcast_to(j, np.shape(lx)).ravel()
    t = np.broadcast_to(t, np.shape(lx)).ravel()
    V = V.reshape(len(ratios), -1)
    out = (1 - t) * V[j, idx] + t * V[j + 1, idx]
    rr = np.broadcast_to(np.clip(r, ratios[0], ratios[-1]), np.shape(lx)).ravel()
    return (out * rr / (rr + R_C)).reshape(np.shape(lx))


# 曲線の右端より大きい洪水（実線で時間の 0.58%、氷河補正で 1.27%）を、端の流量の TAIL 倍の所に置く。
# 12/4 13時まで、この分を落として残りで割り直していた（一番大きい洪水を数えず、超過時間も小さく出ていた。agy の指摘）。
# 端より上の流量は記録に無いので、洪水に有利な側の 1.5 倍を既定にし、1.0 倍と 2.0 倍でも確かめる。
TAIL = float(os.environ.get("TAIL", "1.5"))


def curve(name):
    d = json.load(open(HERE / "data" / name))
    q, F = np.array(d["Q_m3s"]), np.array(d["F_nonexceed"])
    q_end = float(q[np.argmax(F >= F[-1] - 1e-9)])  # 曲線が平らになる所＝読み取れる最大の流量
    return q, F, q_end, float(1 - F[-1])


def flow(name):
    q, F, q_end, tail = curve(name)
    q_tail = TAIL * q_end
    qq = np.linspace(0.2, max(q_tail, q_end) * 1.05, 4000)
    w = np.clip(np.gradient(np.interp(qq, q, F), qq), 0, None)
    w *= (1 - tail) / np.trapezoid(w, qq)  # 曲線の部分の時間は 1 − tail
    width = 0.02 * q_tail
    bump = np.exp(-0.5 * ((qq - q_tail) / width) ** 2)
    w += tail * bump / np.trapezoid(bump, qq)
    return qq, w / np.trapezoid(w, qq)


def exceed(name, Q):
    """流量 Q を超える時間の割合。曲線の範囲は曲線から直接、端より上は残りの時間を TAIL 倍の所に置いた分。"""
    q, F, q_end, tail = curve(name)
    Q = np.asarray(Q, float)
    return np.where(Q <= q_end, 1 - np.interp(Q, q, F), np.where(Q < TAIL * q_end, tail, 0.0))


def ustar(qq, model):
    if model == "A":
        u = qq.copy()
    else:
        u = qq * np.sqrt(5.99 * np.exp(-0.414 * qq) + 0.116)
    ref = 26.2 if model == "A" else 26.2 * np.sqrt(5.99 * np.exp(-0.414 * 26.2) + 0.116)
    return 0.087 * u / ref


def select(qq, w, us, q0, alpha):
    kgrid = np.logspace(-0.5, 3.5, 900)  # 1/m
    sig = np.array([np.trapezoid(w * q0 * us / NU * S(k * NU / us, alpha / us), qq) for k in kgrid])
    i = np.argmax(sig)
    return 2 * np.pi / kgrid[i] * 100, sig[i] > 0


if __name__ == "__main__":
    print("観測 L32（表1）: I 5.1、II 7.4、III 3.5、IV 4.6、V 10.5 cm")
    for fname, mq, label in (("glomdal_fdc.json", 1.7, "実線"), ("glomdal_fdc_glacier.json", 2.0, "氷河補正")):
        qq, w = flow(fname)
        for model in ("A", "B"):
            us = ustar(qq, model)
            q0 = qq**mq
            # 定常の参考: 平水 2 m³/s と洪水 26.2 m³/s が単独なら何 cm か
            ref = []
            for Qs in (2.0, 26.2):
                u1 = float(np.interp(Qs, qq, us))
                kk = np.logspace(-0.5, 3.5, 900)
                s1 = S(kk * NU / u1, 3e-6 / u1)
                ref.append(2 * np.pi / kk[np.argmax(s1)] * 100)
            for alpha in (6e-7, 3e-6, 1.0):
                lam, ok = select(qq, w, us, q0, alpha)
                print(f"{label} u*{model} α={alpha:g}: 選ばれる λ = {lam:5.1f} cm {'' if ok else '(正の成長なし)'}"
                      f"   [定常 2 m³/s → {ref[0]:.0f} cm、26.2 m³/s → {ref[1]:.1f} cm（α=3e-6）]")
