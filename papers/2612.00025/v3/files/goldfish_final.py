"""金魚142件の最終の数（2026-12-25 夜）。一人目（goldfish_clusters.csv）と二人目（coder2/goldfish_labels.csv）の食い違いを断片・本文で裁定した表を作り、
断片の符号（元の論文）と本から読んだ符号の両方で、論文の表2・3・4・6・7の数を出す。書くのは goldfish_adjudicated.csv と goldfish_final_units.json。"""
import csv, json, random
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from pathlib import Path
from goldfish_clusters import build, D
from raw_hits import clusters, pairs
from coder2.compare import agree, load
H = Path(__file__).resolve().parent
rows, one = build(); N = [o["n"] for o in one]
ST = {json.loads(l)["n"]: json.loads(l) for l in open(D / "stance_codex.jsonl", encoding="utf-8")}
FRAG = {n: ST[n]["stance"] for n in N}
# 本から読んだ符号: 件そのものが、自分の声で「金魚の記憶（注意）が数秒というのは本当でない」と書いている（myth と呼ぶのを含む）→ 否定。根拠は books/
BOOK_WHY = {56: 'A goldfish has a memory of just three seconds MYTH! … studies have shown that goldfish have a memory span of at least three months',
 73: 'BUSTED! RESEARCH HAS SHOWN THAT GOLDFISH ARE QUITE SMART. Phil Gee of the University of Plymouth … trained goldfish to push a lever',
 75: "doesn't such a short memory span seem fishy to you? … red brick … The goldfish swam straight back over to it",
 63: 'But the truth is no joke: goldfish have a memory span of up to three months',
 51: 'However, studies have shown this to be untrue.（How It Works 108号 2018）', 131: '51 と同じ記事',
 139: "A goldfish's memory is not short. The memory of a goldfish can be counted in months, not just three seconds",
 140: 'The conclusion was that this memory span is a myth.（REC 114号の2004-03-02 の投書。111-112号の雑学リストの一文を引いている）',
 20: 'Goldfish Memory takes its title from the myth that the piscine attention span is three seconds', 105: '3 Seconds (if you want a joke) 6 Months (if you want to be serious)'}
BOOK = {**FRAG, **{n: "denial" for n in BOOK_WHY}}
REV3 = {**FRAG, **{n: "denial" for n in (56, 73, 75, 139)}}   # 点検（review-opus-1225.md）の直し
YEAR = {o["n"]: int(o["year_item"]) if o["year_item"] else None for o in one}
YEAR_KNOWN = {1: 2008, 51: 2018, 131: 2018, 140: 2004, 117: 2015, 130: 2001, 132: 2022, 133: 2001}   # 題か号から決まる年
YA = {**YEAR, 51: None}; YK = {**YEAR, **YEAR_KNOWN}                                               # 51 の 2009 は束の年で誤り → 規則により年なし
lab1 = {k: {o["n"]: o[k] for o in one} for k in ("work", "text", "text_loose", "formula")}
key = {r["id"]: int(r["n"]) for r in load(H / "coder2/goldfish_key.csv")}
two = {k: {key[r["id"]]: r[k] for r in load(H / "coder2/goldfish_labels.csv")} for k in ("work", "text", "formula")}
def merge(lab, ids, name=None):
    ks = {lab[i] for i in ids}; t = name or lab[ids[0]]
    return {n: (t if v in ks else v) for n, v in lab.items()}
A = {k: dict(v) for k, v in lab1.items()}
RULING = [  # (件, 段, 裁定)
 ([28, 43], ["work"], "43 は wombat と bogeys の2冊の合本（書誌の注記）＝その本を丸ごと含む束。二人目を採る"),
 ([81, 120, 129], ["work"], "129 は題が文字化けで本文の頭が COLLEGE ALGEBRA。120 の束には College Algebra が2つ入っている。二人目を採る"),
 ([51, 131], ["work"], "どちらも How It Works 108号（2018）。二人目を採る"),
 ([1, 35], ["text", "text_loose", "formula"], "35 はページの画像で同じ SAS の広告。Good news… は隣の記事。二人目を採る"),
 ([7, 140], ["formula"], "一文は同じ。文（L2）では、引いたうえで否定している投書なので別の文のまま。一人目を採る")]
for ids, lv, _ in RULING:
    for k in lv: A[k] = merge(A[k], ids)
for a, b in (("work", "text"), ("text", "text_loose"), ("text_loose", "formula")):
    m = defaultdict(set)
    for n in N: m[A[a][n]].add(A[b][n])
    assert all(len(s) == 1 for s in m.values()), (a, b, [x for x in m.items() if len(x[1]) > 1])
