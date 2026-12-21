"""§4.1: 桁数ごとに、8基数の平均の ε·D·ln b（予測は 1）と、その標準誤差を二通りに出す。
(a) モンテカルロの誤差だけ（各セルの s.e. を伝播）  (b) 基数間のばらつき（標本標準偏差/√8）。
D は m·x の桁数 d + log_b x*（x* は x = (M/2)·D を解いた値）。入力 out/mc_sweep.txt"""
import math
from collections import defaultdict

rows = defaultdict(list)
for line in open('out/mc_sweep.txt'):
    p = line.split('|')[0].split()
    b, d, mean, se = int(p[0]), int(p[2]), float(p[4]), float(p[6])
    M = b - 1
    D = d
    for _ in range(50):
        D = d + math.log(M * D / 2, b)
    k = D * math.log(b)
    rows[d].append((b, (mean - 1) * k, se * k))
for d in sorted(rows):
    r = rows[d]
    n = len(r)
    avg = sum(x for _, x, _ in r) / n
    se_mc = math.sqrt(sum(s * s for _, _, s in r)) / n
    sd = math.sqrt(sum((x - avg) ** 2 for _, x, _ in r) / (n - 1))
    print(f'd={d:4d} bases={n} mean eps*D*ln b = {avg:6.2f}  MC s.e. of mean = {se_mc:5.2f}  between-base s.d. = {sd:5.2f} (s.d./sqrt(n) = {sd/math.sqrt(n):5.2f})  cells: ' + ' '.join(f'{b}:{x:.1f}±{s:.1f}' for b, x, s in sorted(r)))
