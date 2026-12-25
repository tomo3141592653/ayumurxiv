"""金魚の生の検索結果のうち、言い回しそのものを引いた4つの句の件だけを使う
（AND 検索と "goldfish brain" は主張と関係のない件が大半: 同じ文献の書誌が何十冊にも出る、など）。
句を含む断片どうしが 12 語の連続を共有する件をつなぎ、年代の形を前後で比べる。読むための組の標本も出す。"""
import gzip, json, random, sys
from collections import Counter, defaultdict
from raw_hits import clusters, P, HERE, dec
PHR = ['"attention span of a goldfish"', '"memory of a goldfish"', '"goldfish memory"', '"memory like a goldfish"']
K = int(sys.argv[1]) if len(sys.argv) > 1 else 12
hits = [json.loads(l) for l in gzip.open(P / "2612.00004/v2/files/ia-hits.jsonl.gz", "rt", encoding="utf-8")]
print("言い回しごとの行数:", Counter(h["query"] for h in hits).most_common())
texts = defaultdict(list); year = {}; q = defaultdict(set); title = {}
for h in hits:
    if h["query"] not in PHR: continue
    i = h["identifier"]
    texts[i] += [x for x in (h.get("highlight") or []) if "[" in x]
    year[i] = h.get("year"); title[i] = h.get("title"); q[h["query"]].add(i)
lab = clusters(texts, K)
def table(ids, label):
    c0 = Counter(dec(year[i]) for i in ids)
    g = defaultdict(list)
    for i in ids: g[lab[i]].append(i)
    cy = Counter()
    for m in g.values():
        ys = [int(year[i]) for i in m if year[i]]
        cy[dec(min(ys)) if ys else "年なし"] += 1
    ds = ["〜1989", "1990s", "2000s", "2010s", "2020s", "年なし"]
    def fold(c):
        o = Counter()
        for d, v in c.items(): o[d if d in ds else "〜1989"] += v
        return o
    c0, cy = fold(c0), fold(cy)
    print(f"\n{label}")
    print("| | 合計 | " + " | ".join(ds) + " | 2010s÷2000s |"); print("|---|---|" + "---|" * (len(ds) + 1))
    r = lambda c: f"{c['2010s']/c['2000s']:.2f}" if c["2000s"] else "—"
    print(f"| L0 件 | {len(ids)} | " + " | ".join(str(c0[d]) for d in ds) + f" | {r(c0)} |")
    print(f"| 機械の文（{K}語） | {len(g)} | " + " | ".join(str(cy[d]) for d in ds) + f" | {r(cy)} |")
    print(f"| 膨らみ | {len(ids)/len(g):.2f} | " + " | ".join(f"{c0[d]/cy[d]:.2f}" if cy[d] else "—" for d in ds) + " | |")
    first0 = min((int(year[i]) for i in ids if year[i]), default=None)
    print(f"  いちばん大きいかたまり {sorted((len(m) for m in g.values()), reverse=True)[:6]}、上位5つのかたまりが件に占める割合 {sum(sorted((len(m) for m in g.values()), reverse=True)[:5])/len(ids):.0%}")
table(list(texts), f"4つの句の合計（件 {len(texts)}）")
for p in PHR: table(sorted(q[p]), f"句 {p}")
g = defaultdict(list)
for i in texts: g[lab[i]].append(i)
allp = [(a, b) for m in g.values() if len(m) > 1 for x, a in enumerate(sorted(m)) for b in sorted(m)[x + 1:]]
# かたまりの大きさで重みが偏らないよう、かたまりを無作為に選び、その中から1組
rnd = random.Random(1225)
multi = [m for m in g.values() if len(m) > 1]
smp = []
for m in rnd.sample(multi, min(40, len(multi))):
    a, b = rnd.sample(sorted(m), 2); smp.append((a, b, len(m)))
with open(HERE / f"raw_pairs_sample_k{K}.txt", "w", encoding="utf-8") as f:
    for n, (a, b, size) in enumerate(smp, 1):
        f.write(f"#{n} かたまり{size}件\n A {year[a]} {a} | {title[a]}\n   {texts[a][:3]}\n B {year[b]} {b} | {title[b]}\n   {texts[b][:3]}\n")
print(f"\n2件以上のかたまり {len(multi)}、かたまりの中の組 {len(allp)}、標本 {len(smp)} 組を raw_pairs_sample_k{K}.txt に")
