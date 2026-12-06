"""ダチョウの記述の版（博物誌・辞書・旅行記）と、「砂に隠すというのは俗説」という否定の版を、句検索で集める。結果 harvest3.jsonl。"""
import json, re, sys, time
sys.path.insert(0, ".")
from search_ostrich_ia import search
Q = {
 "said_hide": '"ostrich" AND "is said to hide its head"', "said_bury": '"ostrich" AND "is said to bury its head"',
 "said_thrust": '"ostrich" AND "is said to thrust its head"', "fable": '"ostrich" AND "fable" AND "head in the sand"',
 "error": '"ostrich" AND "popular error" AND "head in the sand"', "never": '"ostrich" AND "never buries its head"',
 "untrue": '"ostrich" AND "head in the sand" AND "not true"', "when_pursued": '"ostrich" AND "when pursued" AND "hides its head"',
 "when_hunted": '"ostrich" AND "when hunted" AND "its head in"', "stupid": '"ostrich" AND "so stupid" AND "head"',
}
out = open("harvest3.jsonl", "w", encoding="utf-8"); n = 0
for y in range(1770, 1900, 10):
    for name, q in Q.items():
        try: t, hits = search(q, y, y + 9, 30)
        except Exception as e: print(name, y, "err", flush=True); time.sleep(3); continue
        for h in hits:
            s = " ".join(h["snippets"]).replace("\n", " ")
            if re.search(r"o[sſ]trich", s, re.I) and re.search(r"head|neck", s, re.I):
                h.update(query=name, period=f"{y}-{y+9}"); out.write(json.dumps(h, ensure_ascii=False) + "\n"); n += 1
        print(name, y, t, flush=True); time.sleep(0.8)
print("合計", n)
