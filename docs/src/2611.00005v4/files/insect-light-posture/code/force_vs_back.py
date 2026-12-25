"""灯りの虫: 背の傾きと空気の力の傾きの切り離しを、種・灯り・位置ごとに出す（2026-11-12 未明の解析をまとめたもの）。

空気から受ける力（体重あたり）= 加速度 − 重力。速度を 5 コマの移動平均でならしてから時間で差分する。
裏返っていない（背の上向き成分が正）・速さ 0.3 m/s 超のコマ。灯りのある条件は灯りから 0.1〜0.8 m。
値は録画ごとの中央値を取り、その中央値（録画が個体の代わり）。

出すもの:
  1. 種 × 条件: 背の傾き・力の傾き（どちらも鉛直から）・差・力の大きさ・速さ
  2. Sympetrum の紫外の三つの灯り × 位置（灯りより下・同じ高さ・上、灯りの仰角 ±10°）
  3. Sympetrum の紫外の三つの灯り: 灯りの仰角の区切りごとの上下の速さ（上向きの電球の昇りのきっかけ）
  4. Sympetrum の三つの灯りと暗闇: 機首と 100 ms 後・100 ms 前の加速の相関と、その和（時間反転で消えない成分、録画ごと）

使い方（リポジトリ直下から）: uv run --no-project --with numpy --with pandas python ayumu-lab/research/insect-light/force_vs_back.py <Motion Capture Data のフォルダ>
"""
import sys, os
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import fabian_io

D = sys.argv[1]
OUT = {}   # 論文の下書きに差し込む数（paper_numbers.py が force_vs_back.json を読む）
SP = {1: "Noctua", 2: "Sympetrum", 4: "Aeshna", 5: "Attacus", 8: "Daphnis"}
COND = [((1,), (1,), "紫外・管"), ((1,), (2,), "紫外・下向き"), ((1,), (3,), "紫外・上向き"), ((0,), None, "暗闇"), ((4,), None, "拡散光")]


def air_force(tr):
    t, v = tr["t"], tr["vel"]
    dt = np.median(np.diff(t)); k = np.ones(5) / 5
    vs = np.column_stack([np.convolve(v[:, i], k, mode="same") for i in range(3)])
    a = np.gradient(vs, dt, axis=0) + np.array([0, 0, 9.81])
    a[:5] = np.nan; a[-5:] = np.nan
    return a


rows = []
for sp in SP:
    for lit, bulbs, name in COND:
        for r, tr in fabian_io.tracks(D, species=(sp,), lighting=lit, bulbs=bulbs):
            if len(tr["t"]) < 15: continue
            a = air_force(tr)
            m = tr["flying"] & np.isfinite(a).all(1) & (tr["dorsal"][:, 2] > 0) & (tr["speed"] > 0.3)
            lamp = name.startswith("紫外")
            if lamp: m &= np.isfinite(tr["range"]) & (tr["range"] > 0.1) & (tr["range"] < 0.8)
            if m.sum() < 50: continue
            A = a[m]; mag = np.linalg.norm(A, axis=1); el = tr["light_elev"][m]
            rows.append(pd.DataFrame(dict(
                sp=SP[sp], cond=name, rec=int(r.Recording), dist=tr["range"][m], mag=mag, spd=tr["speed"][m], vz=tr["vel"][m][:, 2], elev=el,
                ft=np.degrees(np.arccos(np.clip(A[:, 2] / mag, -1, 1))), bt=90 - tr["dorsum_elev"][m],
                pos=np.where(not lamp, "—", np.where(el > 10, "灯りより下", np.where(el < -10, "灯りより上", "同じ高さ"))))))
F = pd.concat(rows, ignore_index=True)


def per_rec(df, keys, cols):
    """録画ごとの中央値を取り、その中央値。背と力の両方があれば、差も録画ごとに取ってから中央値（差の列「差」）。50 コマ未満の組は使わない"""
    p = df.groupby(keys + ["rec"], observed=True).agg(n=("rec", "size"), **{c: (c, "median") for c in cols}).reset_index()
    p = p[p.n >= 50]
    if "bt" in cols and "ft" in cols: p["差"] = p.bt - p.ft
    agg = {c: (c, "median") for c in cols + (["差"] if "差" in p else [])}
    return p.groupby(keys, observed=True).agg(録画=("rec", "nunique"), **agg)


