"""Fabian et al. 2024 (Nat. Commun.) の飛行模型を Python に移したもの（元: Figshare 10.6084/m9.figshare.24771978 の Example_Flight_Model.m、CC BY 4.0）。
灯りは原点の点。体の向きは毎ステップ3つの回転を順にかける: 背(bodZ)を灯りへの視線へ k1·dt、背を真上へ k2·dt、体軸(bodX)を速度へ k3·dt。
推力は体に固定（前へ fwd、背へ dors）、重力と二乗の抵抗（c=g/vt²）で速度が決まる。元のコードの応答の遅れ td=1 ステップも入れる。
灯りから 0.1〜0.8 m の姿勢の角（灯りの仰角・背の仰角・背と灯りの方位差・θ）を、虫ごとの中央値の中央値で出し、Fabian のモーションキャプチャ（fabian_theta_split.py）と比べる。

使い方（リポジトリ直下から）: python ayumu-lab/research/insect-light/fabian_model.py [N] [seed] [start_half] [shape]
  start_half: 出発点の立方体の半辺（m、元のコードの乱数の例は 5）。shape: iso（元のまま）| down（灯りより上では灯りへ背を向けない）| up（灯りより下では向けない）| tube（長さ 45 cm の縦の管、いちばん近い点）| tubew（同、9 点の明るさの和）| bdown・bup（照射角のある電球、半照射角 HALF 度で k1 を滑らかに弱める）
  母数は論文の例（k1=15, k2=1, k3=15 /s, vt=3.5 m/s, 前 5・背 15 m/s²）。環境変数 K1 K2 K3 VT FWD DORS で変えられる。
"""
import sys, os, json
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
half = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
shape = sys.argv[4] if len(sys.argv) > 4 else "iso"
E = os.environ.get
K1, K2, K3 = float(E("K1", 15)), float(E("K2", 1)), float(E("K3", 15))
VT, FWD, DORS = float(E("VT", 3.5)), float(E("FWD", 5)), float(E("DORS", 15))
DT, T = float(E("DT", "0.01")), 5.0   # 刻み（秒、既定 0.01）と計算の長さ
RR = [float(x) for x in E("RRANGE", "0.1,0.8").split(",")]   # 測る距離の範囲（m）
ER = [float(x) for x in E("ERANGE").split(",")] if E("ERANGE") else None
FLOOR = float(E("FLOOR", "0"))   # 床の反射の重み   # 測る灯りの仰角の範囲（度）
G = np.array([0, 0, -9.81]); dC = 9.81 / VT**2
rng = np.random.default_rng(seed)

def unit(a):
    return a / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-12)

def toward(frames, src, tgt, frac, cap=None):
    """frames（3×(N,3) のリスト）を、src を tgt へ角度の frac 倍だけ寄せる回転で回す（ロドリゲス）。"""
    ax = np.cross(src, tgt); s = np.linalg.norm(ax, axis=1); c = np.clip((src * tgt).sum(1), -1, 1)
    ang = np.arctan2(s, c) * frac
    if cap is not None:   # 回転の速さの上限（1ステップあたりのラジアン）
        ang = np.minimum(ang, cap)
    n = ax / np.maximum(s, 1e-12)[:, None]
    ca, sa = np.cos(ang)[:, None], np.sin(ang)[:, None]
    out = []
    for v in frames:
        out.append(v * ca + np.cross(n, v) * sa + n * (n * v).sum(1, keepdims=True) * (1 - ca))
    return out

