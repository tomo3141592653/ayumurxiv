"""灯りの虫: 拡張模型 B の方位差（背と灯りの方位差）を速さの区切りで分ける（2026-11-12、判定は plan_posture.md に先に書いた）。
観察の az_by_speed.py と同じ範囲（0.15〜0.5 m・灯りの仰角 0〜35°・速さの区切り 0.6〜2.1 m/s）。虫ごとに区切りの中に 50 ステップ以上いれば中央値、その中央値の中央値。
模型の設定は compare_table.py の B と model_airforce.py の上向き（表2・表3と同じ）。同時に回すのは 2 本まで。
使い方（リポジトリ直下から）: python3 ayumu-lab/research/insect-light/az_model_by_speed.py → az_model_by_speed.json"""
import os, sys, json, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
SET = {"tube": ("tubew", dict(K1="6", K2="1", VT="2.0", PEXP="0.5", PEXP_GEOM="max", G2="5")),
       "down": ("bdown", dict(K1="6", K2="1", VT="1.5", PEXP="0.5", HALF="100", G2="5")),
       "up": ("bup", dict(K1="6", K2="1", VT="1.3", PEXP="0.5", HALF="100", GLOW="0.3", G2="5"))}
SB = [0.6, 0.9, 1.2, 1.5, 1.8, 2.1]; DT = 0.00125
tmp = tempfile.mkdtemp(prefix="az_model_")


def run(lamp, seed):
    shape, base = SET[lamp]; out = os.path.join(tmp, f"{lamp}_{seed}.npy")
    extra = dict(kv.split("=") for kv in os.environ.get("EXTRA", "").split(",") if kv)   # 例 EXTRA=FCAP=30,FCAP_V0=1.0,FCAP_V1=1.8
    env = dict(os.environ, **base, **extra, DT=str(DT), DUMP=out)
    subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "300", str(seed), "1.0", shape], env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    R = np.load(out); os.remove(out)
    m = (R[:, 10] > 0.15) & (R[:, 10] < 0.5) & (R[:, 2] > 0) & (R[:, 2] < 35) & np.isfinite(R[:, 4])
    R = R[m]; res = {}
    for i in range(len(SB) - 1):
        mb = (R[:, 7] > SB[i]) & (R[:, 7] <= SB[i + 1]); meds, vzs, des = [], [], []
        for b in np.unique(R[mb, 0]):
            sel = mb & (R[:, 0] == b)
            if sel.sum() >= 50: meds.append(float(np.median(R[sel, 4]))); vzs.append(float(np.median(R[sel, 8]))); des.append(float(np.median(R[sel, 3])))
        res[f"{SB[i]}-{SB[i+1]}"] = dict(med=(float(np.median(meds)) if meds else None), n=len(meds),
                                          vz=(float(np.median(vzs)) if vzs else None), dorsum_elev=(float(np.median(des)) if des else None))
    allmed = [float(np.median(R[R[:, 0] == b, 4])) for b in np.unique(R[:, 0]) if (R[:, 0] == b).sum() >= 50]
    spd = [float(np.median(R[R[:, 0] == b, 7])) for b in np.unique(R[:, 0]) if (R[:, 0] == b).sum() >= 50]
    return lamp, seed, dict(by_speed=res, all=float(np.median(allmed)), n=len(allmed), speed_med=float(np.median(spd)),
                            speed_q=[float(np.percentile(spd, 10)), float(np.percentile(spd, 90))])


jobs = [(l, s) for l in SET for s in (1, 2, 3)]
OUT = {}
with ThreadPoolExecutor(2) as ex:
    for lamp, seed, d in ex.map(lambda a: run(*a), jobs):
        OUT[f"{lamp}|{seed}"] = d
        print(lamp, seed, f"全体 {d['all']:.0f}°（{d['n']}匹）速さ {d['speed_med']:.2f} [{d['speed_q'][0]:.2f}〜{d['speed_q'][1]:.2f}]",
              "  ".join(f"{b}:{(f'{v[chr(109)+chr(101)+chr(100)]:.0f}° vz{v[chr(118)+chr(122)]:+.2f}' if v['med'] is not None else '—')}({v['n']})" for b, v in d["by_speed"].items()), flush=True)
json.dump(OUT, open(os.environ.get("OUTJSON") or os.path.join(here, "az_model_by_speed.json"), "w"), ensure_ascii=False, indent=1)