print("0. Sympetrum・紫外: 空気の力の大きさと背・前の軸の成分（裏返りも含む、速さ 0.3 m/s 超、0.8 m 以内）")
mrows = []
for lit, bulbs, name in COND[:3]:
    for r, tr in fabian_io.tracks(D, species=(2,), lighting=lit, bulbs=bulbs):
        if len(tr["t"]) < 15: continue
        a = air_force(tr)
        m = tr["flying"] & np.isfinite(a).all(1) & (tr["speed"] > 0.3) & np.isfinite(tr["range"]) & (tr["range"] < 0.8)
        if m.sum() < 10: continue
        mrows.append(pd.DataFrame(dict(cond=name, rec=int(r.Recording), mag=np.linalg.norm(a[m], axis=1),
                                       a_d=(a[m] * tr["dorsal"][m]).sum(1), a_f=(a[m] * tr["forward"][m]).sum(1))))
M = pd.concat(mrows, ignore_index=True)
pm = M.groupby(["cond", "rec"]).agg(mag=("mag", "median"), a_d=("a_d", "median"), a_f=("a_f", "median")).reset_index()
gm = pm.groupby("cond").agg(録画=("rec", "nunique"), mag=("mag", "median"), a_d=("a_d", "median"), a_f=("a_f", "median"), mag_lo=("mag", "min"), mag_hi=("mag", "max"))
print(gm.round(2).to_string(), "\n")
for cond, row in gm.iterrows():
    OUT[f"mag|{cond}"] = {k: float(row[k]) for k in ("mag", "a_d", "a_f", "mag_lo", "mag_hi")} | {"rec": int(row["録画"])}

print("0b. Sympetrum・紫外: 灯りが真横から少し上（仰角 −20〜+45°）に見えるときの背・力の傾きと、体の中で力が前へ回る角（裏返りも含む）")
srows = []
for lit, bulbs, name in COND[:3]:
    for r, tr in fabian_io.tracks(D, species=(2,), lighting=lit, bulbs=bulbs):
        if len(tr["t"]) < 15: continue
        a = air_force(tr)
        m = (tr["flying"] & np.isfinite(a).all(1) & np.isfinite(tr["range"]) & (tr["range"] > 0.1) & (tr["range"] < 0.8)
             & (tr["light_elev"] > -20) & (tr["light_elev"] < 45))
        if m.sum() < 50: continue
        A = a[m]; mag = np.linalg.norm(A, axis=1)
        srows.append(pd.DataFrame(dict(cond=name, rec=int(r.Recording), mag=mag, ft=np.degrees(np.arccos(np.clip(A[:, 2] / mag, -1, 1))),
                                       bt=90 - tr["dorsum_elev"][m], fwd=np.degrees(np.arctan2((A * tr["forward"][m]).sum(1), (A * tr["dorsal"][m]).sum(1))))))
SS = pd.concat(srows, ignore_index=True)
ps = SS.groupby(["cond", "rec"]).agg(**{c: (c, "median") for c in ("mag", "ft", "bt", "fwd")}).reset_index()
gs = ps.groupby("cond").agg(録画=("rec", "nunique"), **{c: (c, "median") for c in ("mag", "ft", "bt", "fwd")})
print(gs.round(1).to_string(), "\n")
for cond, row in gs.iterrows():
    OUT[f"side|{cond}"] = {k: float(row[k]) for k in ("mag", "ft", "bt", "fwd")}

print("1. 種 × 条件（背・力は鉛直からの傾き、度。力は m/s²）")
g = per_rec(F, ["sp", "cond"], ["bt", "ft", "mag", "spd"])
print(g.round(1).to_string(), "\n")
for (sp, cond), row in g.iterrows():
    OUT[f"fvb|{sp}|{cond}"] = dict(rec=int(row["録画"]), bt=float(row.bt), ft=float(row.ft), diff=float(row["差"]), mag=float(row.mag))