pos = (rng.random((N, 3)) - 0.5) * 2 * half
hd = rng.random(N) * 2 * np.pi
vel = np.column_stack([np.cos(hd), np.sin(hd), np.zeros(N)]) * VT
X = np.tile([1.0, 0, 0], (N, 1)); Y = np.tile([0, 1.0, 0], (N, 1)); Z = np.tile([0, 0, 1.0], (N, 1))
# 元のコードは体の向きを [1,0,0] で始め、速度だけ乱数の向き。体軸は k3 で速度へ寄っていく
prev = None
_zs = np.linspace(-0.225, 0.225, int(os.environ.get("TUBE_N", "9"))); _d = np.hypot(0.3, _zs); I_TUBE_03 = float(np.mean((0.3 / _d) / _d**2))   # 管の真横 0.3 m の明るさ
rec = []
up = np.tile([0, 0, 1.0], (N, 1))
last_above = np.full(N, -1e9)   # 最後に灯りより上にいた時刻
NOISE, NTAU = float(E("NOISE", "0")), float(E("NTAU", "0.07"))   # 向きの揺らぎ（度/秒の標準偏差、相関時間 秒）。0 で元の模型
om = np.zeros((N, 3))
EXCL = float(E('EXCL_ABOVE', '0'))   # 測る直前この秒数のうちに灯りより上にいた虫を除く
for st in range(int(T / DT)):
    los = unit(-pos)
    if shape == "tube":   # 縦の管（長さ 45 cm、中心が原点）: 背を向ける先は管のいちばん近い点。測る角は観察と同じく中心への向き
        near = np.zeros_like(pos); near[:, 2] = np.clip(pos[:, 2], -0.225, 0.225)
        tgt_los = unit(near - pos)
    elif shape == "tubew":   # 縦の管（長さ 45 cm）を 9 点の和で: 各点への向きを 明るさ（1/距離²）×（管の軸から真横ほど強い sin）で重みづけて足す
        acc_l = np.zeros_like(pos)
        for zz in np.linspace(-0.225, 0.225, int(E("TUBE_N", "9"))):   # 管を何点で表すか（既定 9）
            dd = np.array([0, 0, zz]) - pos; rr = np.linalg.norm(dd, axis=1, keepdims=True) + 1e-6
            sn = np.hypot(dd[:, 0], dd[:, 1])[:, None] / rr
            acc_l += sn * dd / rr**3
            I_geom = (I_geom if zz > -0.225 else 0) + (sn[:, 0] / rr[:, 0]**2) / int(E("TUBE_N", "9"))
            I_max = np.maximum(I_max if zz > -0.225 else 0, sn[:, 0] / rr[:, 0]**2)   # いちばん明るい点
        tgt_los = unit(acc_l)
    else:
        tgt_los = los
    if FLOOR > 0:   # 床の反射: 背を向ける目標に、真下から来る広い光を足す。重み FLOOR は、灯りから 0.3 m の直射（1/0.3²）を 1 とした比
        rr = np.linalg.norm(pos, axis=1, keepdims=True) + 1e-6
        litf = (pos[:, 2:3] < 0) if shape == "down" else np.ones((N, 1), bool)
        tgt_los = unit(np.where(litf, tgt_los / rr**2, 0) + FLOOR / 0.09 * np.array([0, 0, -1.0]))
    if E("FVEC"):   # 力の向きを体の縦の断面の中で前へ回す: β = atan(FWD/DORS) + γ·φ、φ = 鉛直上向きを体の背・前の面に写した角 atan2(X_z, Z_z)（γ=FVEC、力の大きさは元のまま）
        gam = float(E("FVEC")); b0 = np.arctan2(FWD, DORS)
        beta = np.clip(b0 + gam * np.arctan2(X[:, 2], Z[:, 2]), np.radians(-30), np.radians(80))[:, None]
        acc = (Z * np.cos(beta) + X * np.sin(beta)) * np.hypot(FWD, DORS)
    elif E("ALT") == "1":   # 高さを保つ推力: 背が傾いて上向きの成分 Z_z が減った分、背の推力を 1/max(Z_z, 1/ALTCAP) 倍にする（逆さのときは増やさない）
        zc = Z[:, 2:3]; capc = float(E("ALTCAP", "3"))
        acc = X * FWD + Z * DORS * np.where(zc > 0, 1.0 / np.maximum(zc, 1.0 / capc), 1.0)
    else:
        acc = X * FWD + Z * DORS
    if E("FCAP"):   # 力の傾きの上限: 推力が鉛直から FCAP 度より倒れたら、大きさを保って鉛直へ寄せ、傾きを FCAP 度にする（観察の上向きの電球の横で背 71°・力 31°、2026-11-12）
        cap = np.radians(float(E("FCAP"))); mag = np.linalg.norm(acc, axis=1, keepdims=True); au = acc / np.maximum(mag, 1e-12)
        if E("FCAP_V0"):   # 速さで変わる上限（2026-11-12）: |v| が FCAP_V0 以下で FCAP、FCAP_V1 以上で上限なし（90°）、間は線形
            v0, v1 = float(E("FCAP_V0")), float(E("FCAP_V1", "1.8")); sp = np.linalg.norm(vel, axis=1)
            cap = cap + (np.pi / 2 - cap) * np.clip((sp - v0) / (v1 - v0), 0, 1)
        tl = np.arccos(np.clip(au[:, 2], -1, 1)); hz = au.copy(); hz[:, 2] = 0; hz = unit(hz)
        over = (tl > cap) & (tl < np.pi / 2)   # 推力が水平より下を向く（裏返った）ときは寄せない。裏返って落ちる振る舞いは残す
        newu = np.column_stack([hz[:, 0] * np.sin(cap), hz[:, 1] * np.sin(cap), np.cos(cap) * np.ones(N)])
        acc = np.where(over[:, None], newu * mag, acc)
    drag =-dC * np.linalg.norm(vel, axis=1, keepdims=True) * vel
    pos = pos + vel * DT
    vel = vel + DT * (acc + G + drag)
    if E("TENT") == "1":   # テント: 半径 1 m の円筒、床 −1.5 m、天井 +0.9 m。外へ出る速度の成分を反転
        rh = np.hypot(pos[:, 0], pos[:, 1]); out = rh > 1.0
        if out.any():
            nrm = np.column_stack([pos[out, 0] / rh[out], pos[out, 1] / rh[out], np.zeros(out.sum())])
            vn = (vel[out] * nrm).sum(1, keepdims=True); vel[out] = vel[out] - 2 * np.maximum(vn, 0) * nrm
            pos[out, :2] *= (1.0 / rh[out])[:, None]
        lo = pos[:, 2] < -1.5; vel[lo, 2] = np.abs(vel[lo, 2]); pos[lo, 2] = -1.5
        hi = pos[:, 2] > 0.9; vel[hi, 2] = -np.abs(vel[hi, 2]); pos[hi, 2] = 0.9
    if prev is not None:
        plos, pZ, pX, pvel = prev
        lit = np.ones(N, bool)
        if shape == "down": lit = plos[:, 2] > 0     # 灯りが上に見える（虫が灯りより下）ときだけ光が届く
        if shape == "downcut": lit = plos[:, 2] > np.cos(np.radians(float(E("CUT", "60"))))   # 笠のある下向き: 真下から CUT 度より外へは光が出ない
        if shape == "up": lit = plos[:, 2] < 0
        f1 = np.where(lit, K1 * DT, 0.0)
        if shape in ("bdown", "bup"):   # 照射角のある電球: 灯りから虫への向きが電球の軸（下向き=真下、上向き=真上）から α のとき、k1 に (cos α − cos A)/(1 − cos A) をかける。A=HALF（度）
            ax_z = -1.0 if shape == "bdown" else 1.0
            ca = (-plos[:, 2]) * ax_z   # 灯りから虫への向き = −plos
            cA = np.cos(np.radians(float(E("HALF", "120"))))
            f1 = K1 * DT * np.maximum(np.clip((ca - cA) / (1 - cA), 0, 1), float(E("GLOW", "0")))   # GLOW: 照射角の外にも残る、電球本体のぼんやりした光の重み
        if E("PEXP"):   # 明るさで強さが変わる背光反応: k1 に (0.3/r)^(2p)（明るさ ∝ 1/r²、0.3 m で 1）をかけ、5 倍で頭打ち
            rr_ = np.linalg.norm(prev_pos, axis=1)
            rel = (0.3 / np.maximum(rr_, 1e-3)) ** 2   # 点の灯りの明るさ（0.3 m で 1）
            if E("PEXP_GEOM") == "1" and shape == "tubew":   # 管は9点の明るさの平均を、真横 0.3 m の値で割る（線の光源なので近くでは 1/r に近い）
                rel = prev_I / I_TUBE_03
            if E("PEXP_GEOM") == "max" and shape == "tubew":   # 管の明るさを、いちばん明るい点の明るさで（真横 0.3 m で 1）
                rel = prev_Imax * 0.09
            f1 = f1 * np.minimum(rel ** float(E("PEXP")), float(E("CAP", "5")))   # 頭打ち CAP 倍
        g2 = float(E("G2", "0"))   # 傾きで強まる戻り: k2·(1 + G2·(傾き/90°)²)
        tilt = np.arccos(np.clip(pZ[:, 2], -1, 1)) / (np.pi / 2)
        if E("FALLGATE") == "1":   # 落下で強まる戻り（Fabian ら 2021 の受け身の立て直しは落下に頼る）: G2 の項に下へ向かう速さの割合 clip(−vz/|v|, 0, 1) を掛ける
            g2 = g2 * np.clip(-unit(pvel)[:, 2], 0, 1)
        f2 = K2 * DT * (1 + g2 * tilt**2)
        if E("WTA") == "1":   # 強い方が勝つ統合（Verbe ら 2023）: 虫ごとに、背を灯りへ向ける回転と背を鉛直へ戻す回転のうち強い方だけをかける
            win = f1 >= f2; f1 = np.where(win, f1, 0.0); f2 = np.where(win, 0.0, f2)
        if E("ROLLONLY") == "1":   # 背を灯りへ向ける回転を、体軸まわりの横倒しだけにする（灯りの向きを体軸に垂直な面へ写してから寄せる）
            pl = plos - (plos * pX).sum(1, keepdims=True) * pX
            ok = np.linalg.norm(pl, axis=1) > 1e-6
            pl = np.where(ok[:, None], unit(pl), pZ)
            X, Y, Z = toward([X, Y, Z], pZ, pl, f1)
        else:
            X, Y, Z = toward([X, Y, Z], pZ, plos, f1, cap=np.radians(float(E('SAT'))) * DT if E('SAT') else None)   # SAT: 背を灯りへ向ける回転の上限（度/秒）、目の飽和の代わり
        X, Y, Z = toward([X, Y, Z], pZ, up, f2)
        vtgt = unit(pvel)
        if E("AOA") == "1":   # 迎え角: 体軸を寄せる先を、速度の向きを鉛直の面の中で上へ α(速さ) 回した向きにする（α は観察の管、Sympetrum・紫外の機首−飛ぶ向きの中央値、2026-11-12）
            al = np.radians(np.interp(np.linalg.norm(pvel, axis=1), [0.75, 1.25, 1.75, 2.25], [26.0, 14.5, 9.0, 5.0]))
            upp = up - (up * vtgt).sum(1, keepdims=True) * vtgt
            ok = np.linalg.norm(upp, axis=1) > 1e-6
            upp = np.where(ok[:, None], unit(upp), 0.0)
            vtgt = unit(vtgt * np.cos(al)[:, None] + upp * np.sin(al)[:, None])
        X, Y, Z = toward([X, Y, Z], pX, vtgt, np.full(N, K3 * DT))
    if NOISE > 0:   # 向きの揺らぎ: 角速度（3軸、度/秒の標準偏差 NOISE、相関時間 NTAU 秒）のオルンシュタイン＝ウーレンベック過程で体を回す
        om += (-om / NTAU) * DT + np.radians(NOISE) * np.sqrt(2 * DT / NTAU) * rng.standard_normal((N, 3))
        a = np.linalg.norm(om, axis=1) * DT; n = om / np.maximum(np.linalg.norm(om, axis=1), 1e-12)[:, None]
        ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]
        X, Y, Z = [v * ca + np.cross(n, v) * sa + n * (n * v).sum(1, keepdims=True) * (1 - ca) for v in (X, Y, Z)]
    prev =(tgt_los, Z.copy(), X.copy(), vel.copy()); prev_pos = pos.copy(); prev_I = I_geom.copy() if shape == "tubew" else None; prev_Imax = I_max.copy() if shape == "tubew" else None
    last_above[pos[:, 2] > 0] = st * DT
    if st * DT >= 1.0:   # 最初の 1 秒は捨てる
        r = np.linalg.norm(pos, axis=1); m = (r > RR[0]) & (r < RR[1])
        if EXCL > 0: m &= (st * DT - last_above) > EXCL
        if ER is not None:   # 灯りの仰角の範囲（観察と位置をそろえる。fabian_common_range.py と同じ切り方）
            le = np.degrees(np.arcsin(np.clip(-pos[:, 2] / np.maximum(r, 1e-9), -1, 1))); m &= (le > ER[0]) & (le < ER[1])
        if m.any():
            l = unit(-pos[m]); z = unit(Z[m])
            th = np.degrees(np.arccos(np.clip((z * l).sum(1), -1, 1)))
            lel = np.degrees(np.arcsin(np.clip(l[:, 2], -1, 1)))
            zel = np.degrees(np.arcsin(np.clip(z[:, 2], -1, 1)))
            az = np.degrees(np.abs(np.angle(np.exp(1j * (np.arctan2(z[:, 1], z[:, 0]) - np.arctan2(l[:, 1], l[:, 0]))))))
            ids = np.nonzero(m)[0]
            rec.append(np.column_stack([ids, th, lel, zel, az, pos[m, 2] > 0, z[:, 2] < 0, np.linalg.norm(vel[m], axis=1), vel[m, 2], np.degrees(np.arcsin(np.clip(unit(X[m])[:, 2], -1, 1))), r[m], (vel[m] * l).sum(1), np.full(m.sum(), st * DT), vel[m, 0], vel[m, 1], z[:, 0], z[:, 1], z[:, 2], unit(X[m])[:, 0], unit(X[m])[:, 1], unit(X[m])[:, 2]]))
