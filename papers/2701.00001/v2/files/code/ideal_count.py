"""ideal_census.py の出力（runs/ideal/N<N>_s*.jsonl）から結び目の型ごとの数を数え、ln(P_71/P_K)(N) を出して Xiong ほか 2021 表1 と比べる。
型は |Δ(t)|（6点）と3色の塗り分けの次元で決める（6_1 は塗り分けの次元2だけにして 9_46 を除く。8_20 の欄は3重分岐被覆の 2-階数 c32 で 10_140 などの混ざりを補正）。8_20 は Δ が 3_1#3_1 と同じで、塗り分けの次元が 2（8_20）か 3（3_1#3_1）かで分ける。
使い方: uv run --no-project --with numpy python ideal_count.py N"""
import sys, glob, json, math, collections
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


SIG = {sig(c): k for k, c in POLY.items()}
N = sys.argv[1]
# 付録B の表は乱数 300 未満の本だけ（301 以降は 8_21 用の別の本で、c821_count.py が数える）
L = [json.loads(l) for f in sorted(glob.glob('runs/ideal/N%s_s*.jsonl' % N)) if int(f.split('_s')[-1].split('.')[0]) < 300 for l in open(f)]
cnt = collections.Counter()
for x in L:
    k = SIG.get(tuple(round(v, 2) for v in x['v']), 'other')
    if k == '8_20|3_1#3_1': k = '8_20' if x['c3'] == 2 else ('3_1#3_1' if x['c3'] == 3 else 'other')
    # 6_1 と 9_46 は Δ が同じ（2−5t+2t²）。塗り分けの次元は 6_1 が2、9_46 が3なので、次元が2でないものを除く
    if k == '6_1' and x['c3'] != 2: cnt['6_1/c3=%d' % x['c3']] += 1; k = 'other'
    cnt[k] += 1
    if k == '8_20' and 'c32' in x: cnt['8_20/c32=%d' % x['c32']] += 1
tot = len(L)
print('N=%s  samples %d  unknot %.3f  trefoil %.3f' % (N, tot, cnt['0_1'] / tot, cnt['3_1'] / tot))
print('knot   count     P        ln(P_71/P_K) ± SE    Xiong ln(C_71/C_K)')
for k in list(POLY) + ['8_20', '3_1#3_1']:
    if k == '8_20|3_1#3_1' or k not in cnt and k not in ('8_20',): continue
    c = cnt[k]
    if c == 0: print('%-12s 0' % k); continue
    r = math.log(cnt['7_1'] / c) if cnt['7_1'] else float('nan')
    se = math.sqrt(1 / c + 1 / cnt['7_1']) if cnt['7_1'] else float('nan')
    xi = ('%+.2f' % (XIONG[k] - XIONG['7_1'])) + (' ± %.2f' % XERR[k] if k in XERR else '') if k in XIONG else ''
    print('%-12s %6d  %.2e   %+.2f ± %.2f      %s' % (k, c, c / tot, r, se, xi))
print('other', cnt['other'])
# 8_20 の欄には、同じ Δ と塗り分けを持つ 10_140・12n_56 などが混ざる。3重分岐被覆の H1 の 2-階数（c32、8_20 は2、10_140 などは4）を
# 記録した標本で混ざりの割合を出し、8_20 を補正する（12n_812・13交点の一部は c32 も同じで分けられない）。
a, b = cnt['8_20/c32=2'], cnt['8_20/c32=4']
if a + b:
    f = b / (a + b); c = cnt['8_20'] * (1 - f)
    se = math.sqrt(1 / max(c, 1) + 1 / cnt['7_1'] + (b / (a + b) ** 2 / max(1 - f, 1e-9)) if a else 1)
    print('8_20 の欄の c32: 2 が %d, 4 が %d（混ざり %.3f）→ 補正した 8_20: ln(P_71/P_820) = %+.2f ± %.2f' % (a, b, f, math.log(cnt['7_1'] / c), se))
# 7_1 の数の揺れを消すため、7交点7種の合計を基準にし、Xiong の7種の値で ln(C_71/C_7合計) に戻す
S7 = ['7_%d' % i for i in range(1, 8)]
c7 = sum(cnt[k] for k in S7)
off = math.log(math.exp(-XIONG['7_1']) / sum(math.exp(-XIONG[k]) for k in S7))
f20 = (b / (a + b)) if a + b else 0.0
print('7交点合計を基準（ln(C_71/C_7合計)=%.3f を Xiong から）:' % off)
for k, c in [('8_1', cnt['8_1']), ('8_19', cnt['8_19']), ('8_20（補正）', cnt['8_20'] * (1 - f20))]:
    if c: print('  %-12s %+.2f ± %.2f' % (k, off + math.log(c7 / c), math.sqrt(1 / c7 + 1 / c)))
