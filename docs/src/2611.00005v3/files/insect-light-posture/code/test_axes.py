"""灯りの虫: 姿勢の角の式と、Fabian のモーションキャプチャの軸の向きを確かめる単体テスト（2026-11-11、企画の査読2回目の指摘）。
使い方（リポジトリ直下から）: uv run python ayumu-lab/research/insect-light/test_axes.py [Motion Capture Data のフォルダ]
フォルダを渡すとデータの軸も見る（Y が前、Z が背、右手系か）。渡さなければ式だけを見る。"""
import sys, os, glob
import numpy as np


def angles(z, l):
    """背 z と灯りへの向き l（どちらも (N,3) の単位ベクトル）から θ・灯りの仰角・背の仰角・方位差（度）を返す。
    fabian_model.py と fabian_common_range.py が使っているのと同じ式。"""
    th = np.degrees(np.arccos(np.clip((z * l).sum(1), -1, 1)))
    lel = np.degrees(np.arcsin(np.clip(l[:, 2], -1, 1)))
    zel = np.degrees(np.arcsin(np.clip(z[:, 2], -1, 1)))
    az = np.degrees(np.abs(np.angle(np.exp(1j * (np.arctan2(z[:, 1], z[:, 0]) - np.arctan2(l[:, 1], l[:, 0]))))))
    return th, lel, zel, az


def u(*v):
    a = np.array(v, float)
    return (a / np.linalg.norm(a))[None, :]


def check(name, got, want, tol=1e-6):
    ok = abs(got - want) <= tol
    print(("OK  " if ok else "NG  ") + f"{name}: {got:.4f}（期待 {want}）")
    return ok


results = []
# 1. 背が灯りをまっすぐ向く → θ=0、方位差 0
th, lel, zel, az = angles(u(1, 0, 1), u(1, 0, 1))
results += [check("背が灯りを向く θ（arccos は 1 のそばで丸めが大きいので許容 0.001°）", th[0], 0, tol=1e-3), check("背が灯りを向く 方位差", az[0], 0)]
# 2. 灯りが真横（仰角 0）、背は真上 → θ=90、灯りの仰角 0、背の仰角 90
th, lel, zel, az = angles(u(0, 0, 1), u(1, 0, 0))
results += [check("背が真上・灯りが真横 θ", th[0], 90), check("灯りの仰角", lel[0], 0), check("背の仰角", zel[0], 90)]
# 3. 背を灯りと反対の水平へ倒す → 方位差 180
th, lel, zel, az = angles(u(-1, 0, 0), u(1, 0, 0))
results += [check("背が灯りと逆向き 方位差", az[0], 180), check("背が水平 背の仰角", zel[0], 0)]
# 4. 方位差は ±180 で折り返す（350° と 10° の差は 20°）
a1, a2 = np.radians(350), np.radians(10)
th, lel, zel, az = angles(u(np.cos(a1), np.sin(a1), 0.3), u(np.cos(a2), np.sin(a2), 0.1))
results += [check("方位差の折り返し", az[0], 20, tol=1e-4)]
# 5. 灯りが斜め上 30°
th, lel, zel, az = angles(u(0, 0, 1), u(np.cos(np.radians(30)), 0, np.sin(np.radians(30))))
results += [check("灯りの仰角 30°", lel[0], 30, tol=1e-6)]

