"""灯りの虫: 灯りの上（0.15〜0.5 m、灯りより上、0.3 m/s 超）で、裏返っているコマといないコマの上下の速さ・速さを比べる（2026-11-12、判定は plan_posture.md に先に書いた）。
観察は録画ごとの中央値の中央値（50 コマ以上）。模型は拡張模型 B の上向き（G2 5 と 0、種 1〜3）で虫をまとめたコマの中央値。
使い方: uv run python inv_motion.py <Motion Capture Data> → inv_motion.json"""
import sys, os, json, subprocess, tempfile
import numpy as np, pandas as pd
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import fabian_io
D = sys.argv[1]; OUT = {}
rows = []
for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(3,)):
    m = tr["flying"] & (tr["speed"] > 0.3) & np.isfinite(tr["range"]) & (tr["range"] > 0.15) & (tr["range"] < 0.5) & (tr["light_elev"] < 0) & np.isfinite(tr["dorsum_elev"])
    rows.append(pd.DataFrame(dict(rec=int(r.Recording), inv=tr["dorsum_elev"][m] < 0, vz=tr["vel"][m][:, 2], v=tr["speed"][m])))
F = pd.concat(rows)
for flag, nm in ((True, "inv"), (False, "up")):
    g = F[F.inv == flag].groupby("rec").agg(vz=("vz", "median"), v=("v", "median"), n=("vz", "size")); g = g[g.n >= 50]
    OUT[f"obs_{nm}"] = dict(vz=float(g.vz.median()), vz_lo=float(g.vz.min()), vz_hi=float(g.vz.max()), v=float(g.v.median()), rec=int(len(g)))
UP = dict(K1="6", K2="1", VT="1.3", PEXP="0.5", HALF="100", GLOW="0.3")
tmp = tempfile.mkdtemp(prefix="inv_motion_")
for g2 in ("5", "0"):
    for sd in (1, 2, 3):
        out = os.path.join(tmp, f"{g2}_{sd}.npy")
        subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "300", str(sd), "1.0", "bup"], env=dict(os.environ, **UP, G2=g2, DT="0.00125", DUMP=out),
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        R = np.load(out); os.remove(out)
        m = (R[:, 10] > 0.15) & (R[:, 10] < 0.5) & (R[:, 5] == 1) & (R[:, 7] > 0.3)
        for flag, nm in ((1, "inv"), (0, "up")):
            s = m & (R[:, 6] == flag)
            OUT[f"B_G2_{g2}|{sd}|{nm}"] = dict(vz=float(np.median(R[s, 8])) if s.any() else None, v=float(np.median(R[s, 7])) if s.any() else None, n=int(s.sum()))
json.dump(OUT, open(os.path.join(here, "inv_motion.json"), "w"), ensure_ascii=False, indent=1)
for k, v in OUT.items(): print(k, {a: (round(b, 2) if isinstance(b, float) else b) for a, b in v.items()})
