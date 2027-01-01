"""8_21 の理想鎖の値 ln(P_71/P_821)(N) を数える。8_21 は Alexander が 3_1#4_1 と同じ（|Δ| の6点も同じ）で、
3重分岐被覆の H1 の 2-階数 c32 で分ける: 8_21 は 2、3_1#4_1 は 2+2 = 4（分岐被覆は連結和で直和）。
c32 を det 15 の欄で記録した標本（ideal_census.py、2027-01-01 17:00 以降の版）だけを使う。
基準は 7_1 と、7交点7種の合計（Xiong ほか 2021 の値で ln(C_71/C_7合計) に戻す。ideal_count.py と同じ）。
使い方: code/ で uv run --no-project --with numpy python c821_count.py N seed [seed ...]"""
import sys, json, math, collections
import numpy as np
TS = np.exp(2j * np.pi * np.array([1 / 2, 1 / 3, 1 / 4, 1 / 5, 2 / 5, 1 / 7]))
POLY = {  # Alexander 多項式の係数（低次から）。KnotInfo / Rolfsen
    '0_1': [1], '3_1': [1, -1, 1], '4_1': [1, -3, 1], '5_1': [1, -1, 1, -1, 1], '5_2': [2, -3, 2],
    '6_1': [2, -5, 2], '6_2': [1, -3, 3, -3, 1], '6_3': [1, -3, 5, -3, 1],
    '7_1': [1, -1, 1, -1, 1, -1, 1], '7_2': [3, -5, 3], '7_3': [2, -3, 3, -3, 2], '7_4': [4, -7, 4],
    '7_5': [2, -4, 5, -4, 2], '7_6': [1, -5, 7, -5, 1], '7_7': [1, -5, 9, -5, 1],
    '8_1': [3, -7, 3], '8_19': [1, -1, 0, 1, 0, -1, 1], '8_20|3_1#3_1': [1, -2, 3, -2, 1], '8_21|3_1#4_1': [1, -4, 5, -4, 1],
}
XIONG = {'3_1': 4.84, '4_1': 6.36, '5_1': 7.41, '5_2': 6.83, '6_1': 7.93, '6_2': 7.87, '6_3': 8.37, '7_1': 9.88, '7_2': 9.10, '7_3': 9.25,
         '7_4': 9.74, '7_5': 8.82, '7_6': 8.64, '7_7': 9.45, '8_1': 10.19, '8_19': 9.83}  # −ln C_K（表1）
XERR = {'8_1': 0.38, '8_19': 0.21}


def sig(c):
    return tuple(round(abs(np.polyval(c[::-1], t)), 2) for t in TS)



N = sys.argv[1]; seeds = sys.argv[2:]
S = {sig(c): k for k, c in POLY.items()}
cnt = collections.Counter(); tot = 0
for s in seeds:
    for l in open('runs/ideal/N%s_s%s.jsonl' % (N, s)):
        x = json.loads(l); tot += 1
        k = S.get(tuple(round(v, 2) for v in x['v']), 'other')
        if k == '8_21|3_1#4_1':
            k = {2: '8_21', 4: '3_1#4_1'}.get(x.get('c32'), '8_21|3_1#4_1 c32=%s' % x.get('c32'))
        cnt[k] += 1
print('N=%s seeds %s samples %d' % (N, ' '.join(seeds), tot))
for k in ['7_1', '8_21', '3_1#4_1'] + [k for k in cnt if k.startswith('8_21|')]:
    print('  %-22s %d' % (k, cnt[k]))
S7 = ['7_%d' % i for i in range(1, 8)]
c7 = sum(cnt[k] for k in S7)
off = math.log(math.exp(-XIONG['7_1']) / sum(math.exp(-XIONG[k]) for k in S7))
a = cnt['8_21']
if a and cnt['7_1']:
    print('ln(P_71/P_821): 7_1 基準 %+.3f ± %.3f、7交点合計基準 %+.3f ± %.3f' % (
        math.log(cnt['7_1'] / a), math.sqrt(1 / a + 1 / cnt['7_1']), off + math.log(c7 / a), math.sqrt(1 / a + 1 / c7)))
