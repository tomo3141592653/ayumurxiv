"""灯りの虫: 固定した二つの模型（元の模型 A・拡張模型 B）と観察（Sympetrum・紫外線）を、距離の区切りごとに一表にする（企画の査読2回目、2026-11-11）。
使い方（リポジトリ直下から）: uv run python ayumu-lab/research/insect-light/compare_table.py <Motion Capture Data のフォルダ> [種=1,2,3] > 表.md
観察は録画の回ごとの中央値の中央値と [四分位]。模型は虫ごとの中央値の中央値、種ごとに出して範囲を書く。灯りの仰角は 0〜35° にそろえる。"""
import sys, os, glob, json, subprocess, itertools
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, scipy.io as sio

D = sys.argv[1]
SEEDS = [int(s) for s in (sys.argv[2] if len(sys.argv) > 2 else "1,2,3").split(",")]
BINS = [(0.1, 0.2), (0.2, 0.3), (0.3, 0.5), (0.5, 0.8)]
here = os.path.dirname(os.path.abspath(__file__))
MODELS = {
    "A": {"管": ("tubew", dict(K1="4", K2="3", VT="1.25")),
          "下向き": ("down", dict(K1="4", K2="3", VT="1.25"))},
    "B": {"管": ("tubew", dict(K1="6", K2="1", VT="2.0", PEXP="0.5", PEXP_GEOM="max", G2="5")),
          "下向き": ("bdown", dict(K1="6", K2="1", VT="1.5", PEXP="0.5", HALF="100", G2="5"))},
}
if os.environ.get("WITH_C") == "1":   # 探索中の模型 C（高さを保つ推力 ALT、強い背光反応、G2 0。2026-11-11 20:3x に見てから選んだ組）
    MODELS["C"] = {"管": ("tubew", dict(K1="20", K2="1", VT="2.0", PEXP="0.5", PEXP_GEOM="max", G2="0", ALT="1")),
                   "下向き": ("bdown", dict(K1="20", K2="1", VT="1.5", PEXP="0.5", HALF="100", G2="0", ALT="1"))}
KEYS = ("azdiff", "dorsum_elev", "speed", "vz", "n_insects")


def run_model(model, lamp, b, seed):
    shape, env = MODELS[model][lamp]
    e = dict(os.environ, **env, RRANGE=f"{b[0]},{b[1]}", ERANGE="0,35")
    e.setdefault("DT", "0.00125")   # 論文の表は収束を確かめた刻みで出す（0.01 では元の模型の下向きの灯りのそばが 94° で収束していなかった、dt_check.py）
    for k in ("PEXP", "PEXP_GEOM", "G2", "HALF", "GLOW", "TENT", "ROLLONLY", "SAT", "EXCL_ABOVE", "CAP", "TUBE_N", "ALT"):
        if k not in env: e.pop(k, None)
    out = subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "1000", str(seed), "1.0", shape], env=e, capture_output=True, text=True).stdout.strip().splitlines()[-1]
    return (model, lamp, b, seed), json.loads(out)


def observed():
    ms = pd.read_csv(os.path.join(D, "Supplementary_MocapMastersheet.csv"))
    files = sorted(glob.glob(os.path.join(D, "MocapTrack_*.mat")))
    rows = []
    for i, f in enumerate(files):
        r = ms.iloc[i]
        if r.Species != 2 or r.Lighting != 1 or r.Bulb not in (1, 2): continue
        d = sio.loadmat(f, squeeze_me=True, struct_as_record=False)["Mocap3DData"]
        rg = d.lightRange / 1000.0
        l = d.LOS / np.linalg.norm(d.LOS, axis=1, keepdims=True); lel = np.degrees(np.arcsin(np.clip(l[:, 2], -1, 1)))
        z = d.bodyZaxis / np.linalg.norm(d.bodyZaxis, axis=1, keepdims=True)
        v = np.asarray(d.vel, float); sp = np.linalg.norm(v, axis=1)
        sp_m = sp / 1000; vz = v[:, 2] / 1000   # 速度はすべて mm/s（飛跡ごとに推すと、止まっている時間の長い飛跡が換算されない）
        base = (d.DOF6_Flag == 1) & (d.animalNotFlying == 0) & np.isfinite(rg) & (lel > 0) & (lel < 35)
        for b in BINS:
            m = base & (rg > b[0]) & (rg < b[1])
            if m.sum() < 10: continue
            zz, ll = z[m], l[m]
            az = np.degrees(np.abs(np.angle(np.exp(1j * (np.arctan2(zz[:, 1], zz[:, 0]) - np.arctan2(ll[:, 1], ll[:, 0]))))))
            rows.append(dict(lamp="管" if r.Bulb == 1 else "下向き", b=b, rec=r.Recording, azdiff=np.median(az),
                             dorsum_elev=np.median(np.degrees(np.arcsin(np.clip(zz[:, 2], -1, 1)))), speed=np.nanmedian(sp_m[m]), vz=np.nanmedian(vz[m])))
    t = pd.DataFrame(rows).groupby(["lamp", "b", "rec"]).median(numeric_only=True).reset_index()
    return t


obs = observed()
jobs = [(m, lamp, b, s) for m in MODELS for lamp in ("管", "下向き") for b in BINS for s in SEEDS]
with ThreadPoolExecutor(2) as ex:
    res = dict(ex.map(lambda j: run_model(*j), jobs))

out_json = os.environ.get("TABLE_JSON")
if out_json:   # 論文の数の差し込み（paper_numbers.py）が読む
    json.dump({f"{m}|{lamp}|{b[0]}-{b[1]}|{sd}": v for (m, lamp, b, sd), v in res.items()}, open(out_json, "w"), ensure_ascii=False, indent=0)
print("# 灯りの虫: 固定した二つの模型と観察の比べ（Sympetrum・紫外線・灯りの仰角 0〜35°）\n")
print("A＝元の模型（k1=4・k2=3・vt 1.25、下向きは灯りの高さで光を切る）。B＝拡張模型（k1=6・k2=1・p=0.5・G2=5、管は最も明るい点、電球は照射角 200°、vt 管 2.0・下向き 1.5）。")
print(f"観察は録画の回ごとの中央値の中央値 [四分位]（回数）。模型は種 {','.join(map(str, SEEDS))} の値の範囲。\n")
names = dict(azdiff="方位差", dorsum_elev="背の仰角", speed="速さ m/s", vz="上下の速さ m/s", n_insects="残った虫")
for lamp in ("管", "下向き"):
    print(f"## {lamp}\n")
    print("| 量 | 区切り m | 観察 | " + " | ".join(MODELS) + " |\n|---|---|---|" + "---|" * len(MODELS))
    for k in KEYS:
        for b in BINS:
            o = obs[(obs.lamp == lamp) & (obs.b == b)]
            if k == "n_insects": os_ = f"{len(o)} 回"
            else:
                s = o[k]; f = (lambda x: f"{x:.2f}") if k in ("speed", "vz") else (lambda x: f"{x:.1f}")
                os_ = f"{f(s.median())} [{f(s.quantile(.25))}–{f(s.quantile(.75))}]（{len(s)}）" if len(s) else "–"
            cell = []
            for m in MODELS:
                vals = [res[(m, lamp, b, sd)][k] for sd in SEEDS]
                vals = [v for v in vals if v is not None]
                if not vals: cell.append("–"); continue
                lo, hi = min(vals), max(vals)
                cell.append(f"{lo:g}" if lo == hi else f"{lo:g}〜{hi:g}")
            print(f"| {names[k]} | {b[0]}〜{b[1]} | {os_} | " + " | ".join(cell) + " |")
    print()
