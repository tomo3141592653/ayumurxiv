"""表1の方位差（背と灯りの方位差）を速さの区切りで分ける（2026-11-12、判定は plan_posture.md に先に書いた）。
範囲は表1と同じ（飛んでいる・0.15〜0.5 m・灯りの仰角 0〜35°）。速さは fabian_io の speed。
録画ごとに区切りの中のコマが 50 以上あれば中央値を取り、その録画ごとの中央値の中央値と回数を出す。
使い方: uv run --no-project --with numpy --with pandas python az_by_speed.py <Motion Capture Data> → az_by_speed.json"""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fabian_io
D = sys.argv[1]; LAMP = {1: "tube", 2: "down", 3: "up"}
SB = [0.6, 0.9, 1.2, 1.5, 1.8, 2.1]
rows = []; trk = {l: [] for l in LAMP.values()}   # 飛跡ごとの速さの中央値（50 コマ以上、0.3 m/s 超）
for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(1, 2, 3)):
    m = tr["flying"] & np.isfinite(tr["range"]) & (tr["range"] > 0.15) & (tr["range"] < 0.5) & (tr["light_elev"] > 0) & (tr["light_elev"] < 35) & np.isfinite(tr["azdiff"])
    mt = m & np.isfinite(tr["speed"]) & (tr["speed"] > 0.3)
    if mt.sum() >= 50: trk[LAMP[int(r.Bulb)]].append(float(np.median(tr["speed"][mt])))
    rows.append(pd.DataFrame(dict(lamp=LAMP[int(r.Bulb)], rec=int(r.Recording), v=tr["speed"][m], az=tr["azdiff"][m], vz=tr["vel"][m][:, 2] if tr["vel"].ndim == 2 else np.nan)))
F = pd.concat(rows); F["b"] = pd.cut(F.v, SB)
p = F.groupby(["lamp", "b", "rec"], observed=True).az.agg(["median", "size"]).reset_index(); p = p[p["size"] >= 50]
OUT = {}
for (l, b), g in p.groupby(["lamp", "b"], observed=True):
    OUT[f"{l}|{b.left}-{b.right}"] = dict(med=float(g["median"].median()), lo=float(g["median"].min()), hi=float(g["median"].max()), rec=int(len(g)), frames=int(g["size"].sum()))
pv = F.groupby(["lamp", "b", "rec"], observed=True).vz.agg(["median", "size"]).reset_index(); pv = pv[pv["size"] >= 50]
for (l, b), g in pv.groupby(["lamp", "b"], observed=True): OUT[f"{l}|{b.left}-{b.right}"]["vz"] = float(g["median"].median())
allv = F.groupby(["lamp", "rec"]).v.median().groupby("lamp").median()
OUT["track_speed_q"] = {l: [float(np.percentile(x, 10)), float(np.percentile(x, 90)), len(x)] for l, x in trk.items()}
OUT["speed_med"] = {k: float(v) for k, v in allv.items()}
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "az_by_speed.json"), "w"), ensure_ascii=False, indent=1)
for b in [f"{SB[i]}-{SB[i+1]}" for i in range(len(SB) - 1)]:
    print(b, "  ".join(f"{l} {OUT[f'{l}|{b}']['med']:.0f}° vz{OUT[f'{l}|{b}'].get('vz', float('nan')):+.2f}({OUT[f'{l}|{b}']['rec']}回)" if f"{l}|{b}" in OUT else f"{l} —" for l in ("tube", "down", "up")))
print("速さの中央値", OUT["speed_med"])
