"""Fabian 2024 のモーションキャプチャ（MocapTrack_*.mat）を読む1か所。単位と軸はここで決め、集計の側では推さない（2026-11-11）。

- 長さ: position・lightRange は mm → m に直す。速度 vel・speed は mm/s → m/s に直す（すべての飛跡で mm/s。飛跡ごとに推すと、止まっている時間の長い飛跡で誤る）
- 軸: 機首 = bodyYaxis、横 = bodyXaxis、背 = bodyZaxis（速度の向きとの内積、右手系、pitchAngle = bodyY の仰角は test_axes.py で確かめた）。著者の飛行模型のコードは bodX が前なので、名前が逆になっている
- LOS は虫から灯りへの向き（灯りの中心の固定点）。灯りの仰角は LOS の仰角（正なら灯りが上＝虫が灯りより下）
- 種: 1=Noctua pronuba、2=Sympetrum striolatum、4=Aeshna mixta、5=Attacus lorquinii、8=Daphnis nerii。照明 1=紫外線、2=白色 LED。灯り（Bulb）1=管、2=下向き、3=上向き
"""
import os, glob
import numpy as np, pandas as pd, scipy.io as sio

SPECIES = {1: "Noctua", 2: "Sympetrum", 4: "Aeshna", 5: "Attacus", 8: "Daphnis"}
BULB = {1: "管", 2: "下向き", 3: "上向き"}


def _unit(a):
    a = np.asarray(a, float)
    return a / np.linalg.norm(a, axis=1, keepdims=True)


def tracks(D, species=None, lighting=None, bulbs=None):
    """条件に合う飛跡を (台帳の行, 飛跡の dict) で順に返す。species・lighting・bulbs は値の組（None なら絞らない）。"""
    ms = pd.read_csv(os.path.join(D, "Supplementary_MocapMastersheet.csv"))
    files = sorted(glob.glob(os.path.join(D, "MocapTrack_*.mat")))
    for i, f in enumerate(files):
        r = ms.iloc[i]
        if species is not None and r.Species not in species: continue
        if lighting is not None and r.Lighting not in lighting: continue
        if bulbs is not None and r.Bulb not in bulbs: continue
        yield r, load(f)


def load(f):
    d = sio.loadmat(f, squeeze_me=True, struct_as_record=False)["Mocap3DData"]
    vel = np.asarray(d.vel, float) / 1000.0
    los = _unit(d.LOS)
    out = dict(
        t=np.asarray(d.timeSeries, float),
        pos=np.asarray(d.position, float) / 1000.0,
        vel=vel, speed=np.linalg.norm(vel, axis=1),
        range=np.asarray(d.lightRange, float) / 1000.0,
        los=los, light_elev=np.degrees(np.arcsin(np.clip(los[:, 2], -1, 1))),
        forward=_unit(d.bodyYaxis), lateral=_unit(d.bodyXaxis), dorsal=_unit(d.bodyZaxis),
        pitch=np.asarray(d.pitchAngle, float), roll=np.asarray(d.rollAngle, float),
        flying=(np.asarray(d.DOF6_Flag) == 1) & (np.asarray(d.animalNotFlying) == 0),
    )
    out["dorsum_elev"] = np.degrees(np.arcsin(np.clip(out["dorsal"][:, 2], -1, 1)))
    out["nose_elev"] = np.degrees(np.arcsin(np.clip(out["forward"][:, 2], -1, 1)))
    z, l = out["dorsal"], los
    out["theta"] = np.degrees(np.arccos(np.clip((z * l).sum(1), -1, 1)))
    out["azdiff"] = np.degrees(np.abs(np.angle(np.exp(1j * (np.arctan2(z[:, 1], z[:, 0]) - np.arctan2(l[:, 1], l[:, 0]))))))
    with np.errstate(invalid="ignore", divide="ignore"):
        out["flight_elev"] = np.degrees(np.arcsin(np.clip(vel[:, 2] / out["speed"], -1, 1)))
    return out