def units(lab, stance=FRAG, year=YA):
    g = defaultdict(list)
    for n in N: g[lab[n] if lab else n].append(n)
    out = []
    for k, m in g.items():
        f = min(m, key=lambda n: (year[n] or 9999, n))
        def vote(d):
            c = Counter(d(n) for n in m); t = max(c.values()); b = [v for v, x in c.items() if x == t]
            return b[0] if len(b) == 1 else d(f)
        out.append(dict(key=str(k), members=m, n=len(m), year=year[f], stance=vote(lambda n: stance[n]), topic=vote(lambda n: ST[n]["topic"]), seconds=vote(lambda n: ST[n]["seconds"]), src=any(ST[n]["named_source"] for n in m)))
    return out
dec = lambda y: f"{y//10*10}s" if y else "年なし"
DS = ["1990s", "2000s", "2010s", "2020s", "年なし"]; OR = ["hearsay", "assertion", "figurative", "denial", "question", "unclear"]
LV = [("件", None), ("作品", "work"), ("文", "text"), ("ゆるい", "text_loose"), ("決まり文句", "formula")]
cell = lambda us, d: Counter(u["stance"] for u in us if u["topic"] == "memory" and dec(u["year"]) == d)
def ci(k, n):
    def tail(p, up): return sum(comb(n, i) * p**i * (1-p)**(n-i) for i in (range(k, n+1) if up else range(0, k+1)))
    def solve(up):
        a, b = 0.0, 1.0
        for _ in range(60):
            m = (a+b)/2
            if (tail(m, up) < .025) == up: a = m
            else: b = m
        return a
    pr = [comb(n, i) / 2**n for i in range(n+1)]
    return (0 if k == 0 else solve(True)), (1 if k == n else solve(False)), sum(x for x in pr if x <= pr[k] + 1e-12)
