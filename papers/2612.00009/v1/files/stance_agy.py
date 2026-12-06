"""全断片の立場（stance）を agy で符号化: assert（そうだと述べる／比喩に使う）/hearsay（そう言われている・伝えられる）/deny（誤りだ・俗説だと否定する）。
結果 stance_out.json（id→stance）。"""
import json, re, sys
sys.path.insert(0, "tools")
from agy_llm import generate
D = "ayumu-lab/research/ostrich-sand/"
items = []
for f in ("coderA_items.json", "coderB_items.json", "coderC_items.json"):
    items += [{"id": f[5] + x["id"], "snippet": x["snippet"]} for x in json.load(open(D + f))]
out = {}
P = """次の英語の断片は、ダチョウが頭を隠すという話に触れた文の一部です。断片ごとに書き手の立場を符号化し、JSON の配列だけを返してください。
各要素: {"id":..., "stance":"assert"|"hearsay"|"deny"}
- assert: そうだと述べる、または人を例える比喩として使う。
- hearsay: 「と言われる」「と伝えられる」「Others say」など、伝聞として距離を置く。
- deny: 作り話・俗説・誤りだと述べる、観察と合わないと述べる。
断片:
"""
for i in range(0, len(items), 70):
    b = items[i:i+70]
    r = generate(P + json.dumps(b, ensure_ascii=False), model="gemini-4-neon")
    for x in json.loads(re.search(r"\[.*\]", r, re.S).group(0)):
        out[x["id"]] = x["stance"]
    print(i, len(out), flush=True)
json.dump(out, open(D + "stance_out.json", "w"), indent=1)
