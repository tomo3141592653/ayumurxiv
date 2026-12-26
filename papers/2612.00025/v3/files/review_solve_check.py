"""agy のレビュー（review-solve-20261226.md）の数を、論文の最終のかたまりから計算し直す。標準出力だけ。
1 設計効果 2 2010年代の最悪の場合 3 ARI・組の F1・Jaccard・B-cubed 4 連続 k 語一致の式（厳密な漸化式と突き合わせ）"""
import contextlib, io
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
import goldfish_final as G
from coder2.compare import agree, load, goldfish
with contextlib.redirect_stdout(io.StringIO()): import parables_final as P

def p2(k, n): return sum(comb(n, i) for i in range(n + 1) if comb(n, i) <= comb(n, k)) / 2**n
def deff(name, sizes):
    N, T = sum(sizes), len(sizes); S = sum(m*m for m in sizes); pr = sum(comb(m, 2) for m in sizes); assert S == 2*pr + N
    print(f"  {name}: N {N} T {T} 組 {pr} Σm² {S} DEFF {S/N:.2f} √ {(S/N)**.5:.2f} Neff {N*N/S:.1f} 最大 {max(sizes)}")
T = G.A["text"]; N = G.N
print("## 1 設計効果（最終のかたまり）")
sz = Counter(T.values()); deff("金魚 全件", list(sz.values())); deff("金魚 教科書を除く", [v for k, v in sz.items() if k != "openstax_urban_legend"])
mem = [n for n in N if G.ST[n]["topic"] == "memory"]
for nm, s in (("元の符号", G.FRAG), ("本の符号", G.BOOK)):
    for d in ("2000s", "2010s"):
        ids = [n for n in mem if G.dec(G.YA[n]) == d]; deff(f"{d} 記憶 {nm} 全部", list(Counter(T[n] for n in ids).values()))
        ids = [n for n in ids if s[n] in ("denial", "assertion")]
        by = {c: sorted(Counter(T[n] for n in ids if s[n] == c).values(), reverse=True) for c in ("denial", "assertion")}
        deff(f"{d} 否定+断定 {nm} {by}", list(Counter(T[n] for n in ids).values()))
for st in ("frog", "monkey", "elephant"): deff(st + "（最終、作品）", [len(m) for m in P.G2 if m[0]["story"] == st])

print("## 2 2010年代の記憶の文（年は文の年、最終のかたまり）")
for u in G.units(T, G.BOOK):
    if u["topic"] == "memory" and G.dec(u["year"]) == "2010s":
        print(f"  {u['stance']:10} 元 {[G.FRAG[n] for n in u['members']] if u['n']<4 else Counter(G.FRAG[n] for n in u['members'])} 年 {[G.YA[n] for n in u['members']][:8]} n={u['members'][:8]} {u['key']}", G.one[u["members"][0]-1]["identifier"])
for a, b in ((3, 9), (5, 8), (7, 6), (10, 3), (10, 6), (5, 6), (10, 4), (10, 5)): print(f"  {a}:{b} 割合 {a/(a+b):.3f} p {p2(a, a+b):.3f} 95% {G.ci(a, a+b)[0]:.2f}-{G.ci(a, a+b)[1]:.2f}")

print("## 3 一致の尺度")
def b3(a, b):
    ca, cb = defaultdict(set), defaultdict(set)
    for k in a: ca[a[k]].add(k); cb[b[k]].add(k)
    n = len(a); p = sum(len(ca[a[k]] & cb[b[k]])/len(ca[a[k]]) for k in a)/n; r = sum(len(ca[a[k]] & cb[b[k]])/len(cb[b[k]]) for k in a)/n
    return 2*p*r/(p+r)
def row(nm, a, b):
    r = agree(a, b)[0]; f = 2*r["both"]/(r["pairs1"]+r["pairs2"]); print(f"  {nm}: 組 {r['pairs1']}/{r['pairs2']}/{r['both']} ARI {r['ari']:.3f} F1 {f:.3f} Jaccard {r['jaccard']:.3f} B3 {b3(a, b):.3f}")
one, two = goldfish()
for lv in ("work", "text"): row("金魚 " + lv, {n: r[lv] for n, r in one.items()}, {n: r[lv] for n, r in two.items()})
k = [n for n in one if one[n]["text"] != "openstax_urban_legend"]; row("金魚 text 教科書なし", {n: one[n]["text"] for n in k}, {n: two[n]["text"] for n in k})
H = G.H; c1 = {r["vid"]: r["text_root"] for r in load(H / "fables_clusters.csv")}
for s in ("frog", "monkey", "elephant"):
    key = {r["id"]: r["vid"] for r in load(H / f"coder2/{s}_key.csv")}; b = {key[r["id"]]: r["text"] for r in load(H / f"coder2/{s}_labels.csv")}
    row(s, {v: c1[v] for v in b}, b)

print("## 4 連続 k 語一致。語ごとの一致は独立で確率 p=(1-e)^2")
def exact(L, k, p):   # 状態＝いま続いている一致の長さ
    s = [Fraction(0)]*k; s[0] = Fraction(1); hit = Fraction(0)
    for _ in range(L):
        t = [Fraction(0)]*k; t[0] = sum(s)*(1-p)
        for j in range(k-1): t[j+1] = s[j]*p
        hit += s[k-1]*p; s = t
    return hit
for L in (20, 24, 25, 30):
    for e in (Fraction(1, 100), Fraction(2, 100), Fraction(5, 100), Fraction(10, 100)):
        p = (1-e)**2; f = p**12*(1+(L-12)*(1-p)); x = exact(L, 12, p); print(f"  L={L} e={float(e):.2f} 式 {float(f):.4f} 厳密 {float(x):.4f} {'一致' if f == x else '違う'}")

print("## 5 年代の形: 2000年代と2010年代の件・文（全話題）と、大きいかたまりを除いたとき")
big = [k for k, v in sz.most_common(6)]
for k in big:
    m = [n for n in N if T[n] == k]; print(f"  {k} {len(m)}件: 件の年代 {dict(Counter(G.dec(G.YA[n]) for n in m))} 文の年 {min(G.YA[n] or 9999 for n in m)}")
def cnt(drop=()):
    i = Counter(G.dec(G.YA[n]) for n in N if T[n] not in drop); t = Counter(G.dec(u["year"]) for u in G.units(T) if u["key"] not in drop)
    return f"件 {i['2000s']}:{i['2010s']} 文 {t['2000s']}:{t['2010s']}"
print("  全部", cnt())
for k in big: print(f"  {k} を除く", cnt((k,)))
print("  上の6つを除く", cnt(big))
print("## 6 最悪の場合の上側と 1.4 の数"); 
for a, b in ((9, 5), (8, 5), (9, 6)): print(f"  {a}:{b} 割合 {a/(a+b):.3f} p {p2(a, a+b):.3f} 95% {G.ci(a, a+b)[0]:.2f}-{G.ci(a, a+b)[1]:.2f}")
print("## 7 文の年代の欄に入る記憶の件で、本の中の検索が断片を返さなかったもの（sweep と snippets）")
import json
got = Counter()
for l in open(H / "books/sweep.jsonl"):
    d = json.loads(l); got[d["n"]] += len(d["frags"])
yr = {u["key"]: u["year"] for u in G.units(T)}
for n in mem:
    if not got[n]: print(f"  {n} 件の年 {G.YA[n]} 文の年 {yr[T[n]]} {G.FRAG[n]} → {G.BOOK[n]} {T[n]}")
