"""1760〜1859 年を 5 年ごとに、ダチョウが頭を砂/茂みに隠す句を IA 全文検索で集める。結果 harvest2.jsonl。
断片に ostrich と 頭/首 と 場所語が同居するものだけ残す（雑音を落とす）。判定は人が読む。"""
import json, re, time, sys
sys.path.insert(0, ".")
from search_ostrich_ia import search
Q = {
 "sand_head": '"ostrich" AND "head in the sand"', "sand_sands": '"ostrich" AND "head in the sands"',
 "sand_into": '"ostrich" AND "head into the sand"', "sand_bury": '"ostrich" AND "buries its head"',
 "sand_hides": '"ostrich" AND "hides its head"', "sand_hide_his": '"ostrich" AND "hides his head"',
 "bush_head": '"ostrich" AND "head in a bush"', "bush_into": '"ostrich" AND "head into a bush"',
 "bush_neck": '"ostrich" AND "head and neck" AND "bush"', "bush_shrub": '"ostrich" AND "head" AND "shrub"',
}
pat = re.compile(r"(o[sſ]trich|o[sſ]triches).{0,200}?(head|neck).{0,60}?(sand|bush|buſh|shrub|thicket|hedge)|(head|neck).{0,60}?(sand|ſand|bush|buſh|shrub|thicket).{0,200}?o[sſ]trich", re.I|re.S)
Y0 = int(sys.argv[1]) if len(sys.argv) > 1 else 1760
Y1 = int(sys.argv[2]) if len(sys.argv) > 2 else 1860
OUTF = sys.argv[3] if len(sys.argv) > 3 else "harvest2.jsonl"
out = open(OUTF, "w", encoding="utf-8"); n = 0
for y in range(Y0, Y1, 5):
    for name, q in Q.items():
        try: t, hits = search(q, y, y + 4, 40)
        except Exception as e: print(name, y, "err", str(e)[:60], flush=True); time.sleep(3); continue
        for h in hits:
            s = " ".join(h["snippets"]).replace("\n", " ")
            if pat.search(s):
                h.update(query=name, period=f"{y}-{y+4}"); out.write(json.dumps(h, ensure_ascii=False) + "\n"); n += 1
        print(name, y, t, flush=True); time.sleep(1)
print("合計", n)
