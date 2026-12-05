"""規則 20: 置き換えの向き（強い方へ・弱い方へ）。

  python3 intensity_pairs.py pairs  STORY   → 判定に渡す（枠の意味, 元の値, 替わった値）の組を JSON で出す（話の名前・版は出さない）
  python3 intensity_pairs.py tally  STORY judgments.json → 版ごとに当てはめて、言い直し・写し別に数える

元の版が値を持つ枠で、元のどの値とも違う値を書いた版だけを数える。元が二つある話（猿）は、
替わった値が元の値のどちらに対しても同じ向き（どちらより強い・どちらより弱い）のときだけ強い・弱いとし、
食い違えば「混ざる」とする。
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOUNDERS = {"frog": ["F1895"], "monkey": ["M1994Ham", "M1999Gar"], "elephant": ["E1924", "E1932"]}
SLOTS = {
    "frog": {"F_control": "the water temperature in which the animal jumps out at once (the control condition)"},
    "monkey": {
        "M_punish": "the punishment applied when one animal tries to get the reward",
        "M_reaction": "what the other animals do to the one who tries",
        "M_apparatus": "the thing the animals must climb to reach the reward",
        "M_number": "the number of animals",
        "M_enclosure": "the place where the animals are kept",
        "M_reward": "the reward",
    },
    "elephant": {
        "E_anchor": "what the animal is tied to",
        "E_tie": "what the animal is tied with",
        "E_duration": "how long the animal has been kept this way",
    },
}


def details(r):
    out = {}
    for d in filter(None, r["details"].split(";")):
        d = d.removesuffix("@own")
        code, _, val = d.partition("=")
        if code == "F_warm_jump":
            code, val = "F_control", "warm water"
        elif code == "F_boil_jump" and val:
            code, val = "F_control", val + " water"
        if val:
            out.setdefault(code, val)
    return out


def load(story):
    rows = [r for r in csv.DictReader(open(HERE / "versions.csv", encoding="utf-8")) if r["story"] == story]
    fvals = defaultdict(set)
    for r in rows:
        if r["vid"] in FOUNDERS[story]:
            for k, v in details(r).items():
                fvals[k].add(v)
    items = []
    for r in rows:
        if r["vid"] in FOUNDERS[story]:
            continue
        for k, v in details(r).items():
            if k in SLOTS[story] and k in fvals and v not in fvals[k]:
                items.append((r["vid"], "copy" if r["surface_match"] else "retell", r["text"], k, v))
    return fvals, items


def main():
    mode, story = sys.argv[1], sys.argv[2]
    fvals, items = load(story)
    if mode == "pairs":
        pairs = sorted({(k, f, v) for _, _, _, k, v in items for f in fvals[k]})
        print(json.dumps([{"id": i, "slot": SLOTS[story][k], "original": f, "new": v} for i, (k, f, v) in enumerate(pairs)],
                         ensure_ascii=False, indent=1))
        json.dump([[k, f, v] for k, f, v in pairs], open(HERE / f"intensity_pairs_{story}.json", "w"))
        return
    pairs = json.load(open(HERE / f"intensity_pairs_{story}.json"))
    judg = {j["id"]: j["judgment"] for j in json.load(open(sys.argv[3]))}
    lab = {(k, f, v): judg[i] for i, (k, f, v) in enumerate(pairs)}
    tab = defaultdict(Counter)
    rows = []
    for vid, kind, text, k, v in items:
        js = {lab[(k, f, v)] for f in fvals[k]}
        res = js.pop() if len(js) == 1 else "mixed"
        tab[kind][res] += 1
        rows.append(f"{vid}\t{kind}\t{text}\t{k}\t{v}\t{res}")
    print("\n".join(rows))
    for kind in ("retell", "copy"):
        print(kind, dict(tab[kind]))


if __name__ == "__main__":
    main()
