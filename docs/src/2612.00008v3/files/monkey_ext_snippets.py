"""規則 22（b）: 上限の先で見つけた猿の版の候補について、表の猿の版と同じ検索の組（原稿 §2.2: "five monkeys"・"ice cold water"・
"new monkey"・"monkeys" AND "bananas" AND "ladder"）を資料で絞って引き、断片を集める。結果は monkey_ext_snippets.json。
  uv run --no-project python ayumu-lab/research/animal-parables/monkey_ext_snippets.py
"""
import json, re, time, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "lit-check"}
Q = ['"five monkeys"', '"ice cold water"', '"new monkey"', '"monkeys" AND "bananas" AND "ladder"']
IDS = ["internationalmar0000cate_x3s9", "talesfromtimeloo00icke", "customercentered0000hook", "howtobelikemikel0000will",
       "energymattershow0000raus", "leadersdigesttim0000clem_o8r2", "implementingbest0000seco", "shutuplistentrut0000theo_q9z9",
       "managementsuperv0000benn", "clinicallaborato0000unse", "consciousunconsc0000hari", "itpoliciesproced0000mich",
       "microsoftofficew0000coul", "mindgymgivemetim0000unse_i1a5", "consciousbusines0000kofm", "howtobeemployeey00glen",
       "socialentreprene0000unse_p2z0", "beginnersguideto00jeba", "maxwelldailyread0000john", "a-folha-numero-especial-2007",
       "productiveprogra0000ford", "journeytofreedom0000real", "putyourdreamtote0000maxw", "introductiontoam0000stev",
       "livelikeyoumeani0000fitz", "questforexceptio0000chau", "isbn_9781581693775", "isbn_9781609605193",
       "yahoo-group-wa1uol_pandm_net", "wiredforcultureo0000page"]
out = {}
for i in IDS:
    sn = []
    for q in Q:
        u = ("https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=3&user_query="
             + urllib.parse.quote_plus(f"({q}) AND identifier:{i}"))
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90))
            for h in d["response"]["body"]["hits"]["hits"]:
                for t in h.get("highlight", {}).get("text", []):
                    t = re.sub(r"\s+", " ", t).replace("{{{", "[").replace("}}}", "]")
                    if t not in sn: sn.append(t)
        except Exception as e:
            sn.append(f"(取得失敗: {q} {e})")
        time.sleep(0.4)
    out[i] = sn
    print(i, len(sn))
(HERE / "monkey_ext_snippets.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
