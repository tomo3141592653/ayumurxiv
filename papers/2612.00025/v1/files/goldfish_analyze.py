"""金魚: まとめる前後の年代ごとの件数・言い方の型・初出の年。"""
import csv, json, os, sys
from collections import Counter, defaultdict
from pathlib import Path
from goldfish_clusters import build, D
HERE = Path(__file__).resolve().parent
rows, cl = build()
st = {}
for l in open(D / "stance_codex.jsonl", encoding="utf-8"):
    d = json.loads(l); st[d["n"]] = d
LEVELS = [("L0 件", None), ("L1 作品", "work"), ("L2 文", "text"), ("L2 ゆるい", "text_loose"), ("L3 決まり文句", "formula")]
DEC = ["1990s", "2000s", "2010s", "2020s", "年なし"]
ORDER = ["hearsay", "assertion", "figurative", "denial", "question", "unclear"]
def dec(y):
    if not y: return "年なし"
    y = int(y); return f"{y//10*10}s"
def units(key):
    """かたまりごとに 年・topic・秒・型 を決める（rules.md: 年は最早、符号は多数決、同数は最早の件）"""
    g = defaultdict(list)
    for o in cl: g[o[key] if key else o["n"]].append(o)
    us = []
    for k, mem in g.items():
        ys = sorted(int(o["year_item"]) for o in mem if o["year_item"])
        first = min(mem, key=lambda o: (int(o["year_item"]) if o["year_item"] else 9999, o["n"]))
        def vote(field):
            c = Counter(st[o["n"]][field] for o in mem)
            top = c.most_common(); best = [v for v, x in top if x == top[0][1]]
            return (best[0] if len(best) == 1 else st[first["n"]][field]), len(c)
        stance, ns = vote("stance"); topic, nt = vote("topic"); sec, nsec = vote("seconds")
        us.append(dict(key=k, n=len(mem), year=ys[0] if ys else None, stance=stance, topic=topic, seconds=sec,
                       src=any(st[o["n"]]["named_source"] for o in mem), split_stance=ns > 1, split_topic=nt > 1, split_sec=nsec > 1,
                       undated_members=sum(1 for o in mem if not o["year_item"]), members=[o["n"] for o in mem]))
    return us
res = {}
for name, key in LEVELS:
    us = units(key); res[name] = us
print("## 1. 年代ごとの数（全部の話題）")
print("| 段 | 合計 | " + " | ".join(DEC) + " |"); print("|---|---|" + "---|" * len(DEC))
base = Counter(dec(u["year"]) for u in res["L0 件"])
for name, _ in LEVELS:
    c = Counter(dec(u["year"]) for u in res[name])
    print(f"| {name} | {len(res[name])} | " + " | ".join(str(c[d]) for d in DEC) + " |")
print("\n膨らみ（L0 ÷ その段。年はかたまりの最早の年に寄せたあと）")
for name, _ in LEVELS[1:]:
    c = Counter(dec(u["year"]) for u in res[name])
    print(f"  {name}: 全体 {142/len(res[name]):.2f} | " + ", ".join(f"{d} {base[d]}/{c[d]}={base[d]/c[d]:.2f}" for d in DEC if c[d]))
print("\n## 2. 記憶の主張の言い方の型（年代ごと。元の論文の図1と同じ切り方）")
for name, _ in LEVELS:
    print(f"\n### {name}")
    print("| 年代 | n | " + " | ".join(ORDER) + " |"); print("|---|---|" + "---|" * len(ORDER))
    for d in DEC:
        us = [u for u in res[name] if u["topic"] == "memory" and dec(u["year"]) == d]
        c = Counter(u["stance"] for u in us)
        print(f"| {d} | {len(us)} | " + " | ".join(str(c[s]) for s in ORDER) + " |")
print("\n## 3. 初出の年（年の付いた件のうち最早）")
for label, f in [("記憶・秒数", lambda u: ("memory", u["seconds"]) if u["topic"] == "memory" else None),
                 ("注意・秒数", lambda u: ("attention", u["seconds"]) if u["topic"] == "attention" else None),
                 ("記憶・型", lambda u: u["stance"] if u["topic"] == "memory" else None)]:
    print(f"\n{label}")
    tab = {}
    for name, _ in LEVELS:
        m = {}
        for u in res[name]:
            v = f(u)
            if v is None or not u["year"]: continue
            m[v] = min(m.get(v, 9999), u["year"])
        tab[name] = m
    keys = sorted(tab["L0 件"], key=str)
    for k in keys:
        vals = [tab[name].get(k, "—") for name, _ in LEVELS]
        mark = "" if len(set(vals)) == 1 else "  ←動く"
        print(f"  {k}: " + " / ".join(str(v) for v in vals) + mark)
print("\n## 4. 秒数の分布（記憶の主張）")
for name, _ in LEVELS:
    c = Counter(u["seconds"] for u in res[name] if u["topic"] == "memory")
    tot = sum(c.values()); print(f"  {name}: n={tot} " + ", ".join(f"{k}秒 {v}({v/tot:.0%})" for k, v in sorted(c.items(), key=lambda kv: -kv[1])))
print("\n## 5. 出典を名指す断片"); 
for name, _ in LEVELS: print(f"  {name}: {sum(u['src'] for u in res[name])} / {len(res[name])}")
print("\n## 6. 同じかたまりの中で符号が割れたもの（L2 文）")
for u in res["L2 文"]:
    if u["n"] > 1 and (u["split_stance"] or u["split_topic"] or u["split_sec"]):
        print("  ", u["key"], [(n, st[n]["topic"], st[n]["seconds"], st[n]["stance"]) for n in u["members"]])
print("\n## 7. 年なしの件のうち、かたまりから年をもらえた数")
for name, key in LEVELS[1:]:
    got = sum(u["undated_members"] for u in res[name] if u["year"])
    print(f"  {name}: {got} / 年なし {sum(1 for o in cl if not o['year_item'])}")
print("\n## 8. かたまりの大きさ（L2 文）"); print("  ", sorted((u["n"] for u in res["L2 文"]), reverse=True)[:15], "… 1件だけ:", sum(1 for u in res["L2 文"] if u["n"] == 1))
json.dump({name: us for name, us in res.items()}, open(HERE / "goldfish_units.json", "w"), ensure_ascii=False, indent=0, default=str)
