"""収集から集計までの件数の流れ（417 → 374 の内訳を含む）を results_flow.md に書く。
  python3 flow.py"""
import json, re, collections
CORR = json.load(open("date_corrections.json")); EXCL = {k for k, v in CORR.items() if v.get("exclude")}
SETS = [("A", "harvest2.jsonl", "tmp/harvest2_tight.json", "tmp/dates.json", "coderA_items.json", ["coderA_agy2_out.json"], "1760–1859, symmetric phrases (sand 6, bush 4)"),
        ("B", "harvest3.jsonl", "tmp/harvest3_tight.json", "tmp/dates3.json", "coderB_items.json", ["coderB_agy_out.json"], "1770–1899, description/hearsay phrases (sand-leaning)"),
        ("C", "harvest2b.jsonl", "tmp/harvest2b_tight.json", "tmp/dates2b.json", "coderC_items.json", ["coderC1_agy_out.json", "coderC2_agy_out.json"], "1860–1899, symmetric phrases")]
def serial(i, d):
    return i.startswith("sim_") or bool(d.get("volume")) or "magazine" in (d.get("title") or "").lower() or "journal" in (d.get("title") or "").lower()
L = ["# 収集から集計までの流れ", "", "| set | query design | snippets returned | identifiers with ostrich + head phrase in snippet | of which serial / periodical | book-length, date = year, coded | coded passages |", "|---|---|---|---|---|---|---|"]
seen = {}; tot_items = 0; outs_all = []
for name, raw, tight, dates, items, outs, desc in SETS:
    nraw = sum(1 for _ in open(raw))
    T = json.load(open(tight)); D = json.load(open(dates))
    ns = sum(1 for i in T if serial(i, D.get(i, {})))
    it = {x["id"]: x for x in json.load(open(items))}
    L.append(f"| {name} | {desc} | {nraw} | {len(T)} | {ns} | {len(it)} | {len(it)} |")
    tot_items += len(it)
    for o in outs:
        for r in json.load(open(o)):
            x = it[r["id"]]
            key = re.sub(r"[^a-z]", "", re.sub(r"\[|\]", "", x["snippet"]).lower())[20:70]
            outs_all.append((key, x, r))
dup = 0; kept = []; nex = 0
for key, x, r in outs_all:
    if x["_ident"] in EXCL: nex += 1; continue
    if key in seen: dup += 1; continue
    seen[key] = 1; kept.append((x, r))
c = collections.Counter(r["place"] for _, r in kept)
k = collections.Counter(r["kind"] for _, r in kept)
L += ["", f"- coded passages, all sets: {tot_items}", f"- excluded after checking the title-page year (misdated, out of range or serial; date_corrections.json): {nex}",
      f"- removed as the same passage (characters 20–70 of the snippet identical, e.g. several scans of one book, reprints): {dup}",
      f"- after deduplication: {len(kept)}",
      f"- place: " + ", ".join(f"{a} {b}" for a, b in c.most_common()),
      f"- kind: " + ", ".join(f"{a} {b}" for a, b in k.most_common()),
      f"- used for sand share (sand + bush + mixed): {c['sand'] + c['bush'] + c['mixed']}",
      "", "Book-length = not a serial (IA sim_ items, items with a volume number, titles with magazine/journal) and IA date equal to the year; the remaining identifiers between the two columns are serials, undatable items, items outside the set's years, and titles already coded in an earlier set."]
open("results_flow.md", "w").write("\n".join(L)); print("\n".join(L))
