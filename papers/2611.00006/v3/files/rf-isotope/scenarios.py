"""同位体で置き換えたときの ν_max（numax.py）。どれも磁場の向きは z, x, y の3本、置き換え前も同じ3本で比べる。
13C の結合は Pazera ほか 2023 の補足 表S2（mT、c13_tensors_mT.json）を 28.025 MHz/mT で MHz に直す。13C は I=1/2。
使い方: python scenarios.py <名前>（名前を並べると順に計算）。結果は1行ずつ出す。"""
import sys, json, numpy as np
import numax as X

C13 = {k: np.array(v).reshape(3, 3) * 28.025 for k, v in json.load(open("c13_tensors_mT.json")).items()}
F7 = ["N5", "N10", "H8", "H1'", "H1''"]
T4 = ["HB1", "HE1", "NE1", "HE3"]

def with_c13(nuc, names):
    return nuc + [(0.5, C13[n]) for n in names]

S = {
    "FAD15": lambda: X.build(X.FAD),
    "FAD15_D": lambda: X.build(X.FAD, deut="all"),
    "FAD15_15N": lambda: X.build(X.FAD, n15="all"),
    "FAD15_D15N": lambda: X.build(X.FAD, deut="all", n15="all"),
    "TRP12": lambda: X.build(X.TRP),
    "TRP12_D": lambda: X.build(X.TRP, deut="all"),
    "TRP12_15N": lambda: X.build(X.TRP, n15="all"),
    "TRP12_D15N": lambda: X.build(X.TRP, deut="all", n15="all"),
    # 市販の標識リボフラビン（ピリミジン環 13C4・15N2）: C2, C4, C4a, C10a と N1, N3
    "FAD15_ribo13C4_15N2": lambda: with_c13(X.build(X.FAD, n15=("N1", "N3")), ["C2", "C4", "C4a", "C10a"]),
    # 7核の模型に 13C を足して増え方を見る
    "FAD7": lambda: X.build(X.FAD, keep=F7),
    "FAD7_15N": lambda: X.build(X.FAD, keep=F7, n15="all"),
    "FAD7_D": lambda: X.build(X.FAD, keep=F7, deut="all"),
    # 核を増やして小さい模型の結論が保たれるか（FAD7 + H6・H7メチル3核）
    "FAD9": lambda: X.build(X.FAD, keep=F7 + ["H6", "H7"]),
    "FAD9_15N": lambda: X.build(X.FAD, keep=F7 + ["H6", "H7"], n15="all"),
    # Trp 4核の模型（HB1・HE1・NE1・HE3、論文 83.5 MHz）
    "TRP4": lambda: X.build(X.TRP, keep=T4),
    "TRP4_D": lambda: X.build(X.TRP, keep=T4, deut="all"),
    "TRP4_15N": lambda: X.build(X.TRP, keep=T4, n15="all"),
    "FAD7_13Call": lambda: with_c13(X.build(X.FAD, keep=F7), list(C13)),
    "FAD7_13C_big3": lambda: with_c13(X.build(X.FAD, keep=F7), ["C8", "C6", "C5a"]),
    # 下限の目安: 同じ3か所を等方成分（トレース/3）だけにする
    "FAD7_13C_big3_iso": lambda: X.build(X.FAD, keep=F7) + [(0.5, np.eye(3) * np.trace(C13[n]) / 3) for n in ["C8", "C6", "C5a"]],
}

# 13C を1か所ずつ（7核の模型）
for _n in C13:
    S[f"FAD7_13C_{_n}"] = (lambda n: (lambda: with_c13(X.build(X.FAD, keep=F7), [n])))(_n)

S["FAD7_13C_C8_C6"] = lambda: with_c13(X.build(X.FAD, keep=F7), ["C8", "C6"])

S["FAD7_D15N"] = lambda: X.build(X.FAD, keep=F7, deut="all", n15="all")
S["TRP4_D15N"] = lambda: X.build(X.TRP, keep=T4, deut="all", n15="all")

S["FAD8"] = lambda: X.build(X.FAD, keep=F7 + ["H6"])
S["TRP6"] = lambda: X.build(X.TRP, keep=T4 + ["HZ2", "HD1"])
S["TRP5"] = lambda: X.build(X.TRP, keep=T4 + ["HZ2"])

if __name__ == "__main__":
    for name in sys.argv[1:]:
        nuc = S[name]()
        N, a, m, b = X.numax(nuc, 3)
        print(f"{name:22s} 次元 {N:>10,d}  ν_max 最小/平均/最大 {a:7.2f} / {m:7.2f} / {b:7.2f} MHz", flush=True)
