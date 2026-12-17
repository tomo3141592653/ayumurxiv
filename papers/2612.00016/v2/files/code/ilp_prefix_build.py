"""整数計画が 17 の語の形（W = 1 2 3 2 1 0 1 2 3 2 3 4 3 2 1）に描いた前の部分を語で作れるかを総当たりで見る。
時刻 295（L4 = x−4）の後ろに MID（既定 '++--' = L3, L2, L3, L4）と、L4 より下への原始的な谷 E（長さ ≤ 2·NMAX）を入れ、
元の語の 295 以降（L4 → L1 = s′ と後半）につなぐ。帯 [x−5, x+1] と [x−6, x+1] の和を両方出す。
python3 ilp_prefix_build.py 担当番号 担当数"""
import sys, os, re, subprocess
w = open('../cB_word17s.txt').read().strip(); CUT = 295
MID = os.environ.get('MID', '++--'); NMAX = int(os.environ.get('NMAX', '12'))
def prim(n):
    out = []
    def rec(s, h, rem):
        if rem == 0:
            if h == 0: out.append(s)
            return
        for c in '-+':
            h2 = h - 1 if c == '-' else h + 1
            if h2 > 0 or (h2 == 0 and rem > 1) or abs(h2) > rem - 1: continue
            rec(s + c, h2, rem - 1)
    rec('', 0, 2 * n); return out
def sc(word, sa):
    e = dict(os.environ, GRP='1,2', SA=str(sa), SB='-1', NEED='16', CASE='J', ORD='1', SEED_WORD=word)
    o = subprocess.run(['./anneal_b1case_big', '0', '0', '0', '0', '4000', '1', '1'], env=e, capture_output=True, text=True).stdout
    m = re.search(r'不足の最大 (-?\d+)', o); return 16 - int(m.group(1)) if m else None
me, nw = int(sys.argv[1]), int(sys.argv[2]); k = 0; best5 = best6 = None
for n in range(1, NMAX + 1):
    for e in prim(n):
        k += 1
        if k % nw != me: continue
        word = w[:CUT] + MID + e + w[CUT:]
        s5 = sc(word, -5)
        if s5 is None or s5 >= 116: continue          # 枠の外（不足の最大 −100 → 和 116）
        s6 = sc(word, -6)
        if best5 is None or s5 < best5[0]: best5 = (s5, s6, e); print('帯5 良くなった', s5, '帯6', s6, '谷', e, flush=True)
        if best6 is None or s6 < best6[0]: best6 = (s6, s5, e); print('帯6 良くなった', s6, '帯5', s5, '谷', e, flush=True)
print('調べた', k, '最良 帯5', best5, '最良 帯6', best6, flush=True)
