"""灯りの虫: 白い光の上向きの電球（照明 2・電球 3、録画 72・74）で、背と力の傾きの差・機首・力が前へ回る角を、紫外の上向き（照明 1・電球 3）と同じ定義で出す（2026-11-12）。
定義は force_vs_back.py の 1 節（差: 裏返っていない・速さ 0.3 m/s 超・0.1〜0.8 m、録画ごとの差の中央値）と 0b 節（灯りの仰角 −20〜+45°、裏返りも含む）に合わせる。機首は 0.1〜0.8 m の飛んでいるコマの録画ごとの中央値。
使い方（リポジトリ直下から）: uv run --no-project --with numpy --with pandas python ayumu-lab/research/insect-light/white_up.py <Motion Capture Data のフォルダ>
"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fabian_io
D = sys.argv[1]; OUT = {}
for lit, name in ((1, "紫外・上向き"), (2, "白・上向き"), (1, "紫外・管")):
    bulb = (1,) if name == "紫外・管" else (3,)
    per = {}
    for r, tr in fabian_io.tracks(D, species=(2,), lighting=(lit,), bulbs=bulb):
        if len(tr["t"]) < 15: continue
        dt = np.median(np.diff(tr["t"])); k = np.ones(5) / 5
        vs = np.column_stack([np.convolve(tr["vel"][:, i], k, mode="same") for i in range(3)])
        a = np.gradient(vs, dt, axis=0) + np.array([0, 0, 9.81]); a[:5] = np.nan; a[-5:] = np.nan
        rng = np.isfinite(tr["range"]) & (tr["range"] > 0.1) & (tr["range"] < 0.8); fin = np.isfinite(a).all(1)
        mag = np.linalg.norm(a, axis=1); ft = np.degrees(np.arccos(np.clip(a[:, 2] / np.maximum(mag, 1e-9), -1, 1))); bt = 90 - tr["dorsum_elev"]
        p = per.setdefault(int(r.Recording), dict(d=[], nose=[], fwd=[], sbt=[], sft=[]))
        m1 = tr["flying"] & fin & rng & (tr["dorsal"][:, 2] > 0) & (tr["speed"] > 0.3)
        p["d"].append(bt[m1] - ft[m1]); p["nose"].append(tr["nose_elev"][tr["flying"] & rng])
        m2 = tr["flying"] & fin & rng & (tr["light_elev"] > -20) & (tr["light_elev"] < 45)
        p["fwd"].append(np.degrees(np.arctan2((a[m2] * tr["forward"][m2]).sum(1), (a[m2] * tr["dorsal"][m2]).sum(1)))); p["sbt"].append(bt[m2]); p["sft"].append(ft[m2])
    res = {}
    for rec, p in per.items():
        c = {q: np.concatenate(v) for q, v in p.items()}
        if len(c["d"]) < 50: continue
        res[rec] = {q: float(np.nanmedian(v)) for q, v in c.items()}
    OUT[name] = dict(recs=sorted(res), **{q: float(np.median([v[q] for v in res.values()])) for q in ("d", "nose", "fwd", "sbt", "sft")},
                     per_rec={str(k): v for k, v in res.items()})
    print(name, "録画", sorted(res), {q: round(OUT[name][q], 1) for q in ("d", "nose", "fwd", "sbt", "sft")})
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "white_up.json"), "w"), ensure_ascii=False, indent=1)
