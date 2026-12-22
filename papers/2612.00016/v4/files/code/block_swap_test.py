"""高さ ≥16 のブロックの入れ替え試験（12/15、agy の主張: t* より後の ≥16 ブロックは (L,A) だけで帯の費用が決まる）。
頭 [0,294) + 乱択の尾。t* = 最初の 17→18 の上りの時刻。t* より後で、16 から出て 16 に戻る途中 ≥16 のブロックを、
同じ (L,A) の別の形に替えて、帯 [10,16] の費用（cnt 0→4, 1→1）が変わるかを analyse で数える。
使い方（recaman/ で）: python code/block_swap_test.py [本数] [seed] [before]"""
import os, sys, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W17 = open(os.path.join(ROOT, 'cB_word17s.txt')).read().strip(); HEAD = W17[:294]
X = 15; PAD = 60
FULL = bool(os.environ.get('FULL'))

def cost(v, full=False):
    w = v + '+' * PAD
    u, P, cnt, kind, first, T1t, T2 = analyse(w)
    if full:   # 費用に加えて T₁（高さ 15..17 の最後の下りの時刻）・最初の到達時刻・Case B の判定
        import direct_cpsat_17 as D
        D.PAD = PAD
        return (cost(v), tuple(T1t.get(h) for h in (X, X + 1, X + 2)), tuple(first.get(h) for h in (X + 1, X + 2, X + 3)), D.score(v, X))
    return sum((4 if cnt[i] == 0 else 1 if cnt[i] == 1 else 0) for i in range(len(v)) if v[i] == '-' and X - 5 <= u[i] <= X + 1)

_bk = {}
def blocks(m):
    """L=2m、16 から出て 16 に戻り途中 ≥16 の歩み全部を、面積ごとに（'+'/'-' の文字列）"""
    if m in _bk: return _bk[m]
    d = {}
    for s in itertools.product('+-', repeat=2 * m):
        h = 0; A = 0; ok = True
        for c in s:
            A += h; h += 1 if c == '+' else -1
            if h < 0: ok = False; break
        if ok and h == 0: d.setdefault(A, []).append(''.join(s))
    _bk[m] = d; return d

def sig(blk):
    # ブロック内部の上り（高さ 16〜18）が、ブロック内に証人を持つかの署名
    u = [16]
    for c in blk: u.append(u[-1] + (1 if c == '+' else -1))
    out = []
    for t, c in enumerate(blk):
        if c == '+' and u[t] in (16, 17, 18):
            q = u[t]
            out.append((q, any(u[s] == q - 1 and sum(u[i] - (q - 1) for i in range(s, t)) == -1 for s in range(t))))
    return tuple(sorted(out))

def run(n, seed, before=False):
    random.seed(seed)
    tested = diff = 0; ex = None
    for _ in range(n):
        L = random.randint(40, 90)
        # 高さ 10 付近から 16〜19 を何度も往復する尾
        tail = []; h = 10
        for _ in range(L):
            p = 0.62 if h < 14 else 0.5 if h < 19 else 0.35
            c = '+' if random.random() < p else '-'
            tail.append(c); h += 1 if c == '+' else -1
        v = HEAD + ''.join(tail)
        u = [0]
        for c in v: u.append(u[-1] + (1 if c == '+' else -1))
        ts = next((t for t in range(len(v)) if u[t] == 17 and v[t] == '+' and u[t + 1] == 18), None)
        if ts is None: continue
        # t* より後の極大ブロック: 16 から出て、途中 ≥16 のまま 16 に戻る（16 に戻るたびに区切る）
        segs = []; a = None
        lo, hi = (len(HEAD), ts) if before else (ts + 1, len(v))
        for i in range(lo, hi + 1):
            if u[i] == 16 and a is None: a = i
            elif a is not None:
                if u[i] < 16: a = None
                elif u[i] == 16:
                    if i - a >= 2: segs.append((a, i))
                    a = i
        c0 = cost(v, FULL)
        for a, b in random.sample(segs, min(2, len(segs))):
            m = (b - a) // 2
            if m > 7: continue
            A = sum(u[i] - 16 for i in range(a, b))
            alts = [x for x in blocks(m).get(A, []) if x != v[a:b]]
            if not alts: continue
            if os.environ.get('SIG'):
                alts = [x for x in alts if sig(x) != sig(v[a:b])]
                if not alts: continue
            w = v[:a] + random.choice(alts) + v[b:]
            tested += 1
            MH = globals().setdefault('MH', {}); MH[m] = MH.get(m, 0) + 1
            nB = globals().setdefault('NB', [0, 0, 0]); nB[0] += (FULL and c0[3] is not None); nB[1] += (FULL and c0[1][1] is not None and c0[1][2] is not None)
            c1 = cost(w, FULL)
            if FULL:
                cat = globals().setdefault('CAT', {'cost': 0, 'T1_15': 0, 'T1_16': 0, 'T1_17': 0, 'score': 0})
                cat['cost'] += c1[0] != c0[0]; cat['score'] += c1[3] != c0[3]
                for k, h in enumerate((15, 16, 17)): cat[f'T1_{h}'] += c1[1][k] != c0[1][k]
            if (c1 != c0) if not FULL else (c1[0] != c0[0] or c1[1] != c0[1] or c1[3] != c0[3]):
                diff += 1
                if ex is None: ex = (v, w, a, b, c0, c1)
    print('入れ替えの m 別の件数', dict(sorted(globals().get('MH', {}).items())))
    print('内訳', globals().get('CAT'))
    print('Case B の語', globals().get('NB'), '（[Case B, x+1・x+2 が T₁]）')
    print(f't* より{"前" if before else "後"}の ≥16 ブロックの入れ替え {tested} 件、何かが変わった {diff} 件（FULL=1 なら内訳は上）')
    if ex: print('  例', ex[2:], ex[0][ex[2]-6:ex[3]+6], '→', ex[1][ex[2]-6:ex[3]+6])
