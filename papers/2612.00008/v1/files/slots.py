"""問い 1'' の集計: 値を持つ枠ごとに、埋めている版の数・値の種類・起点の版にあったか・どの出典の書き方の版で値が変わったかを出す。

写しなら値ごと残る（種類は 1 のまま）、語り手が型の枠を自分で埋めるなら値が揺れる（種類が増える）。
起点の版（attribution=origin）が無い話（象）では、最初にその枠を埋めた版を起点とみなして印を付ける。
@own の細部も数える（値の揺れを見る集計なので、誰の説明かは問わない）。断片だけの版（text=fragment）も入れる（plan.md 規則 9）。

  python3 slots.py versions.csv frog
"""
import csv
import sys
from collections import defaultdict


def main():
    path, story = sys.argv[1], sys.argv[2]
    rows = [r for r in csv.DictReader(open(path)) if r["story"] == story and r["text"] in ("full", "probed", "fragment")]
    rows.sort(key=lambda r: int(r["year"][:4]))
    origin_slots = {d.split("=")[0].removesuffix("@own") for r in rows if r["attribution"] == "origin" for d in r["details"].split(";") if d}
    slots = defaultdict(list)
    for r in rows:
        for d in filter(None, r["details"].split(";")):
            d = d.removesuffix("@own")
            code, _, val = d.partition("=")
            slots[code].append((int(r["year"][:4]), r["vid"], r["attribution"], val))
    print(f"{'枠':18s} {'版':>3s} {'値つき':>5s} {'値の種類':>6s} 起点  値（初出の年と版の出典の書き方）")
    for code, xs in sorted(slots.items(), key=lambda kv: -len(kv[1])):
        vals = [x for x in xs if x[3]]
        if not vals:
            continue
        first = {}
        for y, vid, attr, v in vals:
            first.setdefault(v, (y, vid, attr))
        org = "あり" if code in origin_slots else "なし"
        desc = "; ".join(f"{v}({y} {vid} {a})" for v, (y, vid, a) in first.items())
        print(f"{code:18s} {len(xs):3d} {len(vals):5d} {len(first):6d}  {org}  {desc}")


if __name__ == "__main__":
    main()