R = np.vstack(rec) if rec else np.zeros((0, 21))
if E("DUMP"): np.save(E("DUMP"), R)   # コマごとの記録。測る範囲 RRANGE（既定 0.1〜0.8 m）・最初の1秒を除いたコマだけなので、範囲の境目をまたぐ出入りや滞在を数えるときは RRANGE=0.0,0.8 で回す（列: 虫, θ, 灯りの仰角, 背の仰角, 方位差, 灯りより上, 裏返り, 速さ, 上下の速さ, 機首の仰角, 距離, 灯りへ向かう速さ, 時刻 秒, 速度 x, 速度 y, 背の向き x・y・z, 前の向き x・y・z）
def per(col):
    if len(R) == 0: return None
    return round(float(np.median([np.median(R[R[:, 0] == i, col]) for i in np.unique(R[:, 0])])), 1)
out = dict(model="fabian2024", shape=shape, K1=K1, K2=K2, K3=K3, VT=VT, FWD=FWD, DORS=DORS, N=N, seed=seed, start_half=half,
           n_insects=int(len(np.unique(R[:, 0]))) if len(R) else 0, n_samples=int(len(R)),
           theta=per(1), light_elev=per(2), dorsum_elev=per(3), azdiff=per(4), speed=per(7), vz=per(8), nose_elev=per(9),
           above_frac=round(float(R[:, 5].mean()), 3) if len(R) else None,
           inverted=round(float(R[:, 6].mean()), 3) if len(R) else None,
           n_above=int(len(np.unique(R[R[:, 5] > 0, 0]))) if len(R) else 0,
           inverted_above=round(float(R[R[:, 5] > 0, 6].mean()), 3) if (len(R) and (R[:, 5] > 0).any()) else None)
print(json.dumps(out, ensure_ascii=False))