if __name__ == "__main__":
    with open(H / "goldfish_adjudicated.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["n", "identifier", "year_used", "year_known", "work", "text", "text_loose", "formula", "stance_fragment", "stance_book", "stance_book_evidence", "ruling"])
        for n in N: w.writerow([n, one[n-1]["identifier"], YA[n] or "", YK[n] or "", A["work"][n], A["text"][n], A["text_loose"][n], A["formula"][n], FRAG[n], BOOK[n], BOOK_WHY.get(n, ""), " / ".join(t for ids, _, t in RULING if n in ids)])
    print("## 表2・3"); base = None
    for nm, k in LV:
        us = units(A.get(k)); c = Counter(dec(u["year"]) for u in us)
        r2 = defaultdict(int)
        for u in us: r2[dec(u["year"])] += u["n"]
        print(f"{nm}: {len(us)} | " + ", ".join(f"{d} {c[d]}" for d in DS) + f" | 件÷ {142/len(us):.2f} | 件をかたまりの年代に寄せて " + ", ".join(f"{d} {r2[d]/c[d]:.2f}" for d in DS if c[d]))
    tx = units(A["text"]); print("文: 2件以上", sum(u["n"] > 1 for u in tx), "単独", sum(u["n"] == 1 for u in tx), "大きさ", sorted((u["n"] for u in tx), reverse=True)[:8], "| 作品 2件以上", sum(u["n"] > 1 for u in units(A["work"])), "| 年なしの件で年をもらう", sum(1 for u in tx if u["year"] for n in u["members"] if not YA[n]), "/", sum(1 for n in N if not YA[n]))
    out = {}
    for sn, s in (("断片の符号", FRAG), ("本の符号", BOOK)):
        print(f"\n## 表4 {sn}")
        for d in DS:
            for nm, k in LV[:3]:
                c = cell(units(A.get(k), s), d); print(f"  {d} {nm}: n={sum(c.values())} " + ", ".join(f"{x} {c[x]}" for x in OR))
        out[sn] = {nm: units(A.get(k), s) for nm, k in LV[:3]}
    json.dump(out, open(H / "goldfish_final_units.json", "w"), ensure_ascii=False)
    print("\n## 2010年代 否定:断定 と 2000年代 断定:比喩:否定（まとめた人 × 符号 × 年）")
    for ln, L, yr in (("一人目", lab1, YEAR), ("二人目", two, YEAR), ("裁定", A, YA), ("裁定・年を補う", A, YK)):
        for sn, s in (("断片", FRAG), ("点検の3冊", REV3), ("本", BOOK)):
            t = []
            for nm, k in LV[:3]:
                b = cell(units(L.get(k), s, yr), "2010s"); a = cell(units(L.get(k), s, yr), "2000s"); t.append(f"{nm} {b['denial']}:{b['assertion']} / {a['assertion']}:{a['figurative']}:{a['denial']}")
            print(f"  {ln} × {sn}: " + " | ".join(t))
    print("\n## 不確かさ")
    for sn, s in (("断片", FRAG), ("本", BOOK)):
        for nm, k in LV[:3]:
            c = cell(units(A.get(k), s), "2010s"); d, a = c["denial"], c["assertion"]; lo, hi, p = ci(d, d + a); print(f"  {sn} {nm} {d}:{a} 割合 {d/(d+a):.2f}（{lo:.2f}–{hi:.2f}）p={p:.2f}")
        T = A["text"]; ks = sorted(set(T.values())); rec = {k: [0]*4 for k in ks}
        for off, lab in ((0, None), (2, T)):
            for u in units(lab, s):
                if u["topic"] == "memory" and dec(u["year"]) == "2010s" and u["stance"] in ("denial", "assertion"): rec[T[u["members"][0]]][off + (u["stance"] == "assertion")] += 1
        V = list(rec.values()); rnd = random.Random(1225); R = []
        for _ in range(20000):
            t = [sum(x) for x in zip(*rnd.choices(V, k=len(V)))]
            if t[0]+t[1] and t[2]+t[3]: R.append((t[0]/(t[0]+t[1]), t[2]/(t[2]+t[3]), t[0]/(t[0]+t[1]) - t[2]/(t[2]+t[3])))
        for i, nm in enumerate(("件", "文", "件−文")):
            x = sorted(r[i] for r in R); print(f"    再標本 {sn} {nm}: 95% {x[int(.025*len(x))]:.2f}〜{x[int(.975*len(x))]:.2f}")
        L = Counter()
        for k in ks:
            c = Counter(s[n] for n in N if ST[n]["topic"] == "memory" and dec(YA[n]) == "2010s" and T[n] != k); L[(c["denial"], c["assertion"], k if k == "openstax_urban_legend" else "ほか")] += 1
        print("    かたまりを1つ除いた件の否定:断定", dict(L))
    print("\n## 初出（値ごと、件/作品/文/決まり文句）と表6")
    for lab, f in (("記憶秒", lambda u: u["seconds"] if u["topic"] == "memory" else None), ("記憶型", lambda u: u["stance"] if u["topic"] == "memory" else None), ("注意秒", lambda u: u["seconds"] if u["topic"] == "attention" else None)):
        tab = []
        for nm, k in LV:
            if nm == "ゆるい": continue
            m = {}
            for u in units(A.get(k)):
                if f(u) is not None and u["year"]: m[f(u)] = min(m.get(f(u), 9999), u["year"])
            tab.append(m)
        print(" ", lab, {k: [t.get(k) for t in tab] for k in tab[0]} )
    for nm, k in LV[:3]:
        us = units(A.get(k)); at = Counter(u["stance"] for u in us if u["topic"] == "attention"); s3 = [u["seconds"] for u in us if u["topic"] == "memory"]
        print(f"  {nm}: 記憶 {len(s3)} 注意 {sum(at.values())} 注意の型 {dict(at)} | 3秒 {s3.count(3)/len(s3):.0%} | 出典 {sum(u['src'] for u in us)}/{len(us)}")
    print("\n## 表7 機械の k 語（裁定した文と比べる）"); FR = {n: [rows[n-1]["fragment"]] for n in N}; HP = pairs(A["text"]); big = {n for n in N if A["text"][n] == "openstax_urban_legend"}
    for k in (6, 8, 9, 10, 12, 14):
        m = clusters(FR, k); M = pairs(m); o = {p for p in HP if p[0] not in big}; print(f"  {k}: {len(set(m.values()))} 適合 {len(M&HP)/len(M):.2f} 再現 {len(M&HP)/len(HP):.2f}（OpenStax の外 {len(M&o)}/{len(o)}）" + (f" 取りこぼし {len(HP-M)}/{len(HP)} {dict(Counter(A['text'][a] for a, b in HP-M))}" if k == 12 else ""))
        us = units(m); a = cell(us, "2000s"); b = cell(us, "2010s"); print(f"      2000s 断定:比喩 {a['assertion']}:{a['figurative']} 2010s 否定:断定 {b['denial']}:{b['assertion']}")
    print("\n## 裁定との一致"); 
    for nm, L in (("一人目", lab1), ("二人目", two)):
        for k in ("work", "text", "formula"): r = agree(L[k], A[k])[0]; print(f"  {nm} {k}: ARI {r['ari']:.3f} 片方だけ {r['only1']}/{r['only2']}")
