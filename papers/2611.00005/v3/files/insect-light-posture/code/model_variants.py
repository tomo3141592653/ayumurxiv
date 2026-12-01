"""灯りの虫: 拡張模型 B の変形（背の推力 17.3、推力の傾きの上限 30°）を、管と上向きの電球で乱数の種 1〜3 で回し、論文の下書きの議論に使う量を JSON に出す（2026-11-12）。

量（灯りから 0.1〜0.8 m のコマ。記録は範囲 0〜0.8 m）:
  管: 高さ −0.1〜+0.2 m（管の横）にいる割合、高さの中央値、0.1〜0.2 m にいるコマの割合、0.1〜0.2 m の上下の速さ
  上向き: 灯りが −20〜+45° に見えるときの上下の速さ、速さの中央値、灯りより上での裏返りの割合、0.1〜0.8 m に来た虫の数
同時に回すのは 2 本まで（メモリ）。

使い方（リポジトリ直下から）: python3 ayumu-lab/research/insect-light/model_variants.py
"""
import os, sys, json, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
TUBE = dict(K1="6", K2="1", VT="2.0", PEXP="0.5", PEXP_GEOM="max", G2="5")
UP = dict(K1="6", K2="1", VT="1.3", PEXP="0.5", HALF="100", GLOW="0.3", G2="5")
VARIANTS = {"B": {}, "B_dors17": dict(DORS="17.3"), "B_fcap30": dict(FCAP="30"), "B_fcapv": dict(FCAP="30", FCAP_V0="1.0", FCAP_V1="1.8"), "B_fcapv2": dict(FCAP="15", FCAP_V0="0.6", FCAP_V1="1.8")}
if os.environ.get("VARS"): VARIANTS = {k: VARIANTS[k] for k in os.environ["VARS"].split(",")}
SEEDS = (1, 2, 3)
tmp = tempfile.mkdtemp(prefix="model_variants_")


def run(var, lamp, seed):
    base, shape = (TUBE, "tubew") if lamp == "tube" else (UP, "bup")
    out = os.path.join(tmp, f"{var}_{lamp}_{seed}.npy")
    env = dict(os.environ, **base, **VARIANTS[var], DT="0.00125", RRANGE="0.0,0.8", DUMP=out)
    subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "300", str(seed), "1.0", shape], env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    R = np.load(out); os.remove(out)
    r = R[:, 10]; ok = (r > 0.1) & (r < 0.8); z = -r * np.sin(np.radians(R[:, 2]))
    if lamp == "tube":
        near = (r > 0.1) & (r < 0.2)
        return dict(side=float(((z[ok] > -0.1) & (z[ok] < 0.2)).mean()), zmed=float(np.median(z[ok])),
                    near=float(near.sum() / ok.sum()), vz_near=float(np.median(R[near, 8])))
    le = R[:, 2]; side = ok & (le > -20) & (le < 45); ab = ok & (R[:, 5] == 1)
    return dict(vz_side=float(np.median(R[side, 8])), speed=float(np.median(R[ok, 7])),
                inv_above=float(R[ab, 6].mean()) if ab.any() else None, n=int(len(np.unique(R[ok, 0]))))


jobs = [(v, l, s) for v in VARIANTS for l in ("tube", "up") for s in SEEDS]
with ThreadPoolExecutor(2) as ex:
    res = list(ex.map(lambda j: (j, run(*j)), jobs))
OUT = {}
for (v, l, s), d in res:
    OUT.setdefault(f"{v}|{l}", {}).setdefault(str(s), d)
json.dump(OUT, open(os.environ.get("OUTJSON") or os.path.join(here, "model_variants.json"), "w"), ensure_ascii=False, indent=1)
for k, v in OUT.items():
    print(k, {s: {a: (round(b, 2) if isinstance(b, float) else b) for a, b in d.items()} for s, d in v.items()})
