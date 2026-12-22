"""尾の上りの長さ PAD を |v|+10 から 4 倍に伸ばしても score が変わらないか（12/17）。
語は F=44 の最小の語の自由区間を最大3か所反転した近傍と乱択の語。"""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import direct_cpsat_17 as D
head = open(os.path.join(D.ROOT, 'cB_word17s.txt')).read().strip()[:294]
base = '++++--+++---+--++++-+++-+--+++--+-+-++-+--+-'  # 時刻294..337（先頭36文字＋尾8文字）
def sc(v, pad):
    D.PAD = pad
    return D.score(head + v, 15)
n = 0; caseB = 0; diff = 0
random.seed(5)
words = []
L = len(base)
for k in (1, 2, 3):
    for pos in itertools.combinations(range(L), k):
        w = list(base)
        for i in pos: w[i] = '+' if w[i] == '-' else '-'
        words.append(''.join(w))
for _ in range(4000):
    words.append(''.join(random.choice('+-') if random.random() < .5 else base[i] for i in range(L)))
for v in words:
    a = sc(v, len(v) + 10)
    if a is None: 
        b = sc(v, 4 * len(v))
        n += 1
        if b is not None: diff += 1; print('差', v, a, b)
        continue
    b = sc(v, 4 * len(v)); n += 1; caseB += 1
    if a != b: diff += 1; print('差', v, a, b)
print(f'語 {n}、PAD=|v|+10 で Case B の語 {caseB}、PAD を4倍にして score が変わった語 {diff}')
