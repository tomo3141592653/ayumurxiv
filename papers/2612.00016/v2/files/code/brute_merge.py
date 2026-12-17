"""brute_game の分割出力をまとめる: R と DIP は最大、N は和。DIP を R と比べ直して出す。
python brute_merge.py out_0.txt out_1.txt …"""
import sys
best, N, E = {}, {}, {}
for f in sys.argv[1:]:
    for line in open(f):
        w = line.split()
        if w[0] == "R":
            x, h = int(w[1]), int(w[2]); best[x] = max(best.get(x, -1000), h)
        elif w[0] == "N":
            k = (int(w[1]), int(w[2])); N[k] = N.get(k, 0) + int(w[3])
        elif w[0] == "DIP":
            x, e = int(w[1]), int(w[2]); E[x] = max(E.get(x, -1), e)
bad = 0
for x in sorted(best):
    print("R", x, best[x])
for (h, t) in sorted(N):
    print("N", h, t, N[(h, t)])
for x in sorted(E):
    lim = 0 if x < 0 else best[x]
    ok = E[x] <= lim
    bad |= not ok
    print("DIP", x, E[x], "ok" if ok else "破れ")
sys.exit(1 if bad else 0)
