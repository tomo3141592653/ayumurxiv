"""8_19 と 7_1 の同じ n の差 ln(p_71/p_819) = ln(C_71/C_819) を SC の窓（u_8_19_*）から出し、
固定した予言（predict8_20261231.txt: 二項の模型 −0.13、交点数の模型 +1.48）と比べる。
使い方: code/ で uv run --no-project --with numpy python f819.py [seeds...]（既定 61 62 63 64）"""
import sys, glob, math, os, statistics as st, numpy as np
import stitch as S
seeds = sys.argv[1:] or ['61', '62', '63', '64']
def runs(k, nwin):
    out = []
    for s in seeds:
        if len(glob.glob('runs/u_%s_*_s%s.lng' % (k, s))) >= nwin:
            out.append((s, S.stitch_windows(k, 'runs/u_%s_*_s%s.lng' % (k, s))))
    return dict(out)
A = runs('7_1', 7); B = runs('8_19', 7)
common = sorted(set(A) & set(B))
print('seeds 7_1', sorted(A), '8_19', sorted(B), 'common', common)
for s in common: print(s, 'max n 7_1', max(A[s]), '8_19', max(B[s]))
NS = [n for n in range(400, 2201, 100)]
rows = []
for n in NS:
    d = [A[s][n] - B[s][n] for s in common if n in A[s] and n in B[s]]
    if len(d) >= 2: rows.append((n, st.mean(d), st.stdev(d) / math.sqrt(len(d)), d))
print('\n  n    ln(C_71/C_819)   seedごと')
for n, m, e, d in rows: print('%5d  %+.3f ± %.3f   %s' % (n, m, e, ' '.join('%+.2f' % x for x in d)))
pick = [r for r in rows if 1500 <= r[0] <= 2000]
if pick: print('\nn=1500..2000 平均 %+.3f ± %.3f' % (st.mean(r[1] for r in pick), st.mean(r[2] for r in pick)))
POW = float(os.environ.get('POW', '0.5'))
if len(rows) >= 4 and len(common) >= 2:
    n = np.array([r[0] for r in rows], float); X = np.c_[np.ones_like(n), 1 / n ** POW]
    ints = [np.linalg.lstsq(X, np.array([A[s][int(m)] - B[s][int(m)] for m in n]), rcond=None)[0][0] for s in common]
    print('a + b/n^%.1f の n→∞: %+.2f ± %.2f（seedごと %s）' % (POW, st.mean(ints), st.stdev(ints) / math.sqrt(len(ints)), ' '.join('%+.2f' % v for v in ints)))
print('予言: 二項の模型 −0.13、交点数の模型 +1.48（球の鎖の値はまだ無い）')
