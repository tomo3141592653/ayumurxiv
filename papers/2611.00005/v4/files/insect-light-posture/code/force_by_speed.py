"""灯りの虫: Sympetrum の空気の力の大きさを、速さの区切りの中で条件ごとに比べる（2026-11-12）。上向きの電球の力の弱さと、背と力の傾きの差が、遅く飛んでいることで説明できるかを見る。
力は force_vs_back.py と同じ（5 コマでならした速度の差分 + g）。飛んでいる・灯りから 0.1〜0.8 m（暗闇は距離で絞らない）。録画ごとに区切りの中のコマが 50 以上あれば中央値を取り、その中央値。
使い方（リポジトリ直下から）: uv run --no-project --with numpy --with pandas python ayumu-lab/research/insect-light/force_by_speed.py <Motion Capture Data のフォルダ>
"""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fabian_io
D = sys.argv[1]
COND = [((1,), (1,), "紫外・管"), ((1,), (2,), "紫外・下向き"), ((1,), (3,), "紫外・上向き"), ((0,), None, "暗闇")]
rows = []
for lit, bulbs, name in COND:
    for r, tr in fabian_io.tracks(D, species=(2,), lighting=lit, bulbs=bulbs):
        if len(tr["t"]) < 15: continue
        dt = np.median(np.diff(tr["t"])); k = np.ones(5) / 5
        vs = np.column_stack([np.convolve(tr["vel"][:, i], k, mode="same") for i in range(3)])
        a = np.gradient(vs, dt, axis=0) + np.array([0, 0, 9.81]); a[:5] = np.nan; a[-5:] = np.nan
        m = tr["flying"] & np.isfinite(a).all(1)
        if name != "暗闇": m &= np.isfinite(tr["range"]) & (tr["range"] > 0.1) & (tr["range"] < 0.8)
        mg = np.linalg.norm(a[m], axis=1); ft = np.degrees(np.arccos(np.clip(a[m][:, 2] / np.maximum(mg, 1e-9), -1, 1)))
        rows.append(pd.DataFrame(dict(cond=name, rec=int(r.Recording), spd=tr["speed"][m], mag=mg, nose=tr["nose_elev"][m], fwd=np.degrees(np.arctan2((a[m] * tr["forward"][m]).sum(1), (a[m] * tr["dorsal"][m]).sum(1))), d=np.where(tr["dorsal"][m][:, 2] > 0, 90 - tr["dorsum_elev"][m] - ft, np.nan))))
F = pd.concat(rows); F["b"] = pd.cut(F.spd, [0.6, 0.9, 1.2, 1.5, 1.8, 2.1])
p = F.groupby(["cond", "b", "rec"], observed=True).mag.agg(["median", "size"]).reset_index(); p = p[p["size"] >= 50]
g = p.groupby(["b", "cond"], observed=True)["median"].agg(["median", "size"]).round(1)
print(g.unstack("cond").to_string())
OUT = {f"{c}|{b.left}-{b.right}": dict(mag=float(v["median"]), rec=int(v["size"])) for (b, c), v in g.iterrows()}
pd2 = F.dropna(subset=["d"]).groupby(["cond", "b", "rec"], observed=True).d.agg(["median", "size"]).reset_index(); pd2 = pd2[pd2["size"] >= 50]
g2 = pd2.groupby(["b", "cond"], observed=True)["median"].agg(["median", "size"]).round(1)
print("背と力の傾きの差（裏返っていないコマ）"); print(g2.unstack("cond").to_string())
for (b, c), v in g2.iterrows(): OUT[f"d|{c}|{b.left}-{b.right}"] = dict(d=float(v["median"]), rec=int(v["size"]))
for q, nm in (("nose", "機首の仰角"), ("fwd", "体の中で力が前へ回る角（裏返りも含む）")):
    pq = F.dropna(subset=[q]).groupby(["cond", "b", "rec"], observed=True)[q].agg(["median", "size"]).reset_index(); pq = pq[pq["size"] >= 50]
    gq = pq.groupby(["b", "cond"], observed=True)["median"].agg(["median", "size"]).round(1)
    print(nm); print(gq.unstack("cond").to_string())
    for (b, c), v in gq.iterrows(): OUT[f"{q}|{c}|{b.left}-{b.right}"] = dict(v=float(v["median"]), rec=int(v["size"]))
# 補助表 S3 用: 区切りごとの録画数・コマ数・録画ごとの範囲（背と力の差、機首、力の大きさ）
for q in ("d", "nose", "mag"):
    pq = F.dropna(subset=[q]).groupby(["cond", "b", "rec"], observed=True)[q].agg(["median", "size"]).reset_index(); pq = pq[pq["size"] >= 50]
    for (c, b), g in pq.groupby(["cond", "b"], observed=True):
        OUT[f"s3|{q}|{c}|{b.left}-{b.right}"] = dict(med=float(g["median"].median()), lo=float(g["median"].min()), hi=float(g["median"].max()), rec=int(len(g)), frames=int(g["size"].sum()))
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "force_by_speed.json"), "w"), ensure_ascii=False, indent=1)
