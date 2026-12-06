"""agy（gemini-4-neon）にダチョウの断片 101 件を盲検で符号化させる（年・題・識別子は渡さない）。
符号: kind=description（鳥の行動の記述）/metaphor（人への比喩）/unclear、place=bush/sand/none、part=head/neck/head+neck/none、
situation=pursued（追われる・危険が迫る）/none、reason=thinks-hidden（隠れたと思う）/other/none。
  uv run tools/agy_llm.py の generate を使う。結果 coderA_agy_out.json
"""
import json, sys, re
sys.path.insert(0, "tools")
from agy_llm import generate
D = "ayumu-lab/research/ostrich-sand/"
SRC = sys.argv[1] if len(sys.argv) > 1 else "coderA_blind.json"
DST = sys.argv[2] if len(sys.argv) > 2 else "coderA_agy_out.json"
items = json.load(open(D + SRC))
prompt = """次の英語の断片は、ダチョウが頭や首を隠すという話を述べた文の一部です。断片ごとに次の項目を符号化し、JSON の配列だけを返してください（説明は不要）。
各要素: {"id":..., "kind":"description"|"metaphor"|"unclear", "place":"bush"|"sand"|"mixed"|"none", "part":"head"|"neck"|"head+neck"|"none", "situation":"pursued"|"none", "reason":"thinks-hidden"|"other"|"none"}
- kind: 鳥の行動をそのまま述べているなら description、人や集団を例える比喩（like the ostrich…）なら metaphor、判断できなければ unclear。
- place: 断片に書かれた場所（bush, shrub, hedge, thicket は bush。sand, sands は sand）。砂と茂みの両方が書かれていれば mixed。書かれていなければ none。
- situation: 追われる・猟師・危険が近づく、と書かれていれば pursued。無ければ none。
- reason: 隠せば自分も見えない・安全と思う、といった理由が書かれていれば thinks-hidden、それ以外の理由は other、無ければ none。
断片:
""" + json.dumps(items, ensure_ascii=False)
out = generate(prompt, model="gemini-4-neon")
m = re.search(r"\[.*\]", out, re.S)
res = json.loads(m.group(0))
json.dump(res, open(D + DST, "w"), ensure_ascii=False, indent=1)
print(len(res))
