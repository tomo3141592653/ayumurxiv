# 査読(b): 凝集体を T行列（smuthi、多粒子の厳密な散乱）で解き、Cabs・Csca・g を波長ごとに tm_results.jsonl へ足す
# 一次粒子 30nm（半径15nm）、屈折率 1.95+0.79i（一定、sumi_km.py と同じ）、媒質 空気、lmax=2、向き2つ×偏光2つの平均
import json, os, sys, time, numpy as np
from tm_core import cross_sections
from aggregate import make_aggregate
OUT = "tm_results.jsonl"
done = set()
if os.path.exists(OUT):
    for l in open(OUT): d = json.loads(l); done.add((d["N"], d["Df"], d["lam"], d.get("lmax", 2)))
# 1000粒を lmax=2 で結合行列ごと持つと約8GBで OOM になった（2026-10-20 05:37）。1000粒は lmax=1（行列 約0.6GB）、
# その差を測るため200粒の詰まった方も lmax=1 で回す
jobs = [(200, 2.8, 2), (200, 1.8, 2), (200, 2.8, 1), (1000, 2.8, 1), (1000, 1.8, 1)]
for N, Df, lmax in jobs:
    X = make_aggregate(N, Df, seed=1) * 15.0
    lams = (400, 450, 500, 550, 600, 650, 700) if (N <= 200 and lmax == 2) else (400, 500, 600, 700)  # 1000粒は1波長1時間を超えるので減らす
    nd = 2 if N <= 200 else 1
    for lam in lams:
        if (N, Df, lam, lmax) in done: continue
        t = time.time()
        ca, cs, g = cross_sections(X, 15.0, 1.95 + 0.79j, float(lam), lmax=lmax, ndir=nd, seed=2)
        with open(OUT, "a") as f:
            f.write(json.dumps(dict(N=N, Df=Df, lam=lam, lmax=lmax, ndir=nd, Cabs=ca, Csca=cs, g=g, sec=round(time.time() - t, 1))) + "\n")
        print(N, Df, lmax, lam, ca, cs, g, round(time.time() - t), "s", flush=True)
