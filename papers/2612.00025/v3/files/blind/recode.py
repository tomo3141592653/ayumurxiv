"""記憶の件115を、元の符号・集計・裁定・題・年を見せずに、別系統のモデル（codex）に2回読ませる。
F: 元の論文と同じ断片1つだけ。C: 断片と、同じ件の中の検索で得た断片（元の生の検索結果・books/sweep.jsonl・books/snippets.jsonl のうち件の ID と text の欄を持つ行＝2冊分）。
並べ替えて番号を振り直し、回ごとに別のセッション。否定→ほかの型、判定できない、も同じように許す。
  python blind/recode.py build   入力 input_F.txt・input_C.txt と key.csv を書く
  python blind/recode.py run F|C  codex に読ませて labels_F.jsonl・labels_C.jsonl に書く（続きから）
  python blind/recode.py report  元の符号・本の符号と比べる"""
import csv, gzip, json, random, re, sys
from collections import Counter, defaultdict
from pathlib import Path
B = Path(__file__).resolve().parent; H = B.parent; sys.path.insert(0, str(H))
import goldfish_final as G
MODEL_BATCH = 40
RULES = """Each numbered entry below is %s from one book, magazine or web page found by a full-text search. Each mentions a goldfish and a number of seconds of memory. Line breaks, spelling and word order can be damaged by scanning.
%s
Code how the publication treats the claim that a goldfish's memory lasts only some seconds. Code from what the words say, not from what you know about goldfish or about the publication. Exactly one stance:
  "assertion"  states the figure as plain fact;
  "hearsay"    hedges or attributes it vaguely ("they say", "I read", "apparently", "supposedly") without rejecting it;
  "denial"     says in the publication's own voice that the claim is untrue, a myth or wrong (a heading that states the claim in order to reject it is a denial; a character in fiction, a remark about one person's pet or an unanswered quiz question is not);
  "question"   asks whether it is true, no answer visible;
  "figurative" uses the figure only as a comparison or joke about a person or thing;
  "unclear"    the words shown do not settle it.
Do not look anything up and do not run any command. All codes are equally acceptable; do not try to balance them.
Answer with one JSON object per line and nothing else, one for every entry; "words" is the shortest quotation (at most 15 words) that decides the code:
{"id": "...", "stance": "...", "words": "..."}
"""
WHAT = {"F": ("one short fragment (a few words either side of a match)", ""),
        "C": ("a set of short fragments (a few words either side of a match)", "The first fragment (>>) contains the claim; the others (-) come from searches inside the same publication, in no particular order, and may be unrelated to it.")}
