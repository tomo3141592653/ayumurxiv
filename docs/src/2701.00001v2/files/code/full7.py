"""7交点7種の同じ n の差 ln(p_a/p_b) を、窓だけのつなぎ（stitch_windows）から出し、
ロープ長の当てはめ（傾き 0.323）と SC の最短の長さの当てはめ（傾き 0.485）の予言と比べる。
使い方: code/ で uv run --no-project python full7.py [seeds...]（既定 61 62 63 64）"""
import sys, glob, math, statistics as st
import stitch as S
K = ['7_1', '7_2', '7_3', '7_4', '7_5', '7_6', '7_7']
ROP = {'7_1': 9.26, '7_2': 10.05, '7_3': 10.07, '7_4': 10.18, '7_5': 10.50, '7_6': 10.64, '7_7': 10.62}  # s*ΔRop（3₁ 基準の ln C）
IDm = {'7_1': 9.88, '7_2': 9.10, '7_3': 9.25, '7_4': 9.74, '7_5': 8.82, '7_6': 8.64, '7_7': 9.45}  # -ln C（理想鎖、Xiong ほか 2021 表1）
RP = {'7_1': 61.4067, '7_2': 63.8556, '7_3': 63.9285, '7_4': 64.2687, '7_5': 65.2560, '7_6': 65.6924, '7_7': 65.6086}  # ロープ長（Ashton ほか）
SP = 0.1876  # twoterm.py の s'
NMIN = {'7_1': 44, '7_2': 46, '7_3': 44, '7_4': 44, '7_5': 46, '7_6': 46, '7_7': 44}
seeds = sys.argv[1:] or ['61', '62', '63', '64']
F = {}
for k in K:
    runs = []
    for s in seeds:
        fs = glob.glob('runs/u_%s_*_s%s.lng' % (k, s))
        if len(fs) < 7: continue
        runs.append(S.stitch_windows(k, 'runs/u_%s_*_s%s.lng' % (k, s)))
    F[k] = runs
    print(k, 'seeds complete:', len(runs), 'max n:', [max(r) for r in runs])
def diff(a, b, n):  # ln(p_a/p_b) = ln(C_a/C_b)（C は三葉結び目に対する出やすさ）
    va = [r[n] for r in F[a] if n in r]; vb = [r[n] for r in F[b] if n in r]
    if len(va) < 2 or len(vb) < 2: return None
    return st.mean(va) - st.mean(vb), math.hypot(st.stdev(va) / math.sqrt(len(va)), st.stdev(vb) / math.sqrt(len(vb)))
NS = range(1500, 2001, 100)
for base in ['7_1', '7_4']:
    print('\nln(C_%s/C_k) = ln(p_%s/p_k), n=1500..2000 平均（誤差は n ごとの SE の平均）' % (base, base))
    print('knot   measured        rope   minlen  twoterm | per n')
    for k in K:
        if k == base: continue
        r = [diff(base, k, n) for n in NS]; r = [x for x in r if x]
        if not r: print(k, 'no data'); continue
        m = st.mean(x[0] for x in r); e = st.mean(x[1] for x in r)
        print('%s  %+.3f ± %.3f   %+.2f   %+.2f   %+.2f  | %s' % (k, m, e, ROP[k] - ROP[base], 0.485 * (NMIN[k] - NMIN[base]),
              (IDm[base] - IDm[k]) * -1 + SP * (RP[k] - RP[base]),
              ' '.join('%+.2f' % x[0] for x in r)))