if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 300, int(sys.argv[2]) if len(sys.argv) > 2 else 1, len(sys.argv) > 3 and sys.argv[3] == 'before')


def low_swap(n, seed):
    """陽性対照: 高さ 10 から出て 10 に戻る途中 ≤9 の寄り道を、同じ (L,B) の別の形に替える（agy の穴1: 差が出るはず）"""
    random.seed(seed)
    ex_cache = {}
    def exc(m):
        if m in ex_cache: return ex_cache[m]
        d = {}
        for s in itertools.product('+-', repeat=2 * m):
            if s[0] != '-': continue
            h = 0; B = 0; ok = True
            for i, c in enumerate(s):
                B -= h; h += 1 if c == '+' else -1
                if i < 2 * m - 1 and h >= 0: ok = False; break
            if ok and h == 0: d.setdefault(B, []).append(''.join(s))
        ex_cache[m] = d; return d
    tested = diff = 0; ex = None
    for _ in range(n):
        L = random.randint(40, 90)
        tail = []; h = 10
        for _ in range(L):
            p = 0.55 if h < 14 else 0.45
            c = '+' if random.random() < p else '-'
            tail.append(c); h += 1 if c == '+' else -1
        v = HEAD + ''.join(tail)
        u = [0]
        for c in v: u.append(u[-1] + (1 if c == '+' else -1))
        segs = []; a = None
        for i in range(len(HEAD), len(v) + 1):
            if u[i] == 10 and a is None: a = i
            elif a is not None:
                if u[i] > 10: a = None
                elif u[i] == 10:
                    if i - a >= 2 and v[a] == '-': segs.append((a, i))
                    a = i
        c0 = cost(v)
        for a, b in random.sample(segs, min(2, len(segs))):
            m = (b - a) // 2
            if m > 6: continue
            B = sum(10 - u[i] for i in range(a, b))
            alts = [x for x in exc(m).get(B, []) if x != v[a:b]]
            if not alts: continue
            w = v[:a] + random.choice(alts) + v[b:]
            tested += 1
            c1 = cost(w)
            if c1 != c0:
                diff += 1
                if ex is None: ex = (a, b, v[a:b], w[a:b], c0, c1)
    print(f'陽性対照: ≤9 の寄り道の入れ替え {tested} 件、帯の費用が変わった {diff} 件', ex)


def caseB_swap(n, seed):
    """Case B の語（17・22 の語の尾の局所変形で score が出るもの）で、t* より後の ≥16 ブロックを同じ (L,A) の別の形に替える。
    費用・T₁(15..17)・score（Case B の判定と値）が変わるかを数える。"""
    import direct_cpsat_17 as D
    D.PAD = PAD
    random.seed(seed)
    PRE22 = '--+-+-+----++++++--++-----++++++--++-+++'
    V22 = W17[:294] + PRE22 + W17[298:]
    base_n = tested = nB = 0; cat = {'cost': 0, 'T1_17': 0, 'T1_other': 0, 'score': 0}; ex = None
    for _ in range(n):
        v = list(random.choice([W17, V22]))
        for _ in range(random.randint(0, 4)):
            i = random.randrange(294, len(v) - 25); j = random.randrange(i, min(len(v) - 20, i + 12))
            seg = v[i:j]; random.shuffle(seg); v[i:j] = seg
        v = ''.join(v)
        if D.score(v, X) is None: continue
        base_n += 1
        u = [0]
        for c in v: u.append(u[-1] + (1 if c == '+' else -1))
        ts = next((t for t in range(len(v)) if u[t] == 17 and v[t] == '+' and u[t + 1] == 18), None)
        if ts is None: continue
        segs = []; a = None
        for i in range(ts + 1, len(v) + 1):
            if u[i] == 16 and a is None: a = i
            elif a is not None:
                if u[i] < 16: a = None
                elif u[i] == 16:
                    if i - a >= 2: segs.append((a, i))
                    a = i
        c0 = cost(v, True)
        for a, b in segs:
            m = (b - a) // 2
            if m > 7: continue
            A = sum(u[i] - 16 for i in range(a, b))
            alts = [x for x in blocks(m).get(A, []) if x != v[a:b]]
            if not alts: continue
            w = v[:a] + random.choice(alts) + v[b:]
            tested += 1
            c1 = cost(w, True); nB += c0[3] is not None
            cat['cost'] += c1[0] != c0[0]; cat['score'] += c1[3] != c0[3]
            cat['T1_17'] += c1[1][2] != c0[1][2]; cat['T1_other'] += c1[1][:2] != c0[1][:2]
            if c1[3] != c0[3] and ex is None: ex = (a, b, v[a:b], w[a:b], c0[3], c1[3])
    print(f'Case B の語 {base_n} 本から入れ替え {tested} 件。変化: {cat}', ex)
