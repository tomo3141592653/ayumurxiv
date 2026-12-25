"""灯りの虫: 模型 B の「正味の空気の力」（速度をならして差分した加速度 + g、抵抗を含む）を、観察（force_vs_back.py）と同じ平滑化・位置・集約で出す（2026-11-12、査読 4 回目の分析の指摘①）。
観察の加速度−重力は推力と抵抗の和なので、模型の推力の向き（18°）とは比べられない。模型でも同じ量を作って比べる。
量: (1) 背の傾きと力の傾きの差（裏返っていない・速さ 0.3 m/s 超・0.1〜0.8 m、虫ごとの差の中央値の中央値）
    (2) 灯りの仰角 −20〜+45° での背の傾き・力の傾き・体の中で力が前へ回る角（裏返りも含む、虫ごとの中央値の中央値）
    (3) 力の大きさ
平滑化は観察の 5 コマ（0.00417 s × 5 ≈ 21 ms）と同じ幅（刻み 0.00125 s で 17 ステップ）。
使い方（リポジトリ直下から）: python3 ayumu-lab/research/insect-light/model_airforce.py
"""
import os, sys, json, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
TUBE = dict(K1="6", K2="1", VT="2.0", PEXP="0.5", PEXP_GEOM="max", G2="5")
UP = dict(K1="6", K2="1", VT="1.3", PEXP="0.5", HALF="100", GLOW="0.3", G2="5")
VAR = {"B": {}, "B_dors17": dict(DORS="17.3"), "B_fcap30": dict(FCAP="30"), "B_fcapv": dict(FCAP="30", FCAP_V0="1.0", FCAP_V1="1.8"), "B_fcapv2": dict(FCAP="15", FCAP_V0="0.6", FCAP_V1="1.8")}
DT = 0.00125; W = round(5 * 0.00417 / DT)
tmp = tempfile.mkdtemp(prefix="model_airforce_")


def run(var, lamp, seed):
    base, shape = (TUBE, "tubew") if lamp == "tube" else (UP, "bup")
    out = os.path.join(tmp, f"{var}_{lamp}_{seed}.npy")
    env = dict(os.environ, **base, **VAR[var], DT=str(DT), RRANGE="0.0,0.8", DUMP=out)
    subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "300", str(seed), "1.0", shape], env=env,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    R = np.load(out); os.remove(out)
    diff, side, mag = [], [], []
    SB = [0.6, 0.9, 1.2, 1.5, 1.8, 2.1]; bd = {i: [] for i in range(5)}   # 速さの区切りごとの差（虫ごとの中央値）
    for i in np.unique(R[:, 0]):
        S = R[R[:, 0] == i]; t = S[:, 12]
        cut = np.nonzero(np.diff(t) > 1.5 * DT)[0] + 1
        for seg in np.split(np.arange(len(t)), cut):
            if len(seg) < 4 * W: continue
            Q = S[seg]; v = np.column_stack([Q[:, 13], Q[:, 14], Q[:, 8]])
            k = np.ones(W) / W; vs = np.column_stack([np.convolve(v[:, j], k, mode="same") for j in range(3)])
            A = np.gradient(vs, DT, axis=0) + np.array([0, 0, 9.81]); A[:W] = np.nan; A[-W:] = np.nan
            z = Q[:, 15:18]; f = Q[:, 18:21]; r = Q[:, 10]; el = Q[:, 2]; spd = Q[:, 7]
            ok = np.isfinite(A).all(1) & (r > 0.1) & (r < 0.8)
            M = np.linalg.norm(A, axis=1); ft = np.degrees(np.arccos(np.clip(A[:, 2] / np.maximum(M, 1e-9), -1, 1)))
            bt = 90 - Q[:, 3]
            m1 = ok & (z[:, 2] > 0) & (spd > 0.3)
            if m1.sum() >= 50: diff.append(np.median(bt[m1] - ft[m1])); mag.append(np.median(M[m1]))
            for bi in range(5):
                mb = m1 & (spd > SB[bi]) & (spd <= SB[bi + 1])
                if mb.sum() >= 50: bd[bi].append(np.median(bt[mb] - ft[mb]))
            m2 = ok & (el > -20) & (el < 45)
            if m2.sum() >= 50:
                fwd = np.degrees(np.arctan2((A[m2] * f[m2]).sum(1), (A[m2] * z[m2]).sum(1)))
                side.append((np.median(bt[m2]), np.median(ft[m2]), np.median(fwd)))
    sd = np.array(side) if side else np.full((1, 3), np.nan)
    return dict(n=len(diff), diff=float(np.median(diff)), mag=float(np.median(mag)), n_side=len(side),
                side_bt=float(np.median(sd[:, 0])), side_ft=float(np.median(sd[:, 1])), side_fwd=float(np.median(sd[:, 2])), diff_by_speed={f'{SB[i]}-{SB[i+1]}': (float(np.median(v)) if v else None) for i, v in bd.items()}, n_by_speed={f'{SB[i]}-{SB[i+1]}': len(v) for i, v in bd.items()})


jobs = [(v, l, s) for v in (os.environ.get("VARS", ",".join(VAR)).split(",")) for l in ("tube", "up") for s in (1, 2, 3)]
OUT = {}
with ThreadPoolExecutor(2) as ex:
    for (v, l, s), d in zip(jobs, ex.map(lambda j: run(*j), jobs)):
        OUT[f"{v}|{l}|{s}"] = d; print(v, l, s, {a: (round(b, 1) if isinstance(b, float) else b) for a, b in d.items() if a not in ('diff_by_speed', 'n_by_speed')}, {k: (round(x, 1) if x is not None else None) for k, x in d['diff_by_speed'].items()}, d['n_by_speed'], flush=True)
json.dump(OUT, open(os.path.join(here, os.environ.get("OUTJSON", "model_airforce.json")), "w"), ensure_ascii=False, indent=1)
