"""生の検索結果（Internet Archive の全文検索の件）を、断片どうしの k 語の連続一致でつないでかたまりにする。
まず金魚の142断片で、手で決めた L2 と比べて k を選ぶ（組の単位の適合率・再現率）。次に生の件に当てる。"""
import csv, gzip, json, os, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from textsim import norm_words
ROOT = Path(os.environ.get("AYUMU_ROOT") or Path(__file__).resolve().parents[3])
P = ROOT / "ayumu-lab/repos/ayumurxiv/papers"
HERE = Path(__file__).resolve().parent

def clusters(texts, k):
    """texts: {id: [断片…]}。どれかの断片どうしが k 語の連続を共有する id をつなぐ"""
    par = {i: i for i in texts}
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    seen = {}
    for i, frs in texts.items():
        for fr in frs:
            w = norm_words(re.sub(r"[\[\]{}]", "", fr))
            for a in range(len(w) - k + 1):
                key = " ".join(w[a:a + k])
                j = seen.setdefault(key, i)
                if j != i: par[find(i)] = find(j)
    return {i: find(i) for i in texts}

def pairs(lab):
    g = defaultdict(list)
    for i, c in lab.items(): g[c].append(i)
    return {(a, b) for m in g.values() for x, a in enumerate(sorted(m)) for b in sorted(m)[x + 1:]}

def calibrate():
    rows = list(csv.DictReader(open(P / "2612.00004/v2/files/seconds_candidates.csv", encoding="utf-8")))
    hand = {int(r["n"]): r for r in csv.DictReader(open(HERE / "goldfish_clusters.csv", encoding="utf-8"))}
    texts = {i + 1: [r["fragment"]] for i, r in enumerate(rows)}
    print("## 金魚142断片で k を選ぶ（手の L2 文 90 と比べる。組の単位）")
    print("| k | 機械のかたまり | 適合率 | 再現率 | 手の L3（71）との一致の再現率 |"); print("|---|---|---|---|---|")
    H2 = pairs({i: hand[i]["text"] for i in hand}); H3 = pairs({i: hand[i]["formula"] for i in hand})
    for k in [5, 6, 7, 8, 9, 10, 11, 12, 14]:
        lab = clusters(texts, k); M = pairs(lab)
        print(f"| {k} | {len(set(lab.values()))} | {len(M & H2)/max(1,len(M)):.2f} | {len(M & H2)/len(H2):.2f} | {len(M & H3)/len(H3):.2f} |")

def dec(y):
    try: return f"{int(y)//10*10}s"
    except (TypeError, ValueError): return "年なし"

def goldfish_raw(ks):
    hits = [json.loads(l) for l in gzip.open(P / "2612.00004/v2/files/ia-hits.jsonl.gz", "rt", encoding="utf-8")]
    texts = defaultdict(list); year = {}; q = defaultdict(set)
    for h in hits:
        texts[h["identifier"]] += h.get("highlight") or []
        year[h["identifier"]] = h.get("year"); q[h["query"]].add(h["identifier"])
    print(f"\n## 金魚の生の検索結果: {len(hits)} 行、件（識別子）{len(texts)}、言い回し {len(q)}")
    labs = {k: clusters(texts, k) for k in ks}
    def tab(ids, label):
        c0 = Counter(dec(year[i]) for i in ids)
        ds = [d for d in sorted(c0) if d != "年なし" and int(d[:4]) >= 1980] + ["年なし"]
        early = sum(v for d, v in c0.items() if d != "年なし" and int(d[:4]) < 1980)
        print(f"\n{label}: 件 {len(ids)}（1980年より前 {early}）")
        print("| 段 | 合計 | " + " | ".join(ds) + " |"); print("|---|---|" + "---|" * len(ds))
        print("| L0 件 | " + str(len(ids)) + " | " + " | ".join(str(c0[d]) for d in ds) + " |")
        out = {}
        for k in ks:
            g = defaultdict(list)
            for i in ids: g[labs[k][i]].append(i)
            cy = Counter()
            for m in g.values():
                ys = [int(year[i]) for i in m if year[i]]
                cy[dec(min(ys)) if ys else "年なし"] += 1
            print(f"| k={k} | {len(g)} | " + " | ".join(str(cy[d]) for d in ds) + " |")
            print(f"| L0÷k={k} | {len(ids)/len(g):.2f} | " + " | ".join(f"{c0[d]/cy[d]:.2f}" if cy[d] else "—" for d in ds) + " |")
            out[k] = (len(g), sorted((len(m) for m in g.values()), reverse=True)[:8])
        return out
    o = tab(list(texts), "全部の言い回し")
    print("  大きいかたまり:", {k: v[1] for k, v in o.items()})
    for query in sorted(q, key=lambda x: -len(q[x])):
        if len(q[query]) >= 150: tab(sorted(q[query]), f"言い回し {query}")
    # 読んで確かめるための標本: k=8 でつながった組から無作為に
    import random
    rnd = random.Random(1225)
    for k in ks:
        g = defaultdict(list)
        for i in texts: g[labs[k][i]].append(i)
        multi = [m for m in g.values() if len(m) > 1]
        allp = [(a, b) for m in multi for x, a in enumerate(sorted(m)) for b in sorted(m)[x + 1:]]
        print(f"\nk={k}: 2件以上のかたまり {len(multi)}、かたまりの中の組 {len(allp)}")
        if k == ks[0]:
            smp = rnd.sample(allp, min(40, len(allp)))
            with open(HERE / "raw_pairs_sample.jsonl", "w", encoding="utf-8") as f:
                for a, b in smp:
                    f.write(json.dumps({"a": a, "b": b, "ya": year[a], "yb": year[b], "ta": texts[a][:2], "tb": texts[b][:2]}, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    calibrate()
    goldfish_raw([8, 12])
