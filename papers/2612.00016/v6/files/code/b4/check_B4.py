"""proof.md の途中の主張を、語とその変異で確かめる。
 使い方: python check_B4.py 秒数 語のファイル…（各行の最後の欄が語。ファイルなしなら手元の語 corpus()）
 S3   : §3 全体。x∈T_1, x+2∈Q, x+1∉T_1∪Q, x+3∉T_1 ⇒ Σ_{x−5}^{x+3} c′ ≥ 6（y は要らない）
 S3W  : その中で A(x+2)=4、c′(x+3)=0 ⇒ (W) の時刻が2つ以上、U ≥ 2
 S3U1 : その中で c′(x+3)=1、U=1 の件数（残った枝）
 S4   : §4 の (S+Cut) から来る下界 3 + #{W_y の下り} ≤ 和、W_y の下りの最小。S4ex: 下りが2本だけ。S4ex0: さらに他の単位が無い（残った枝）
 M, L : 補題 M・L の仮定を満たす (x, v, …) の件数と結論
 S2   : §2（b3 の場合 II）。x∈T_1, x+1∈Q, x+2∉T_1 ⇒ Σ_{x−5}^{x+2} ≥ 6
 B4   : 定理そのもの"""
from common4 import *
import random, time
st = Counter(); mn = {}; fail = []; rare = {}
RARE = ('S4ex0', 'S3W U', 'S3U1', 'L')  # 種にする語を rare_words.txt に残す
def note(k, val, need, x, w):
    st[k] += 1
    if k[0] in RARE and len(w) <= 400 and len(rare.setdefault(k[0], [])) < 300: rare[k[0]].append(w)
    if k not in mn or val < mn[k][0]: mn[k] = (val, x, w)
    if val < need: fail.append((k, val, x, w)); print("破れ", k, val, x, w, flush=True)
def test(w):
    F = full(w); v_, u, P, cn, kind, first, T1t, T2, c = F
    cp = lambda h: c[h] - 2 * ((h - 1) in T2)
    dn = {}; at = {}
    for i, ch in enumerate(v_):
        at.setdefault(u[i], []).append(i)
        if ch == '-': dn.setdefault(u[i], []).append(i)
    m = lambda h: len(dn.get(h, []))
    sm = lambda a, b, h: P[b] - P[a] - (b - a) * h
    def win(q):
        t = first[q + 2] - 1; s = min(a for a in at[q] if a < t and sm(a, t, q) == -1)
        return s, t, sum(max(0, q - u[i]) for i in range(s, t))
    for s, Q, x in pairs4(w, F): note(("B4",), s, 6, x, w)
    for x in T1t:
        low = sum(cp(h) for h in range(x - 5, x)); e = first[x + 1]
        if x + 1 in T2 and x + 2 not in T1t: note(("S2",), low + cp(x) + cp(x + 1) + cp(x + 2), 6, x, w)
        # 補題 M・L
        g0 = min([t for t in dn.get(x + 1, [])] or [len(v_)])
        if cp(x) == 0 and g0 > first.get(x + 2, 10**9):
            for t in range(e + 1, min(g0, len(v_)) + 1):
                for v in at.get(x, []):
                    if v < t and sm(v, t, x) == -4:
                        T = sm(e, t, x); note(("M",), int(x - 1 in T2 and v < e and T in (5, 6, 7)), 1, x, w)
        if x - 1 in T2:
            V = [v for v in at.get(x, []) if v < e and sm(v, e, x) == -10]; S = [s for s in at.get(x - 1, []) if s < e and sm(s, e, x - 1) == -15]
            if V and S: note(("L" if cp(x) == 0 else "L から c'(x)=0 を外した形",), low, 4 if cp(x) == 0 else 0, x, w)
        # §3
        if x + 2 in T2 and x + 1 not in T2 and x + 1 not in T1t and x + 3 not in T1t:
            tot = low + cp(x) + cp(x + 1) + cp(x + 2) + cp(x + 3); note(("S3",), tot, 6, x, w)
            sg, tau, A = win(x + 2)
            if A == 4:
                U = cp(x + 3) + m(x + 2) - 1 + m(x + 1) - 1 + cp(x)
                if cp(x + 3) == 0:
                    W = [a for a in at.get(x + 1, []) if a < sg and sm(a, sg, x + 1) in (-4, -7, -10)]
                    note(("S3W 時刻の数",), len(W), 2, x, w); note(("S3W U",), U, 2, x, w)
                if cp(x + 3) == 1 and U == 1: note(("S3U1",), low, 4, x, w)
        # §4
        y = x + 4
        if y in T1t and not any(h in T1t for h in (x + 1, x + 2, x + 3)) and x + 1 not in T2 and x + 2 not in T2:
            dy = T1t[y]; sy = min(a for a in at[x + 2] if a < dy + 1 and sm(a, dy + 1, x + 2) == -1)
            assert sy >= first[x + 2] >= T1t[x] + 2
            k = sum(1 for h in range(x - 5, x + 3) for t in dn.get(h, []) if sy <= t <= dy)
            up = cp(x) + cp(x + 1) + cp(x + 2) + cp(x + 3)
            note(("S4 W_y の下り",), k, 2, x, w); note(("S4 和−3−下り",), low + up - 3 - k, 0, x, w)
            if k == 2:
                note(("S4ex",), low + up, 6, x, w)
                if up == 2: note(("S4ex0",), low, 4, x, w)
if __name__ == '__main__':
    random.seed(4); T = float(sys.argv[1]); ws = []
    if len(sys.argv) > 2:
        for f in sys.argv[2:]:
            for l in open(f):
                p = l.split()
                if p and re.fullmatch(r'[+\-]{12,}', p[-1]): ws.append(p[-1])
        ws = list(dict.fromkeys(ws))
    else: ws = [w for w in corpus() if len(w) <= 700]
    for w in ws: test(w)
    print('語', len(ws)); t0 = time.time(); k = 0
    while time.time() - t0 < T:
        w = random.choice(ws)
        for _ in range(random.randint(1, 3)):
            i = random.randrange(len(w) - 1); r = random.random()
            w = w[:i] + w[i+1] + w[i] + w[i+2:] if r < .5 else w[:i] + random.choice(["+-", "-+"]) + w[i:] if r < .8 else w[:i] + w[i+2:]
        test(w); k += 1
    print('変異', k, '破れ', len(fail))
    for a in sorted(st): print(a, '件数', st[a], '最小', mn[a][0])
    if len(sys.argv) == 2:
     with open(os.path.join(HERE, 'rare_words.txt'), 'w') as o:
        for a in rare:
            for w in dict.fromkeys(rare[a]): o.write(a.replace(' ', '_') + ' ' + w + '\n')
