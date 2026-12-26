"""17 の語の s′ 直前の上り坂が L4（x−4）を通る時刻（295）に、L4 より下への谷（原始的な Dyck の谷、長さ ≤ 2·NMAX）を
最大 3 つ並べて差し込み、帯の和が下がる語を総当たりで探す。谷の中の下りは L4, L5 が帯の中、L6 以下は帯の外。
python3 excursion_insert.py 担当番号 担当数"""
import sys, os, re, subprocess, itertools
w = open('../cB_word17s.txt').read().strip(); CUT = 295
NMAX = int(os.environ.get('NMAX', '6'))
def prim(n):
    """長さ 2n の原始的な谷（'-' で始まり '+' で終わり、途中で出発の高さに戻らない）"""
    out = []
    def rec(s, h, rem):
        if rem == 0:
            if h == 0: out.append(s)
            return
        if h - 1 >= -rem + 1 or True:
            if len(s) < 2 * n - 1 or h - 1 == 0: pass
        for c in '-+':
            h2 = h - 1 if c == '-' else h + 1
            if h2 > 0: continue
            if h2 == 0 and rem > 1: continue
            if abs(h2) > rem - 1: continue
            rec(s + c, h2, rem - 1)
    rec('', 0, 2 * n); return out
EX = [e for n in range(1, NMAX + 1) for e in prim(n)]
env = dict(os.environ, GRP='1,2', SA='-5', SB='-1', NEED='16', CASE='J', ORD='1')
def sc(word):
    o = subprocess.run(['./anneal_b1case_big', '0', '0', '0', '0', '4000', '1', '1'], env=dict(env, SEED_WORD=word), capture_output=True, text=True).stdout
    m = re.search(r'不足の最大 (-?\d+)', o); return int(m.group(1)) if m else -100
me, nw = int(sys.argv[1]), int(sys.argv[2])
cands = [()] + [(a,) for a in EX] + list(itertools.product(EX, repeat=2)) + (list(itertools.product(EX, repeat=3)) if os.environ.get('TRIPLE') else [])
best = None; k = 0
for i, c in enumerate(cands):
    if i % nw != me: continue
    word = w[:CUT] + ''.join(c) + w[CUT:]
    s = sc(word); k += 1
    if best is None or s > best[0]:
        best = (s, c); print('良くなった', '和', 16 - s, '谷', c, flush=True)
print('調べた', k, '最良 和', 16 - best[0], best[1], flush=True)
