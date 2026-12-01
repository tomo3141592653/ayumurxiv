"""灯りの虫: 上向きの電球の上での裏返りの始まり（背の仰角が正→負、前 0.1 秒は正・後 0.05 秒は負）で飛跡をそろえ、前後 0.3 秒の上下の速さと背の仰角の中央値（2026-11-12、判定は plan_posture.md に先に書いた）。
始まりの時点で 0.15〜0.5 m・灯りより上にいるものだけ。同じ録画の中の始まりは 0.3 秒以上離れたものだけ数える。
使い方: uv run --no-project --with numpy --with pandas python inv_onset.py <Motion Capture Data> → inv_onset.json"""
import sys, os, json
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import fabian_io
D = sys.argv[1]; LAGS = np.arange(-0.3, 0.301, 0.05); ev = []
for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(3,)):
    t = tr["t"]; de = tr["dorsum_elev"]; vz = tr["vel"][:, 2]
    if len(t) < 100: continue
    dt = np.median(np.diff(t)); pre = int(round(0.1 / dt)); post = int(round(0.05 / dt)); last = -1e9
    for i in range(pre, len(t) - post):
        if not (de[i - 1] >= 0 and de[i] < 0): continue
        if not (np.all(de[i - pre:i] >= 0) and np.all(de[i:i + post] < 0)): continue
        if not (np.isfinite(tr["range"][i]) and 0.15 < tr["range"][i] < 0.5 and tr["light_elev"][i] < 0): continue
        if t[i] - last < 0.3: continue
        last = t[i]; row = []
        for L in LAGS:
            j = int(round(i + L / dt)); row.append((vz[j], de[j]) if 0 <= j < len(t) else (np.nan, np.nan))
        ev.append(dict(rec=int(r.Recording), row=row))
OUT = dict(n=len(ev), recs=sorted({e["rec"] for e in ev}), lags=[round(float(x), 2) for x in LAGS])
A = np.array([[x[0] for x in e["row"]] for e in ev]); B = np.array([[x[1] for x in e["row"]] for e in ev])
OUT["vz_med"] = [float(np.nanmedian(A[:, k])) for k in range(len(LAGS))]; OUT["de_med"] = [float(np.nanmedian(B[:, k])) for k in range(len(LAGS))]
OUT["vz_n"] = [int(np.isfinite(A[:, k]).sum()) for k in range(len(LAGS))]
json.dump(OUT, open(os.path.join(here, "inv_onset.json"), "w"), ensure_ascii=False, indent=1)
print("裏返りの始まり", OUT["n"], "回（録画", OUT["recs"], "）")
for L, v, d, n in zip(OUT["lags"], OUT["vz_med"], OUT["de_med"], OUT["vz_n"]): print(f"{L:+.2f} 秒  上下 {v:+.2f} m/s  背の仰角 {d:+.0f}°  ({n})")
