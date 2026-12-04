"""時間平均の計算 v2: 成長率の形を自分の解（data/claudin_scan_v1.json）から取る。
toy_average.py（arXiv 版図3a の形）を置き換える。仮定は toy_average.py と同じ（u* ∝ Q、q0 の重み）。"""
import json, pathlib
import numpy as np
import toy_average as T

HERE = pathlib.Path(__file__).parent
scan = json.load(open(HERE / "data" / "claudin_scan_v1.json"))

def make_g(key):
    d = [r for r in scan[key] if "error" not in r]
    lx = np.log10([r["x"] for r in d]); v = np.array([r["x"] * r["ReF0"] for r in d])
    v = v / v.max()
    def g(x):
        l = np.log10(np.clip(np.asarray(x, float), 1e-12, None))
        out = np.interp(l, lx, v)
        out = np.where(l < lx[0], 0.0, out)          # 走査の外（とても長い波）は 0（成長も減衰もほぼ無い）
        out = np.where(l > lx[-1], v[-1], out)
        return out
    xm = 10 ** lx[np.argmax(v)]
    return g, xm

def run(g, xm, weight_power, m, qq, w, kgrid):
    dc = qq ** m
    amp = dc * qq ** weight_power
    sig = np.array([np.trapezoid(w * amp * g(k / qq), qq) for k in kgrid])
    i = np.argmax(sig)
    Q2 = kgrid[i] / xm
    q0 = dc * qq ** (1 if weight_power == 2 else 0)
    Q1 = np.trapezoid(w * q0 * qq, qq) / np.trapezoid(w * q0, qq)
    return Q1, Q2, sig[i] > 0

if __name__ == "__main__":
    qq, w, q, F = T.flow_pdf()
    kgrid = np.logspace(-4.5, -0.5, 800)
    print("観測 26.2 m3/s → 超える時間", round(T.exceed(26.2, q, F), 2), "%")
    for key, wp, name in (("ratio=1e-06,Rd=10", 0, "反応律速 R_d=10"), ("ratio=1e-06,Rd=0.1", 0, "反応律速 R_d=0.1"),
                          ("ratio=1,Rd=10", 2, "輸送律速 R_d=10"), ("ratio=1,Rd=0.1", 2, "輸送律速 R_d=0.1")):
        g, xm = make_g(key)
        for m in (0, 0.5, 1, 1.5, 2, 3):
            Q1, Q2, ok = run(g, xm, wp, m, qq, w, kgrid)
            print(f"{name} m={m}: H1 {Q1:5.2f} ({T.exceed(Q1,q,F):4.1f}%)  H2 {Q2:5.2f} ({T.exceed(Q2,q,F):4.1f}%) 正:{ok}")
    g, xm = make_g("ratio=1e-06,Rd=10")
    for pf in (0.0, 0.05, 0.2, 0.5):
        ks = np.logspace(-4.5, -1, 800) 
        s = (1 - pf) * g(ks) + pf * g(ks / 4)
        print(f"二流量 洪水(4倍)の割合 {pf}: 選ばれる k/k平水 = {ks[np.argmax(s)]/xm:.2f}（4 なら洪水の波長）")
