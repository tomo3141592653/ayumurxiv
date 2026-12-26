"""寓話: 二人目との食い違いを裁定したかたまりで、表2・5・6 の数を数え直す（標準出力）。裁定は rules.md の8語の条件を文字どおりに当てる。"""
import contextlib, io
from collections import Counter, defaultdict
with contextlib.redirect_stdout(io.StringIO()): import review_parables_pike as V
F = V.F; Y = V.Y
SPLIT = {"F1932K": "Kirkpatrick 1909 と5語", "M2006Bae": "Baets 1998 と6語", "M2011The": "Theobald 2007 と4語", "M2010Syn": "Kaufman 2000 と6語", "E2002Sa": "Schuller の文の書き直し、7語"}
JOIN = {"M2008War": "11語（ever been sprayed … ever again）", "M2003Gar": "8語（the original monkeys none of the remaining monkeys）", "M2002Wil": "8〜11語"}
root = {r["vid"]: k for k, m in F.groups.items() for r in m}
new = dict(root)
for v in SPLIT:
    if root[v] == v: raise SystemExit(f"{v} は根")
    new[v] = v
for v in JOIN:
    assert len(F.groups[root[v]]) == 1, v
    new[v] = root["M2003Gro"]
# Groff 2003（写し12冊の元）は Gardner 1999 と冒頭の16語（"Start with a cage … a banana on a string"）が同じ。8語の条件を文字どおりに当てて同じ文にする。
# Gardner の本文は二人目に渡した一覧に無く、手元にあるのは寓話の論文の文献メモの引用だけ。
GRO, GAR = root["M2003Gro"], root["M1999Gar"]
for v, k in list(new.items()):
    if k == GRO: new[v] = GAR
first = lambda m: min(m, key=lambda r: (Y(r), r["vid"] != root[r["vid"]]))   # 同じ年なら元の表の根
def groups(lab):
    g = defaultdict(list)
    for v, k in lab.items(): g[k].append(F.by[v])
    return list(g.values())
G1, G2 = groups(root), groups(new)
for s in ("frog", "monkey", "elephant"):
    a, b = ([m for m in G if m[0]["story"] == s] for G in (G1, G2)); n = sum(map(len, a)); print(s, "作品", n, "文 一人目", len(a), "裁定", len(b), f"作品÷文 {n/len(a):.2f} → {n/len(b):.2f}")
    d = lambda G: dict(sorted(Counter(min(map(Y, m))//10*10 for m in G).items())); print("   年代", d(a), "→", d(b))
print("サルの枠（作品 / 一人目の文 / 裁定の文。値はかたまりの最早の版）")
R = [r for r in F.rows if r["story"] == "monkey"]
for s in ("M_punish_target", "M_reaction", "M_apparatus"):
    t = lambda G: Counter(v for m in G if m[0]["story"] == "monkey" for v in F.codes(first(m)).get(s, ()))
    a, b, c = Counter(v for r in R for v in F.codes(r).get(s, ())), t(G1), t(G2); print("  ", s, {v: (a[v], b[v], c[v]) for v, _ in a.most_common(5)})
ids = {r["vid"] for r in R if not r.get("ext")}
for nm, G in (("一人目", G1), ("裁定", G2)):
    u = [{s: V.vote(m, lambda r: F.codes(r).get(s, set()), Y) for s in ("M_number", "M_enclosure")} for m in ([r for r in m if r["vid"] in ids] for m in G) if m]
    print("  4匹・5匹の囲い", nm, {q: dict(Counter(x["M_enclosure"] for x in u if x["M_number"] == q)) for q in "45"})
    for lo, hi in ((0, 1966), (1967, 9999)): print("  カエルの熱い側", nm, (lo, hi), dict(Counter(F.hotval(first(m)) for m in G if m[0]["story"] == "frog" and lo <= min(map(Y, m)) <= hi and not first(m)["caveat"].startswith("年"))))
