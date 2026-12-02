"""金魚と秒数の断片に、書き方の型を別系統のモデル（codex）に付けさせる。
元の読み（claims.csv）や資料の ID・年は渡さない。渡すのは断片の本文だけ。

  .venv/bin/python ayumu-lab/research/goldfish-memory/code_stance.py run
"""
import csv, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
OUT = HERE / "stance_codex.jsonl"
BATCH = 40

RULES = """Each numbered text is a short fragment (a few words either side of a match) from a book, magazine or web page. Each mentions a goldfish and a number of seconds.
For each fragment, code from what the words say, not from what you know:
- topic: "memory" if the seconds describe how long a goldfish remembers; "attention" if they describe an attention span or concentration; "other" otherwise (e.g. an unrelated measurement, a feeding time, a lab protocol).
- seconds: the number of seconds as an integer, or null.
- stance: one of
    "assertion"  the text states the figure as plain fact;
    "hearsay"    the text hedges or attributes it vaguely ("they say", "it is said", "I read", "apparently", "supposedly");
    "denial"     the text says the figure is a myth or wrong;
    "question"   the text asks whether it is true;
    "figurative" the figure is used only as a comparison or joke about a person or thing (e.g. "attention span of a goldfish: nine seconds" about humans);
    "unclear"    the fragment is too short to tell.
- named_source: true if the text names who or what the figure comes from (a study, a person, an organisation); otherwise false.
Answer with one JSON object per line, nothing else:
{"n": <number>, "topic": "...", "seconds": <int or null>, "stance": "...", "named_source": <true/false>}
"""

def rows():
    out=[]
    for i,r in enumerate(csv.DictReader(open(HERE/"seconds_candidates.csv",encoding="utf-8")),1):
        out.append((i,r))
    return out

def run():
    from review_research import ask_codex, CODEX_MODEL
    done=set()
    if OUT.exists():
        done={json.loads(l)["n"] for l in OUT.read_text().splitlines() if l.strip()}
    todo=[(i,r) for i,r in rows() if i not in done]
    print(f"対象 {len(rows())} 件、未判定 {len(todo)} 件", flush=True)
    for k in range(0,len(todo),BATCH):
        chunk=todo[k:k+BATCH]
        body="\n".join(f"[{i}] {r['fragment']}" for i,r in chunk)
        text,_=ask_codex(RULES+"\n\n"+body, CODEX_MODEL, effort="medium")
        got={}
        for line in text.splitlines():
            line=line.strip()
            if line.startswith("{"):
                o=json.loads(line); got[int(o["n"])]=o
        miss=[i for i,_ in chunk if i not in got]
        if miss:
            raise SystemExit(f"codex の返答に {len(miss)} 件の欠け: {miss[:10]}\n{text[:800]}")
        with OUT.open("a",encoding="utf-8") as f:
            for i,_ in chunk: f.write(json.dumps(got[i],ensure_ascii=False)+"\n")
        print(f"  {k+len(chunk)}/{len(todo)}", flush=True)

if __name__=="__main__":
    {"run":run}[sys.argv[1]]()