if len(sys.argv) > 1:
    import pandas as pd, scipy.io as sio
    D = sys.argv[1]
    ms = pd.read_csv(os.path.join(D, "Supplementary_MocapMastersheet.csv"))
    files = sorted(glob.glob(os.path.join(D, "MocapTrack_*.mat")))
    dots = {"X": [], "Y": [], "Z": []}; hand = []; pitch_eq = []; fly_sp = []; rest_med = []
    for i, f in enumerate(files):
        r = ms.iloc[i]
        if r.Lighting != 1 or r.Bulb not in (1, 2, 3): continue
        d = sio.loadmat(f, squeeze_me=True, struct_as_record=False)["Mocap3DData"]
        v = np.asarray(d.vel, float); sp = np.linalg.norm(v, axis=1)
        m = (d.DOF6_Flag == 1) & (d.animalNotFlying == 0) & (sp > np.nanmedian(sp) * 0.5)
        if m.sum() < 10: continue
        vu = v[m] / sp[m, None]
        fly_sp.append(np.nanmedian(sp[(d.DOF6_Flag == 1) & (d.animalNotFlying == 0)])); rest_med.append(np.nanmedian(sp))
        ax = {k: getattr(d, f"body{k}axis")[m] for k in "XYZ"}
        ax = {k: a / np.linalg.norm(a, axis=1, keepdims=True) for k, a in ax.items()}
        for k in "XYZ": dots[k].append(np.nanmedian((ax[k] * vu).sum(1)))
        hand.append(np.nanmedian((np.cross(ax["X"], ax["Y"]) * ax["Z"]).sum(1)))
        pitch_eq.append(np.nanmedian(np.abs(np.asarray(d.pitchAngle, float)[m] - np.degrees(np.arcsin(np.clip(ax["Y"][:, 2], -1, 1))))))
    med = {k: float(np.median(v)) for k, v in dots.items()}
    print(f"データ: 速度の向きとの内積の中央値 X {med['X']:.2f} / Y {med['Y']:.2f} / Z {med['Z']:.2f}（飛跡 {len(hand)}）")
    results += [check("データ: 前は Y（内積 > 0.7）", float(med["Y"] > 0.7), 1.0),
                check("データ: X と Z は速度とほぼ直交（|内積| < 0.35）", float(abs(med["X"]) < 0.35 and abs(med["Z"]) < 0.35), 1.0)]
    h = float(np.median(hand)); print(f"データ: (X×Y)·Z の中央値 {h:.3f}（+1 なら右手系、−1 なら左手系）")
    results += [check("データ: 軸は直交系（|(X×Y)·Z| ≈ 1）", float(abs(abs(h) - 1) < 0.05), 1.0)]
    pe = float(np.median(pitch_eq)); print(f"データ: |pitchAngle − bodyY の仰角| の中央値 {pe:.3f}°")
    results += [check("データ: pitchAngle は bodyY の仰角（差 < 1°）", float(pe < 1), 1.0)]

if len(sys.argv) > 1:
    fs = float(np.nanmedian(fly_sp)); lo = float(np.nanmin(rest_med))
    print(f"データ: 飛んでいるコマの速さの中央値 {fs:.0f}（飛跡ごとの中央値の中央値）、飛跡全体の中央値のいちばん小さいもの {lo:.1f}")
    results += [check("データ: 速度は mm/s（飛んでいるコマの中央値が 300〜5000）", float(300 < fs < 5000), 1.0)]
    # 飛跡全体の中央値で単位を推すと、止まっている時間の長い飛跡で 50 を下回り換算を誤る（11/11 にやった）。それが起こりうることを残しておく
    print(f"注意: 飛跡全体の中央値が 50 未満の飛跡 {int(np.sum(np.array(rest_med) < 50))} 本。単位は飛跡ごとに推さず、常に 1000 で割る")

# fabian_io.py（読み込みの1か所）が同じ答えを出すか
if len(sys.argv) > 1:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fabian_io
    sps, dots_y = [], []
    for r, tr in fabian_io.tracks(sys.argv[1], lighting=(1,), bulbs=(1, 2, 3)):
        m = tr["flying"] & (tr["speed"] > 0.3)
        if m.sum() < 10: continue
        sps.append(np.nanmedian(tr["speed"][m]))
        vu = tr["vel"][m] / tr["speed"][m, None]
        dots_y.append(np.nanmedian((tr["forward"][m] * vu).sum(1)))
    s_med, y_med = float(np.median(sps)), float(np.median(dots_y))
    print(f"fabian_io: 飛んでいるコマの速さの中央値 {s_med:.2f} m/s、機首と速度の内積 {y_med:.2f}")
    results += [check("fabian_io: 速さは m/s（0.3〜5）", float(0.3 < s_med < 5), 1.0), check("fabian_io: forward が機首（内積 > 0.7）", float(y_med > 0.7), 1.0)]

print(f"\n{sum(results)}/{len(results)} 通過")
sys.exit(0 if all(results) else 1)
