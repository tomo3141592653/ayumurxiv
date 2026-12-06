"""作品の題と年から、ジャンルと出版地域（英・米・他）を agy で付ける（層別の確認用。題だけからの推定で誤りうる）。結果 genre_out.json（題→{genre,region}）。"""
import json, re, sys
sys.path.insert(0, "../../../tools")
from agy_llm import generate
SETS=[("coderA_items.json"),("coderB_items.json"),("coderC_items.json")]
t={}
for f in SETS:
    for x in json.load(open(f)): t[x["_title"]]=x["_year"]
titles=sorted(t); out={}
P="""次は英語の本・雑誌の題と刊行年です。題ごとに、ジャンルと出版地域を推定し、JSON の配列だけを返してください。
各要素: {"i":番号,"genre":"sermon_religious"|"politics_journalism"|"natural_history_children"|"fiction"|"other","region":"UK"|"US"|"other"}
sermon_religious=説教・信仰・聖書の本、politics_journalism=政治・時事・雑誌新聞・演説、natural_history_children=博物誌・動物・子ども向け・教科書、fiction=小説・詩・戯曲、other=その他。地域は題や出版社の様子から推定（分からなければ other）。
"""
for i0 in range(0,len(titles),80):
    b=[{"i":i0+k,"title":ti[:110],"year":t[ti]} for k,ti in enumerate(titles[i0:i0+80])]
    r=generate(P+json.dumps(b,ensure_ascii=False),model="gemini-4-neon")
    for x in json.loads(re.search(r"\[.*\]",r,re.S).group(0)):
        out[titles[x["i"]]]={"genre":x["genre"],"region":x["region"]}
    print(i0,len(out),flush=True)
json.dump(out,open("genre_out.json","w"),ensure_ascii=False,indent=1)
