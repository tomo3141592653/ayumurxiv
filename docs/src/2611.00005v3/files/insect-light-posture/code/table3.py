"""灯りの虫: 論文の表3（上向きの電球の上での裏返り）を、模型の設定ごとに乱数の種 1〜3 で出す（2026-11-11）。
使い方（リポジトリ直下から）: uv run python ayumu-lab/research/insect-light/table3.py > ayumu-lab/research/insect-light/table3_20261111.json
灯りから 0.15〜0.5 m（灯りの仰角は絞らない）。inverted_above は灯りより上にいるコマのうち背が水平より下の割合（全コマをまとめた値）。"""
import sys, os, json, subprocess
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__))
B = dict(K1="6", K2="1", VT="1.3", PEXP="0.5", HALF="100", GLOW="0.3")
CONF = {
    "A": ("up", dict(K1="4", K2="3", VT="1.25")),
    "B_G2_5": ("bup", dict(B, G2="5")),
    "B_G2_2": ("bup", dict(B, G2="2")),
    "B_G2_0": ("bup", dict(B, G2="0")),
    "paper_15_1": ("up", dict(K1="15", K2="1", K3="15", VT="3.5")),
}
CLEAR = ("K1", "K2", "K3", "VT", "PEXP", "PEXP_GEOM", "G2", "HALF", "GLOW", "TENT", "ROLLONLY", "SAT", "EXCL_ABOVE", "CAP", "TUBE_N", "ERANGE")
def run(job):
    name, seed = job; shape, env = CONF[name]
    e = {k: v for k, v in os.environ.items() if k not in CLEAR}; e.update(env, RRANGE="0.15,0.5")
    e.setdefault("DT", "0.00125")   # 論文の表は収束を確かめた刻みで出す（0.01 では元の模型の下向きの灯りのそばが 94° で収束していなかった、dt_check.py）
    out = subprocess.run([sys.executable, os.path.join(here, "fabian_model.py"), "1000", str(seed), "1.0", shape], env=e, capture_output=True, text=True).stdout.strip().splitlines()[-1]
    return f"{name}|{seed}", json.loads(out)
with ThreadPoolExecutor(2) as ex:
    res = dict(ex.map(run, [(n, s) for n in CONF for s in (1, 2, 3)]))
print(json.dumps(res, ensure_ascii=False, indent=0))
