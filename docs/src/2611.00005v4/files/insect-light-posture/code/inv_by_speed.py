"""灯りの虫: 灯りの上での裏返り（背が水平より下）の割合を速さの区切りで分ける（2026-11-12、判定は plan_posture.md に先に書いた）。
範囲は表3と同じ（飛んでいる・速さ 0.3 m/s 超・0.15〜0.5 m・灯りが体より下に見える）。録画ごとに区切りの中に 50 コマ以上あれば割合、その中央値。
使い方: uv run --no-project --with numpy --with pandas python inv_by_speed.py <Motion Capture Data> → inv_by_speed.json"""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fabian_io
D = sys.argv[1]; LAMP = {1: "tube", 2: "down", 3: "up"}; SB = [0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.1]
rows = []
for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(1, 2, 3)):
    m = tr["flying"] & (tr["speed"] > 0.3) & np.isfinite(tr["range"]) & (tr["range"] > 0.15) & (tr["range"] < 0.5) & (tr["light_elev"] < 0) & np.isfinite(tr["dorsum_elev"])
    rows.append(pd.DataFrame(dict(lamp=LAMP[int(r.Bulb)], rec=int(r.Recording), v=tr["speed"][m], inv=(tr["dorsum_elev"][m] < 0).astype(float))))
F = pd.concat(rows); F["b"] = pd.cut(F.v, SB)
p = F.groupby(["lamp", "b", "rec"], observed=True).inv.agg(["mean", "size"]).reset_index(); p = p[p["size"] >= 50]
OUT = {}
for (l, b), g in p.groupby(["lamp", "b"], observed=True):
    OUT[f"{l}|{b.left}-{b.right}"] = dict(med=float(100 * g["mean"].median()), lo=float(100 * g["mean"].min()), hi=float(100 * g["mean"].max()), rec=int(len(g)), frames=int(g["size"].sum()))
allv = F.groupby(["lamp", "rec"]).v.median().groupby("lamp").median(); OUT["speed_above_med"] = {k: float(v) for k, v in allv.items()}
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inv_by_speed.json"), "w"), ensure_ascii=False, indent=1)
for b in [f"{SB[i]}-{SB[i+1]}" for i in range(len(SB) - 1)]:
    print(b, "  ".join(f"{l} {OUT[f'{l}|{b}']['med']:.0f}% [{OUT[f'{l}|{b}']['lo']:.0f}〜{OUT[f'{l}|{b}']['hi']:.0f}]({OUT[f'{l}|{b}']['rec']}回)" if f"{l}|{b}" in OUT else f"{l} —" for l in ("tube", "down", "up")))
print("灯りの上での速さの中央値", {k: round(v, 2) for k, v in OUT["speed_above_med"].items()})
