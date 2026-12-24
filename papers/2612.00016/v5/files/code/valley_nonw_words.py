"""隣の高さ p, p−1 の両方に D₂ があり、共通の段 [F(p), F(p+1)) にある片方の境目（σ, d, e′）が、もう片方の高さの分配で
W 以外の相（G, V, S）に入る語を集める（ladder_ilp_rec_valley2 の VALLEY_XGEN の行は、乱択の語ではほぼ W の場合しか試されないため）。
乱択で種を拾い、あとは種の語を少し変えて（1〜3 歩の反転・二歩の入れ替え）同じ性質を保つ語を増やす。相の組み合わせごとに数を出す。
境目の定義は valley_direct_check.py と同じ（σ = 最早の証人、d = 払い先、e′ = d の谷の最後の下り）。
python valley_nonw_words.py 種 欲しい語の数 出力ファイル"""
import random, sys, os
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse


def markers(w):
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    n = len(w)
    mk = {}
    for p in set(u):
        if p + 2 not in first: continue
        tau = first[p + 2] - 1
        dd = [t for t in range(first[p], tau) if w[t] == '-' and u[t] == p and 'A' in kind[t] and 'B' in kind[t]]
        if not dd: continue
        d = dd[0]
        sig = next((s for s in range(first[p], tau) if u[s] == p and sum(u[x] - p for x in range(s, tau)) == -1), None)
        if sig is None: continue
        er = next((t for t in range(d + 1, n + 1) if u[t] == p), None)
        if er is None: continue
        ep = max(t for t in range(d, er) if w[t] == '-')
        mk[p] = (sig, d, ep)
    return u, first, mk


def regions(w):
    u, first, mk = markers(w)
    out = Counter()
    def reg(t, ho):
        sg, d, ee = mk[ho]
        return 'W' if t < sg else 'G' if t < d else 'V' if t <= ee else 'S'
    for p in mk:
        if p - 1 not in mk or p + 1 not in first: continue
        lo, hi = first[p], first[p + 1]
        for b, t in zip(('sig', 'd', 'e'), mk[p - 1]):
            if lo <= t < hi: out[(b, 'i+1', reg(t, p))] += 1
        for b, t in zip(('sig', 'd', 'e'), mk[p]):
            if lo <= t < hi: out[(b, 'i', reg(t, p - 1))] += 1
    return out


def nonw(w):
    return {k: v for k, v in regions(w).items() if k[2] != 'W'}


if __name__ == '__main__':
    seed, want, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    random.seed(seed)
    pool = []; seen = set(); tally = Counter(); tries = 0
    while len(pool) < want:
        tries += 1
        if pool and random.random() < 0.95:
            base = random.choice(pool)
            core = list(base[:-40])
            for _ in range(random.randint(1, 3)):
                op = random.random(); i = random.randrange(len(core))
                if op < 0.5: core[i] = '+' if core[i] == '-' else '-'
                elif op < 0.75 and i + 1 < len(core): core[i], core[i + 1] = core[i + 1], core[i]
                elif op < 0.9: core.insert(i, random.choice('+-'))
                elif len(core) > 20: del core[i]
            w = ''.join(core) + '+' * 40
        else:
            n = random.randint(40, 160)
            w = ''.join(random.choice('+-') for _ in range(n)) + '+' * 40
        if w in seen: continue
        seen.add(w)
        r = nonw(w)
        if not r: continue
        # 珍しい相（G・V）を持つ語を優先して残す
        if not any(k[2] in 'GV' for k in r) and random.random() < 0.7 and len(pool) > 20: continue
        pool.append(w)
        for k in r: tally[k] += 1
    with open(path, 'w') as f:
        f.write('\n'.join(pool) + '\n')
    print('試した語', tries, '集めた語', len(pool), '相の組（語の数）', dict(tally))
