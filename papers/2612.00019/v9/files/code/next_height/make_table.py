"""classify_hub.py の出力（TAB 行）から、積の核でない類の表（markdown）を作る。usage: python make_table.py h7_150.out"""
import sys, re
from collections import defaultdict
rows = defaultdict(lambda: {"hub": [], "nohub": []})
for line in open(sys.argv[1]):
    if not line.startswith("TAB"): continue
    _, h2, kind, c, cnt, *rest = line.split(None, 5)
    if kind == "product": continue
    info = rest[0].strip() if rest else ""
    if kind == "hub":
        m = re.search(r"\|h\|=\[(.*?)\] x\^2=\[(.*?)\] rho\^2=(\S+)", info); g = re.search(r"g=(\d+)", info).group(1)
        hh = [int(z) for z in m.group(1).split(",")]; xx = [int(z) for z in m.group(2).split(",")]
        tag = f"g={g}, h²の和={sum(z*z for z in hh)}, x²≠1: {[z for z in xx if z != 1] or '無し'}, ρ²={m.group(3)}"
    else:
        tag = info.replace("classes=", "類 ")
    rows[int(h2)][kind].append(f"{tag} — {c} 類, 格子 {cnt}")
print("| H² | ハブあり（全部が関係） | ハブなし |"); print("|---|---|---|")
for h2 in sorted(rows):
    print(f"| {h2} | {'<br>'.join(rows[h2]['hub']) or '—'} | {'<br>'.join(rows[h2]['nohub']) or '—'} |")