S = F[(F.sp == "Sympetrum") & F.cond.str.startswith("紫外")]
print("2. Sympetrum・紫外: 位置ごと（灯りの仰角 ±10° で分けた）")
g = per_rec(S, ["cond", "pos"], ["ft", "bt", "vz"])
print(g.round(1).to_string(), "\n")
for (cond, pos), row in g.iterrows():
    OUT[f"pos|{cond}|{pos}"] = dict(bt=float(row.bt), ft=float(row.ft), diff=float(row["差"]), vz=float(row.vz))
print("2b. Sympetrum・紫外: 灯りからの距離ごと")
g = per_rec(S.assign(rb=pd.cut(S["dist"], [0.1, 0.2, 0.3, 0.5, 0.8])), ["cond", "rb"], ["ft", "bt"])
print(g.round(1).to_string(), "\n")
for (cond, rb), row in g.iterrows():
    OUT[f"dist|{cond}|{rb.left}-{rb.right}"] = dict(bt=float(row.bt), ft=float(row.ft), diff=float(row["差"]))

print("3. Sympetrum・紫外: 灯りの仰角（正＝灯りが上）ごとの上下の速さ m/s")
S = S.assign(b=pd.cut(S["elev"], [-90, -45, -20, -5, 5, 20, 45, 90]))
print(per_rec(S, ["b", "cond"], ["vz"]).vz.round(2).unstack(1).to_string(), "\n")

print("4. Sympetrum: 機首と 100 ms 後・前の加速の相関と和（録画ごとの中央値）。hp は 0.5 秒より遅い変化を抜いたもの")
for hp in (False, True):
  for lit, bulbs, name in COND[:4]:
    per = {}
    for r, tr in fabian_io.tracks(D, species=(2,), lighting=lit, bulbs=bulbs):
        s = pd.Series(tr["speed"]).rolling(5, center=True).mean().to_numpy(); ds = np.gradient(s, 0.00417); n = tr["nose_elev"]
        ok = tr["flying"] & np.isfinite(ds) & np.isfinite(n)
        if name != "暗闇": ok &= np.isfinite(tr["range"]) & (tr["range"] < 0.8)
        if ok.sum() < 200: continue
        if hp:   # 中心の 0.5 秒（120 コマ）の移動平均を引く。飛跡の中のゆっくりした共変は前後同符号の相関を作り、和を押し上げるため
            sub = lambda a: a - pd.Series(np.where(ok, a, np.nan)).rolling(120, center=True, min_periods=60).mean().to_numpy()
            x = sub(n); y = sub(ds); ok = ok & np.isfinite(x) & np.isfinite(y)
        else:
            x = n - np.nanmean(n[ok]); y = ds - np.nanmean(ds[ok])
        k = 24; mm = ok[:-k] & ok[k:]
        if mm.sum() > 100:
            # 後: 機首(t) と 加速(t+100ms)、前: 機首(t) と 加速(t−100ms)
            per.setdefault(int(r.Recording), []).append((np.corrcoef(x[:-k][mm], y[k:][mm])[0, 1], np.corrcoef(x[k:][mm], y[:-k][mm])[0, 1]))
    v = [np.median([c[0] for c in cs]) for cs in per.values()]
    b = [np.median([c[1] for c in cs]) for cs in per.values()]
    sm = [x + y for x, y in zip(v, b)]
    # 機首は時間反転で変わらず、加速は符号が変わる。逆再生しても同じ統計の過程なら 後 = −前 になり、和が 0。和が時間の向きのしるし
    print(f"  {'hp ' if hp else ''}{name}: 録画 {len(v)}、後 {np.median(v):+.2f}（範囲 {min(v):+.2f}〜{max(v):+.2f}、正 {sum(x > 0 for x in v)}/{len(v)}）、前 {np.median(b):+.2f}、和 {np.median(sm):+.2f}（{min(sm):+.2f}〜{max(sm):+.2f}）")
    OUT[f"noseacc{'_hp' if hp else ''}|{name}"] = dict(rec=len(v), median=float(np.median(v)), lo=float(min(v)), hi=float(max(v)), pos=int(sum(x > 0 for x in v)),
                                  before=float(np.median(b)), sum=float(np.median(sm)), sum_lo=float(min(sm)), sum_hi=float(max(sm)))
json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "force_vs_back.json"), "w"), ensure_ascii=False, indent=0)
print("force_vs_back.json に書いた")
