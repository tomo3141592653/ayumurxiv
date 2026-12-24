"""draft §6.3 の道具の検算: Lemma G・Lemma H・窓の形（Lemma S）を、全部の語・全部の高さで確かめる。
Lemma G: p ∈ T_1, d_p > f_{p+1} ⇒ c(p−2) ≥ 1、または p−2 ∈ T_2・m(p−2) = 1・A_−(p−2) ≥ 9。
Lemma H: q ∈ T_2, c′(q+1) = 0, c(q) = 0 ⇒ 時刻 > f_{q+3} の q+2 からの下りは A で払われない。
Lemma S: q ∈ T_2, c′(q+1) = 0 ⇒ 最早の窓は 上り小山3つと d_q の谷 (q,q−1,q−2,q−1) を並べたもの＋最後の q、
         τ_q から先は q+1 以上、σ_q より前は q 以下。"""
import sys, re, glob, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fast_inspect import analyse
from collections import Counter

def unit(k): return 4 if k == 0 else (1 if k == 1 else 0)

def check(w, st):
    u, P, cn, kind, first, T1t, T2 = analyse(w); n = len(w)
    c = Counter(); m = Counter(); downs = {}
    for i in range(n):
        if w[i] == '-':
            c[u[i]] += unit(cn[i]); m[u[i]] += 1; downs.setdefault(u[i], []).append(i)
    d2 = {u[i]: i for i in range(n) if w[i] == '-' and cn[i] >= 2}
    def cp(h): return c[h] - 2 * ((h - 1) in T2)
    def win(q):   # 高さ q+2 への記録の上り τ と最早の証人 σ（無ければ None）
        if q + 2 not in first: return None
        tau = first[q + 2] - 1
        for s in range(tau):
            if u[s] == q and P[tau] - P[s] - (tau - s) * q == -1: return s, tau
        return None
    for p, dp in T1t.items():
        if p + 1 in first and dp > first[p + 1]:
            st['G'] += 1
            if c[p - 2] < 1:
                q = p - 2; ws = win(q)
                A = sum(max(0, q - u[i]) for i in range(*ws)) if ws else -1
                if not (q in T2 and m[q] == 1 and A >= 9): st['FAIL_G'] += 1; print('FAIL G', p, w)
                else: st['G_alt'] += 1
    for q in T2:
        if cp(q + 1) != 0: continue
        ws = win(q)
        if ws is None: continue
        sg, tau = ws; st['S'] += 1
        seg = [u[i] - q for i in range(sg, tau)]
        # 窓を q からの出入りの塊に切る
        blocks = []; i = 0
        while i < len(seg) - 1:
            j = i + 1
            while seg[j] != 0: j += 1
            blocks.append(tuple(seg[i:j])); i = j
        ok = (seg[-1] == 0 and sorted(blocks) == sorted([(0, 1)] * 3 + [(0, -1, -2, -1)])
              and all(u[t] >= q + 1 for t in range(tau, n + 1)) and all(u[t] <= q for t in range(sg)))
        if not ok: st['FAIL_S'] += 1; print('FAIL S', q, blocks, w)
        if c[q] == 0:
            st['H'] += 1
            for f in downs.get(q + 2, []):
                if q + 3 in first and f > first[q + 3] and 'A' in kind[f]:
                    st['FAIL_H'] += 1; print('FAIL H', q, f, w)

def pool():
    words = set()
    for f in glob.glob('*.txt') + glob.glob('code/*.txt') + glob.glob('paper/*.md'):
        try: txt = open(f, encoding='utf-8', errors='ignore').read()
        except Exception: continue
        for mm in re.finditer(r'[+\-]{20,}', txt): words.add(mm.group(0))
    return words

if __name__ == "__main__":
    st = Counter(); W = pool()
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 20000):
        nn = random.randint(30, 400); pp = random.choice([0.5, 0.52, 0.55, 0.48])
        W.add(''.join('+' if random.random() < pp else '-' for _ in range(nn)))
    for w in W: check(w, st)
    print(len(W), 'words', dict(st))
