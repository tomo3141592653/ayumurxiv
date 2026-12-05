"""出典の書き方ごとに、版の値が元の版の値のままか（問い 1' と 1'' をつなぐ集計）。

版ごとに、値を書いた枠のうち、値が元の版のどれかの値と同じ（clusters.json でまとめた後）枠の割合を出し、
出典の書き方（same_author・named・generic・first_person・none・unseen）ごとに平均する。
元の版にその枠が無い場合は数えない（元に無い枠を埋めるのは問い 1' の新しさの側）。

  python3 keep_by_attr.py versions.csv monkey M1994Ham M1999Gar
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path


def main():
    path, story, founders = sys.argv[1], sys.argv[2], set(sys.argv[3:])
    cl = json.loads((Path(__file__).parent / "clusters.json").read_text()).get(story, {})

    def pairs(details):
        for d in filter(None, details.split(";")):
            code, _, val = d.removesuffix("@own").partition("=")
            if val:
                yield code, cl.get(code, {}).get(val, val)

    rows = [r for r in csv.DictReader(open(path)) if r["story"] == story]
    known = defaultdict(set)
    for r in rows:
        if r["vid"] in founders:
            for c, v in pairs(r["details"]):
                known[c].add(v)
    by = defaultdict(list)
    for r in rows:
        if r["vid"] in founders:
            continue
        ps = [(c, v) for c, v in pairs(r["details"]) if c in known]
        if not ps:
            continue
        keep = sum(v in known[c] for c, v in ps) / len(ps)
        kind = "写し" if r["surface_match"] else "言い直し"
        by[(r["attribution"], kind)].append((keep, r["vid"], len(ps)))
    print(f"{'出典の書き方':14s} {'辺':6s} {'版':>3s} {'元の値のままの割合(平均)':>10s}  版（割合・枠の数）")
    for (a, k), xs in sorted(by.items()):
        m = sum(x[0] for x in xs) / len(xs)
        print(f"{a:14s} {k:6s} {len(xs):3d} {m:10.2f}  " + " ".join(f"{v}({x:.2f},{n})" for x, v, n in sorted(xs, reverse=True)))


if __name__ == "__main__":
    main()
