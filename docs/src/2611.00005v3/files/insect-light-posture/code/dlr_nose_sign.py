"""灯りの虫: 観察の姿勢に、背を灯りへ向ける回転だけを微小にかけたとき、機首の仰角が上がるか下がるか（2026-11-12、査読 4 回目の分析の指摘②）。
回転の軸は 背 × 灯りへの向き（背を灯りへ倒す向き）。前の向き f の変化は (軸 × f) なので、機首の仰角の変化の符号は (軸 × f) の上下の成分の符号。
Sympetrum・紫外・三つの灯り、灯りから 0.1〜0.8 m、飛んでいるコマ。録画ごとに、機首を下げる向きのコマの割合を、灯りが体の前（f·灯り > 0）か後ろかで分けて出す。
使い方（リポジトリ直下から）: uv run --no-project --with numpy --with pandas python ayumu-lab/research/insect-light/dlr_nose_sign.py <Motion Capture Data のフォルダ>
"""
import sys, os, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fabian_io
D = sys.argv[1]; LAMP = {1: "tube", 2: "down", 3: "up"}
rows = []
for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(1, 2, 3)):
    m = tr["flying"] & np.isfinite(tr["range"]) & (tr["range"] > 0.1) & (tr["range"] < 0.8) & np.isfinite(tr["los"]).all(1)
    if m.sum() < 50: continue
    z = tr["dorsal"][m]; f = tr["forward"][m]; l = tr["los"][m]
    ax = np.cross(z, l); df = np.cross(ax, f)
    rows.append(pd.DataFrame(dict(lamp=LAMP[int(r.Bulb)], rec=int(r.Recording), down=df[:, 2] < 0, ahead=(f * l).sum(1) > 0,
                                  below=tr["light_elev"][m] > 0, nose=tr["nose_elev"][m])))
F = pd.concat(rows); OUT = {}
for lamp, g in F.groupby("lamp"):
    pr = g.groupby("rec").agg(down=("down", "mean"), ahead=("ahead", "mean"))
    pa = g[g.ahead].groupby("rec").down.mean(); pb = g[~g.ahead].groupby("rec").down.mean()
    OUT[lamp] = dict(rec=len(pr), down=float(pr.down.median()), down_lo=float(pr.down.min()), down_hi=float(pr.down.max()), ahead=float(pr.ahead.median()),
                     down_ahead=float(pa.median()), down_behind=float(pb.median()))
    print(lamp, {k: round(v, 2) if isinstance(v, float) else v for k, v in OUT[lamp].items()})
    for pos, h in g.groupby("below"):
        print("   ", "灯りより下" if pos else "灯りより上", "機首を下げる向きの割合（録画ごとの中央値）", round(h.groupby("rec").down.mean().median(), 2), "灯りが前", round(h.groupby("rec").ahead.mean().median(), 2))
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dlr_nose_sign.json"), "w"), ensure_ascii=False, indent=1)
