"""灯りの虫: 論文の下書きの査読2回目（2026-11-11）の分析の指摘に答える確かめを1本にまとめる。
使い方（リポジトリ直下から）: uv run python ayumu-lab/research/insect-light/robust.py <Motion Capture Data のフォルダ> > ayumu-lab/research/insect-light/robust_20261111.json

観察は Sympetrum・紫外線、飛んでいて 0.3 m/s 以上のコマ。
① 距離×灯りの仰角の9区画に共通の重み（三つの灯りの区画の割合の平均）を置き、録画の回ごとに
   コマの重み＝共通の重み/その回のその区画のコマ数 で重み付き中央値を取り、灯りごとに回の中央値を取る。
   調整前の同じ統計量（回ごとのコマの中央値の、回の中央値）も出す。区画の覆う重みが 0.6 未満の回は除く。
② 背が鉛直から倒れている角（水平に写した長さ＝sin）の下限 0/10/20/30° ごとの、残るコマの割合と方位差・θ（①の調整前と同じ集約）。
③ 元の模型 A・下向き（種 1〜3）と観察で、距離 0.15〜0.25/0.25〜0.35/0.35〜0.5 m の構成と、コマをまとめた中央値。
   模型を観察の構成に重み付けした中央値も出す。
④ 表3の模型（上向き）で、灯りより上に 10 コマ以上いた虫ごとの裏返りの割合の中央値と四分位、全コマの割合。観察は全コマの割合も。
"""
import sys, os, json, subprocess, tempfile
import numpy as np, pandas as pd
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import fabian_io

D = sys.argv[1]
LAMP = {1: "tube", 2: "down", 3: "up"}
RB = [0.15, 0.25, 0.35, 0.5]; EB = [0, 10, 20, 35]


def wmedian(x, w):
    o = np.argsort(x); x, w = x[o], w[o]; c = np.cumsum(w)
    return float(x[np.searchsorted(c, 0.5 * c[-1])])


rows, above = [], []
for r, tr in fabian_io.tracks(D, species=(2,), lighting=(1,), bulbs=(1, 2, 3)):
    fly = tr["flying"] & (tr["speed"] > 0.3) & np.isfinite(tr["range"])
    m = fly & (tr["range"] > 0.15) & (tr["range"] < 0.5) & (tr["light_elev"] > 0) & (tr["light_elev"] < 35)
    if m.sum():
        tilt = np.degrees(np.arccos(np.clip(tr["dorsal"][m][:, 2], -1, 1)))
        rows.append(pd.DataFrame(dict(lamp=LAMP[int(r.Bulb)], rec=int(r.Recording), r=tr["range"][m], elev=tr["light_elev"][m],
                                      az=tr["azdiff"][m], th=tr["theta"][m], tilt=tilt)))
    a = fly & (tr["range"] > 0.15) & (tr["range"] < 0.5) & (tr["light_elev"] < 0)
    if a.sum(): above.append((LAMP[int(r.Bulb)], int(r.Recording), int(a.sum()), int((tr["dorsum_elev"][a] < 0).sum())))
F = pd.concat(rows, ignore_index=True)
F["cell"] = pd.cut(F.r, RB, labels=False).astype(int) * 3 + pd.cut(F.elev, EB, labels=False).astype(int)
out = {}

# ①
share = F.groupby(["lamp", "cell"]).size().unstack(fill_value=0); share = share.div(share.sum(1), axis=0)
W = share.mean(0)
out["cells"] = {"share": {l: [round(100 * v, 1) for v in share.loc[l]] for l in share.index}, "common": [round(100 * v, 1) for v in W],
                "frames": {l: [int(v) for v in F[F.lamp == l].groupby("cell").size().reindex(range(9), fill_value=0)] for l in share.index}}
for q in ("az", "th"):
    for l in ("tube", "down", "up"):
        pre, post, dropped = [], [], []
        for rec, g in F[F.lamp == l].groupby("rec"):
            pre.append(g[q].median())
            n = g.groupby("cell").size(); cov = W[n.index].sum()
            if cov < 0.6: dropped.append(rec); continue
            w = (W[g.cell].values / n[g.cell].values)
            post.append(wmedian(g[q].values, w))
        out[f"adj_{q}_{l}"] = dict(pre=round(float(np.median(pre)), 1), post=round(float(np.median(post)), 1), n_pre=len(pre), n_post=len(post), dropped=dropped)
