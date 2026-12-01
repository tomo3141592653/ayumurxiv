"""同じ核・同じ双極子で、天然と 2H+15N の 75–85 MHz の重み（式1、/状態）を並べる。
核は rf-cutoff-isotope の leb23 テンソルを置換前の強さ順に FAD k 個・Trp m 個選ぶ（pair_fast.py と同じ選び方）。
使い方: python same_model_ratio.py k m"""
import sys, json, numpy as np
import hist_pair as P
GE = 28.025; R = "../rf-cutoff-isotope/"
def load(f, keep, sub):
    nuc = []
    for v in json.load(open(f))['data'].values():
        T = np.array(v['hfc']) * GE; I = 1.0 if v['element'] == '14N' else 0.5
        nuc.append([I, T, v['element']])
    nuc = sorted(nuc, key=lambda t: -np.linalg.norm(t[1], 2) * t[0])[:keep]
    out = []
    for I, T, el in nuc:
        if sub and el == '1H': T, I = T * 0.15351, 1.0
        if sub and el == '14N': T, I = T * -1.40275, 0.5
        out.append((I, T))
    return out
k, m = int(sys.argv[1]), int(sys.argv[2])
edges = np.array([0, 25, 50, 75, 85, 100, 116, 140, 150, 400])
res = {}
for sub in (False, True):
    N, tot = P.histogram(load(R + "leb23_fad.json", k, sub), load(R + "leb23_trp.json", m, sub), edges, True)
    res[sub] = (N, tot[3] / N)
print(f"FAD{k}・Trp{m}  天然 次元 {res[False][0]} 75–85 {res[False][1]:.2e}  2H+15N 次元 {res[True][0]} 75–85 {res[True][1]:.2e}  比 1/{res[False][1]/max(res[True][1],1e-30):.1f}", flush=True)
