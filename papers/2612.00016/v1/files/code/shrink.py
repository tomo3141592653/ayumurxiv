"""相棒も2回払う語を、失敗を保ったまま1文字ずつ・前後を削って短くする。  python3 shrink.py 語 first|last"""
import sys
from partner_lib import check
w, bp = sys.argv[1], sys.argv[2]
bad = lambda x: check(x, bp)["相棒も2回"] > 0
assert bad(w)
changed = True
while changed:
    changed = False
    for i in range(len(w)):
        x = w[:i] + w[i + 1:]
        if bad(x): w = x; changed = True; break
    for a in range(1, 4):
        if not changed and bad(w[a:]): w = w[a:]; changed = True
        if not changed and bad(w[:-a]): w = w[:-a]; changed = True
print(len(w), w)
