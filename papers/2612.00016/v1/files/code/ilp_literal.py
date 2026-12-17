"""17 の形の前半 ILP の最適解（区間の並び L5→L4→L4→L3→L1、帯の下りの本数 [L1..L5] = [0,0,0,0,1],[0,0,0,1,1],[0,0,0,1,1],[0,0,2,1,0]）を
文字どおりの道にして 17 の語の s′ の前に植え、要求 (5,36),(4,25),(4,21),(3,4) の窓の和がちょうど合う語だけを採点する。深い部分（L6 以下）の形は乱択。"""
import sys, random, subprocess
sys.path.insert(0, 'code')
from eprime_anatomy import walk
w = open('cB_word17s.txt').read().strip(); u = walk(w); x = 15; T = 298
L = lambda j: x - j
t5 = max(t for t in range(T) if u[t] == L(5))
need = [(5, 36), (4, 25), (4, 21), (3, 4)]
band = __import__('json').loads(__import__('os').environ.get('BAND', '[[0,0,0,0,1],[0,0,0,1,1],[0,0,0,1,1],[0,0,2,1,0]]'))   # 区間ごとの L1..L5 の下りの本数（環境変数 BAND で差し替え）
ends = [L(4), L(4), L(3), L(1)]
def seg(start, end, cnt, rng):
    """start から end への道。帯の高さ L1..L5 からの下りは cnt どおり、L6 より下は乱択（ちょうど cnt を守る）"""
    for _ in range(4000):
        h = start; s = ''; c = [0]*6
        for step in range(rng.randint(2, 40)):
            j = x - h   # L 番号
            if rng.random() < 0.5 and (j >= 6 or (1 <= j <= 5 and c[j] < cnt[j-1])):
                if 1 <= j <= 5: c[j] += 1
                s += '-'; h -= 1
            elif h < x - 1:
                s += '+'; h += 1
        # end まで上がる（上りだけ）
        while h < end: s += '+'; h += 1
        if h == end and all(c[j] == cnt[j-1] for j in range(1, 6)): return s
    return None
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
starts_lev = [L(5), L(4), L(4), L(3)]
def ssum(path, h0, j):   # 区間の道（始まりの高さ h0）で Σ (u − L_j)、区間の始まりから終わりの手前まで
    h = h0; t = 0
    for c in path: t += h - L(j); h += 1 if c == '+' else -1
    return t
best = None; hit = 0
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 200):
    parts = [None]*4; tail = {j: 0 for j in (3, 4, 5)}   # 後ろの区間の和（L_j 基準）
    okk = True
    for k in (3, 2, 1, 0):
        j, S = need[k]
        for tr in range(20000):
            sgm = seg(starts_lev[k], ends[k], band[k], rng)
            if sgm is None: continue
            if ssum(sgm, starts_lev[k], j) + tail[j] == -S: break
        else:
            okk = False; break
        parts[k] = sgm
        for jj in tail: tail[jj] += ssum(sgm, starts_lev[k], jj)
    if not okk: continue
    pre = ''.join(parts); v = w[:t5] + pre + w[T:]
    hit += 1
    r = subprocess.run(['python3', 'code/cB_decompose.py', v], capture_output=True, text=True).stdout
    tot = [l for l in r.split('\n') if l.strip().startswith('合計')]
    caseb = 'Case B' in r
    val = int(tot[0].split()[-1]) if tot else None
    print('組めた', hit, '帯', val, 'Case B' if caseb else '-', pre, flush=True)
    if val is not None and caseb and (best is None or val < best[0]): best = (val, pre)
print('組めた', hit, '最良', best)