cl = lambda x: re.sub(r"\s+", " ", re.sub(r"\{\{\{|\}\}\}|[\[\]]", "", x)).strip()
def material():
    M = [n for n in G.N if G.ST[n]["topic"] == "memory"]; ids = {G.rows[n-1]["identifier"]: n for n in M}; X = defaultdict(list)
    for l in gzip.open(G.D / "ia-hits.jsonl.gz", "rt"):
        h = json.loads(l)
        if h["identifier"] in ids: X[ids[h["identifier"]]] += map(cl, h["highlight"])
    for l in open(H / "books/sweep.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r["n"] in M: X[r["n"]] += map(cl, r["frags"])
    for l in open(H / "books/snippets.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r.get("id") in ids: X[ids[r["id"]]].append(cl(r["text"]))
    return M, X
def build():
    M, X = material(); r = random.Random(20261226); key = []
    for v in "FC":
        o = M[:]; r.shuffle(o); out = []
        for i, n in enumerate(o, 1):
            q = f"{v}{i:03d}"; key.append((q, n)); fr = cl(G.rows[n-1]["fragment"]); L = [f"[{q}]", ">> " + fr]
            if v == "C":
                seen = [fr]
                for t in sorted(set(X[n]), key=lambda t: (-len(t), t)):
                    if not any(t[5:-5] in s for s in seen): seen.append(t)
                rest = seen[1:]; r.shuffle(rest); L += ["-  " + t for t in rest]
            out.append("\n".join(L))
        (B / f"input_{v}.txt").write_text("\n\n".join(out) + "\n", encoding="utf-8"); print(v, len(out), "件", sum(map(len, out)), "字")
    with open(B / "key.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(["id", "n"]); w.writerows(key)
def run(v):
    sys.path.insert(0, str(G.D.parents[6] / "tools"))
    from review_research import ask_codex, CODEX_MODEL
    E = (B / f"input_{v}.txt").read_text(encoding="utf-8").strip().split("\n\n"); OUT = B / f"labels_{v}.jsonl"
    got = {json.loads(l)["id"] for l in open(OUT, encoding="utf-8")} if OUT.exists() else set()
    todo = [e for e in E if e[1:5] not in got]
    for k in range(0, len(todo), MODEL_BATCH):
        c = todo[k:k+MODEL_BATCH]; text, _ = ask_codex(RULES % WHAT[v] + "\n" + "\n\n".join(c), CODEX_MODEL, effort="medium")
        a = {o["id"]: o for o in (json.loads(l) for l in text.splitlines() if l.strip().startswith("{"))}
        miss = [e[1:5] for e in c if e[1:5] not in a]
        if miss: raise SystemExit(f"返答に欠け {miss}\n{text[:600]}")
        with open(OUT, "a", encoding="utf-8") as f:
            for e in c: f.write(json.dumps(a[e[1:5]], ensure_ascii=False) + "\n")
        print(v, k + len(c), "/", len(todo), flush=True)
def report():
    K = {r["id"]: int(r["n"]) for r in csv.DictReader(open(B / "key.csv"))}
    S = {v: {K[o["id"]]: o for o in (json.loads(l) for l in open(B / f"labels_{v}.jsonl", encoding="utf-8"))} for v in "FC"}
    F, C = ({**G.FRAG, **{n: o["stance"] for n, o in S[v].items()}} for v in "FC"); M = sorted(S["F"]); assert M == sorted(S["C"]) and len(M) == 115
    def kap(a, b):
        po = sum(a[n] == b[n] for n in M) / len(M); x, y = Counter(a[n] for n in M), Counter(b[n] for n in M); pe = sum(x[s] * y[s] for s in x) / len(M)**2; return f"一致 {po:.2f} κ {(po-pe)/(1-pe):.2f}"
    for nm, a, b in (("元の符号 → 伏せた断片", G.FRAG, F), ("本の符号 → 伏せた文脈", G.BOOK, C), ("伏せた断片 → 伏せた文脈", F, C), ("元の符号 → 伏せた文脈", G.FRAG, C)):
        print(f"## {nm}: {kap(a, b)}", dict(Counter((a[n], b[n]) for n in M if a[n] != b[n])))
        for n in M:
            if a[n] != b[n] and "denial" in (a[n], b[n]): print(f"   #{n} {G.dec(G.YA[n])} [{G.A['text'][n]}] {a[n]} → {b[n]} | {(S['F'] if b is F else S['C'])[n]['words']}")
    print("## 否定:断定（件 / 作品 / 文）と全部の型（文）")
    for d in ("2000s", "2010s"):
        for nm, s in (("元の符号", G.FRAG), ("本の符号", G.BOOK), ("伏せた断片", F), ("伏せた文脈", C)):
            c = [G.cell(G.units(G.A.get(k), s), d) for _, k in G.LV[:3]]; print(f"  {d} {nm}: " + " / ".join(f"{x['denial']}:{x['assertion']}" for x in c), dict(c[2]), "p=%.2f" % G.ci(c[2]["denial"], c[2]["denial"] + c[2]["assertion"])[2])
if __name__ == "__main__": {"build": build, "run": lambda: run(sys.argv[2]), "report": report}[sys.argv[1]]()