# ②
for t in (0, 10, 20, 30):
    for l in ("tube", "down", "up"):
        g = F[F.lamp == l]; k = g[g.tilt >= t]
        out[f"thr{t}_{l}"] = dict(keep=round(100 * len(k) / len(g), 1), az=round(float(k.groupby("rec").az.median().median()), 1),
                                  th=round(float(k.groupby("rec").th.median().median()), 1))
# ④ 観察の全コマ
A = pd.DataFrame(above, columns=["lamp", "rec", "n", "inv"])
for l in ("tube", "down", "up"):
    g = A[A.lamp == l].groupby("rec")[["n", "inv"]].sum()
    out[f"obs_inv_{l}"] = dict(pooled=round(100 * g.inv.sum() / g.n.sum(), 1), per_rec_median=round(float(100 * (g.inv / g.n).median()), 1), n_rec=len(g))


def model(shape, env, seed, rr, er=None):
    with tempfile.NamedTemporaryFile(suffix=".npy", delete=False) as f: path = f.name
    e = {k: v for k, v in os.environ.items() if k not in ("K1", "K2", "K3", "VT", "PEXP", "PEXP_GEOM", "G2", "HALF", "GLOW", "ERANGE", "RRANGE")}
    e.update(env, RRANGE=rr, DUMP=path)
    e.setdefault("DT", "0.00125")   # 論文の表は収束を確かめた刻みで出す（0.01 では元の模型の下向きの灯りのそばが 94° で収束していなかった、dt_check.py）
    if er: e["ERANGE"] = er
    subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "1000", str(seed), "1.0", shape], env=e, capture_output=True, check=True)
    R = np.load(path); os.unlink(path); return R


# ③
Fd = F[F.lamp == "down"]; ob = pd.cut(Fd.r, RB, labels=False).astype(int)
obs_comp = np.bincount(ob, minlength=3) / len(Fd)
out["comp_obs"] = dict(comp=[round(100 * v, 1) for v in obs_comp], median=round(float(Fd.az.median()), 1),
                       bins=[round(float(Fd.az[ob == b].median()), 1) for b in range(3)])
for seed in (1, 2, 3):
    R = model("down", dict(K1="4", K2="3", VT="1.25"), seed, "0.15,0.5", "0,35")
    mb = np.clip(np.digitize(R[:, 10], RB) - 1, 0, 2); comp = np.bincount(mb, minlength=3) / len(R)
    w = obs_comp[mb] / (comp[mb] * len(R))
    out[f"comp_A_down_{seed}"] = dict(comp=[round(100 * v, 1) for v in comp], median=round(float(np.median(R[:, 4])), 1),
                                      reweighted=round(wmedian(R[:, 4], w), 1), bins=[round(float(np.median(R[mb == b, 4])), 1) for b in range(3)])
# ④ 模型
B = dict(K1="6", K2="1", VT="1.3", PEXP="0.5", HALF="100", GLOW="0.3")
for name, (shape, env) in {"A": ("up", dict(K1="4", K2="3", VT="1.25")), "B_G2_5": ("bup", dict(B, G2="5")),
                           "B_G2_2": ("bup", dict(B, G2="2")), "B_G2_0": ("bup", dict(B, G2="0"))}.items():
    for seed in (1, 2, 3):
        R = model(shape, env, seed, "0.15,0.5"); R = R[(R[:, 5] > 0) & (R[:, 7] > 0.3)]
        ids, cnt = np.unique(R[:, 0], return_counts=True); keep = ids[cnt >= 10]
        per = np.array([R[R[:, 0] == i, 6].mean() for i in keep])
        out[f"inv_{name}_{seed}"] = dict(pooled=round(100 * float(R[:, 6].mean()), 1), n_insects=len(keep),
                                         median=round(100 * float(np.median(per)), 1) if len(per) else None,
                                         q1=round(100 * float(np.quantile(per, .25)), 1) if len(per) else None,
                                         q3=round(100 * float(np.quantile(per, .75)), 1) if len(per) else None)
print(json.dumps(out, ensure_ascii=False, indent=1))
