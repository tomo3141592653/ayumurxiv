"""二人目の判定者として、別系統のモデル（codex、OpenAI 系）に、元の判定を見せずに原文の抜粋から要素を判定させ、
著者（Claude 系）の判定 features.csv と照合する。

対象は、全文を読んだ資料（read=R）のうち、抜粋ファイル（passages/）がある資料。
判定者に渡すのは規則と抜粋の本文だけで、features.csv の値・資料の ID・著者のメモは渡さない。
同じ誤読を両方のモデルがする可能性は残る（照合で測れるのは食い違いだけ）。

  .venv/bin/python ayumu-lab/research/pike-glass/recode.py run      # codex に判定させて recode_codex.jsonl に書く（済んだ分は飛ばす）
  .venv/bin/python ayumu-lab/research/pike-glass/recode.py compare  # 照合して一致率・カッパ・食い違いを出す
"""
import csv, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
OUT = HERE / "recode_codex.jsonl"
ELEMENTS = ["newcomers_eaten", "stunned", "one_inch_stop", "shares_meat", "starvation", "human_lesson"]
BATCH = 8

RULES = """You are coding retellings of one story for a study of how it changed. In 1873 Karl Möbius reported that a pike
(Hecht) kept behind a glass pane in an aquarium stopped attacking the small fish on the other side, and after the
pane was removed left those fish alone. Later writers retold this, sometimes with a perch instead of a pike.

Each text below is an excerpt from one book, magazine or newspaper. Find the retelling of the glass-partition
experiment in it (if the excerpt contains several unrelated passages, use the one about a predatory fish separated
from its prey by glass). Code these six elements from what the text says, not from what you know about the story:

- newcomers_eaten: yes if the text says that fish newly put into the tank after the training (new or strange fish)
  were eaten or attacked by the predator. A text in which the predator spares the prey but eats "other kinds" of
  fish is no (that is a distinction between kinds of fish, not between known and new fish).
- stunned: yes if the predator is said to be stunned, knocked senseless, or to lie as if dead after hitting the glass.
  Merely bruising its nose or bumping is no.
- one_inch_stop: yes if the predator is said to stop or halt a short distance (an inch, einen Zoll, etc.) from its
  former prey.
- shares_meat: yes if the predator is said to share food (meat) thrown in with the small fish.
- starvation: yes if the predator is said to die of hunger, or to be going to starve to death, with the prey around it.
  Merely "hungry" or "starving" as an adjective without dying is no.
- human_lesson: yes if the text draws a lesson about people (human habits, education, belief, management, religion,
  society) from the story. A lesson only about animal learning or memory is no.

Use "unclear" only when the excerpt does not contain enough of the retelling to tell.
Answer with one JSON object per text, one per line, nothing else:
{"text": <number>, "newcomers_eaten": "yes|no|unclear", "stunned": ..., "one_inch_stop": ..., "shares_meat": ...,
 "starvation": ..., "human_lesson": ..., "evidence": "<a few words quoted from the text for each yes>"}
"""


def targets():
    files = {p.name: p for p in (HERE / "passages").glob("*.txt")}
    out = []
    for r in csv.DictReader(open(HERE / "features.csv", encoding="utf-8")):
        if r["read"] != "R" or not r["source"].startswith("IA "):
            continue
        ident = r["source"][3:].split("（")[0].strip()
        hit = [p for n, p in files.items() if n.split("_", 1)[1][:-4] == ident]
        if hit:
            out.append((r["id"], hit[0]))
    return out


def run():
    from review_research import ask_codex, CODEX_MODEL
    done = set()
    if OUT.exists():
        done = {json.loads(l)["id"] for l in OUT.read_text().splitlines() if l.strip()}
    todo = [(i, p) for i, p in targets() if i not in done]
    print(f"対象 {len(targets())} 件、未判定 {len(todo)} 件", flush=True)
    for k in range(0, len(todo), BATCH):
        chunk = todo[k:k + BATCH]
        body = "\n\n".join(f"=== TEXT {j + 1} ===\n" + p.read_text(encoding="utf-8")[:18000] for j, (_, p) in enumerate(chunk))
        text, _ = ask_codex(RULES + "\n\n" + body, CODEX_MODEL, effort="medium")
        got = {}
        for line in text.splitlines():
            line = line.strip()
            if line.startswith("{"):
                o = json.loads(line)
                got[int(o["text"])] = o
        if len(got) != len(chunk):
            raise SystemExit(f"codex の返答が {len(chunk)} 件のうち {len(got)} 件しか読めなかった:\n{text[:2000]}")
        with OUT.open("a", encoding="utf-8") as f:
            for j, (i, p) in enumerate(chunk):
                o = got[j + 1]
                o.update({"id": i, "file": p.name})
                f.write(json.dumps(o, ensure_ascii=False) + "\n")
        print(f"  {k + len(chunk)}/{len(todo)}", flush=True)


def norm_mine(v):
    v = v.strip().lower()
    if v.startswith("yes"):
        return "yes"
    if not v or v.startswith(("—", "-", "不明", "?")):
        return "unclear"
    return "no"


def kappa(pairs):
    n = len(pairs)
    if not n:
        return float("nan")
    po = sum(a == b for a, b in pairs) / n
    cats = {"yes", "no"}
    pe = sum((sum(a == c for a, _ in pairs) / n) * (sum(b == c for _, b in pairs) / n) for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def compare():
    mine = {r["id"]: r for r in csv.DictReader(open(HERE / "features.csv", encoding="utf-8"))}
    theirs = [json.loads(l) for l in OUT.read_text().splitlines() if l.strip()]
    print(f"照合する資料 {len(theirs)} 件")
    for f in ELEMENTS:
        pairs, unclear, dis = [], 0, []
        for o in theirs:
            a, b = norm_mine(mine[o["id"]][f]), o[f].strip().lower()
            if "unclear" in (a, b):
                unclear += 1
                continue
            pairs.append((a, b))
            if a != b:
                dis.append(f"{o['id']}(著者 {a}・codex {b})")
        agree = sum(a == b for a, b in pairs)
        print(f"  {f:16s} 一致 {agree}/{len(pairs)}  カッパ {kappa(pairs):.2f}  どちらかが判定できず {unclear}"
              + (f"\n      食い違い: {', '.join(dis)}" if dis else ""))


if __name__ == "__main__":
    {"run": run, "compare": compare}[sys.argv[1]]()
