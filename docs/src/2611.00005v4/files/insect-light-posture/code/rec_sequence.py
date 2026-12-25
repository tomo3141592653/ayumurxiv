"""灯りの虫: 録画を番号順に並べ（SPECIES=1,2,4,5,8 でほかの種も。既定は Sympetrum だけ）、条件と空気の力の大きさ・速さを出す（2026-11-12、上向きの電球の 5 回が一続きの番号である交絡の確かめ）。
力は force_vs_back.py と同じ（5 コマでならした速度の差分 + g）。飛んでいる・速さ 0.3 m/s 超・加速度が求まるコマ。灯りのある条件は灯りから 0.8 m 以内。
使い方（リポジトリ直下から）: uv run --no-project --with numpy --with pandas python ayumu-lab/research/insect-light/rec_sequence.py <Motion Capture Data のフォルダ>
"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fabian_io
D = sys.argv[1]; L = {0: "暗闇", 1: "紫外", 2: "白", 4: "拡散光"}
rows = {}
SPN = {1: "Noctua", 2: "Sympetrum", 4: "Aeshna", 5: "Attacus", 8: "Daphnis"}
SP = tuple(int(x) for x in os.environ.get("SPECIES", "2").split(","))
for r, tr in fabian_io.tracks(D, species=SP):
    if len(tr["t"]) < 15: continue
    dt = np.median(np.diff(tr["t"])); k = np.ones(5) / 5
    vs = np.column_stack([np.convolve(tr["vel"][:, i], k, mode="same") for i in range(3)])
    a = np.gradient(vs, dt, axis=0) + np.array([0, 0, 9.81]); a[:5] = np.nan; a[-5:] = np.nan
    m = tr["flying"] & np.isfinite(a).all(1) & (tr["speed"] > 0.3)
    lit = int(r.Lighting)
    if lit in (1, 2): m &= np.isfinite(tr["range"]) & (tr["range"] < 0.8)
    if m.sum() < 30: continue
    key = (SPN.get(int(r.Species), str(int(r.Species))), int(r.Recording))
    cond = L.get(lit, str(lit)) + ("・" + fabian_io.BULB.get(int(r.Bulb), str(int(r.Bulb))) if lit in (1, 2) else "")
    d = rows.setdefault(key, dict(cond=cond, mag=[], spd=[], n=0))
    d["mag"].append(np.linalg.norm(a[m], axis=1)); d["spd"].append(tr["speed"][m]); d["n"] += int(m.sum())
OUT = []
for key in sorted(rows):
    d = rows[key]; mg = np.concatenate(d["mag"]); sp = np.concatenate(d["spd"])
    OUT.append(dict(sp=key[0], rec=key[1], cond=d["cond"], n=d["n"], mag=float(np.median(mg)), spd=float(np.median(sp))))
    print(f"{key[0]:<10}{key[1]:4d} {d['cond']:<10} コマ {d['n']:6d}  力 {np.median(mg):5.1f} m/s²  速さ {np.median(sp):4.2f} m/s")
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), ("rec_sequence.json" if SP == (2,) else "rec_sequence_all.json")), "w"), ensure_ascii=False, indent=1)
