"""灯りの虫: 上向きの電球の上（0.15〜0.5 m、灯りより上、0.3 m/s 超）で裏返っているコマの、空気の力の向き（2026-11-12、判定は plan_posture.md に先に書いた）。
力は force_by_speed.py と同じ（5 コマでならした速度の差分 + g）。背の傾き = 90 − 背の仰角、力の傾きは鉛直からの角、背と力のなす角。録画ごとの中央値の中央値（50 コマ以上）。
使い方: uv run --no-project --with numpy --with pandas python inv_force.py <Motion Capture Data> → inv_force.json"""
import sys, os, json
import numpy as np, pandas as pd
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import fabian_io
D = sys.argv[1]; rows = []
for bulb, nm in ((3, "up"), (1, "tube")):
    for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(bulb,)):
        if len(tr["t"]) < 15: continue
        dt = np.median(np.diff(tr["t"])); k = np.ones(5) / 5
        vs = np.column_stack([np.convolve(tr["vel"][:, i], k, mode="same") for i in range(3)])
        a = np.gradient(vs, dt, axis=0) + np.array([0, 0, 9.81]); a[:5] = np.nan; a[-5:] = np.nan
        m = tr["flying"] & (tr["speed"] > 0.3) & np.isfinite(a).all(1) & np.isfinite(tr["range"]) & (tr["range"] > 0.15) & (tr["range"] < 0.5) & (tr["light_elev"] < 0) & np.isfinite(tr["dorsum_elev"])
        A = a[m]; mg = np.linalg.norm(A, axis=1); ft = np.degrees(np.arccos(np.clip(A[:, 2] / np.maximum(mg, 1e-9), -1, 1)))
        Z = tr["dorsal"][m]; ang = np.degrees(np.arccos(np.clip((A * Z).sum(1) / np.maximum(mg, 1e-9), -1, 1)))
        rows.append(pd.DataFrame(dict(lamp=nm, rec=int(r.Recording), inv=tr["dorsum_elev"][m] < 0, bt=90 - tr["dorsum_elev"][m], ft=ft, ang=ang, mag=mg, fz=A[:, 2], az=A[:, 2] - 9.81, vz=tr["vel"][m][:, 2])))
F = pd.concat(rows); OUT = {}
for (lamp, inv), g0 in F.groupby(["lamp", "inv"]):
    g = g0.groupby("rec").agg(bt=("bt", "median"), ft=("ft", "median"), ang=("ang", "median"), mag=("mag", "median"), fz=("fz", "median"), az=("az", "median"), vz=("vz", "median"), n=("bt", "size")); g = g[g.n >= 50]
    if len(g): OUT[f"{lamp}|{'inv' if inv else 'up'}"] = {q: float(g[q].median()) for q in ("bt", "ft", "ang", "mag", "fz", "az", "vz")} | {"ft_lo": float(g.ft.min()), "ft_hi": float(g.ft.max()), "rec": int(len(g))}
json.dump(OUT, open(os.path.join(here, "inv_force.json"), "w"), ensure_ascii=False, indent=1)
for k, v in OUT.items(): print(k, {a: round(b, 1) for a, b in v.items()})
