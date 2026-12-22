"""(B_3) の採点の共通部。x, x+3 ∈ T_1 の組ごとに、Σ_{x−5}^{x+2} c′ と Q = {q − x : q ∈ T_2 ∩ [x−6, x+2]} を出す。
語の後ろに上りを足して払いを決める（凍結の補題）。"""
import os, sys, re, glob
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code")); sys.path.insert(0, os.path.join(HERE, ".."))  # 作業フォルダと、論文の付属ファイルの並びの両方
from fast_inspect import analyse
unit = lambda k: 4 if k == 0 else (1 if k == 1 else 0)
def full(w):
    """c, T1t(高さ→D_2 の下りの時刻), T2 と生の表を返す"""
    v = w + "+" * (max(0, -min_end(w)) + 12)
    u, P, cn, kind, first, T1t, T2 = analyse(v)
    c = Counter()
    for i, ch in enumerate(v):
        if ch == "-": c[u[i]] += unit(cn[i])
    return v, u, P, cn, kind, first, T1t, T2, c
def min_end(w):
    """最後の高さ − 最高点（足りない上りの数の符号違い）"""
    h = m = 0
    for ch in w:
        h += 1 if ch == "+" else -1; m = max(m, h)
    return h - m
def pairs(w):
    v, u, P, cn, kind, first, T1t, T2, c = full(w)
    out = []
    for x in T1t:
        if x + 3 in T1t:
            Q = frozenset(q - x for q in T2 if x - 6 <= q <= x + 2)
            mid = (x + 1 in T1t) or (x + 2 in T1t)
            s = sum(c[h] - 2 * ((h - 1) in T2) for h in range(x - 5, x + 3))
            out.append((s, Q, mid, x))
    return out
def corpus(extra=()):
    words = {}
    for ext in ("txt", "out"):
        for f in glob.glob(os.path.join(HERE, "..", "**", "*." + ext), recursive=True):
            try: txt = open(f, errors="ignore").read()
            except OSError: continue
            for m in re.finditer(r"(?<![+\-])[+\-]{12,4000}(?![+\-])", txt):
                if "-" in m.group(0) and "+" in m.group(0): words.setdefault(m.group(0), os.path.basename(f))
    return words
