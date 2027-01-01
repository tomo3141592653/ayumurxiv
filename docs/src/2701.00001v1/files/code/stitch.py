"""Stitch narrow Wang-Landau windows onto an anchored full run.
ln p(n) = ln p(n0) [mean of anchored base runs] + sum of per-step increments,
each increment averaged over the windows covering it (TRIM bins dropped at window edges).
usage: python3 stitch.py knot "<base glob>" "<window glob>" [n0]"""
import glob, sys, statistics as st
import ratio as R
TRIM = 10
def load(f):
    d = {}
    for l in open(f):
        if l.startswith('#'): continue
        a = l.split(); d[int(a[0])] = float(a[3])
    return d
def stitch_windows(knot, win_glob):
    """Windows only: anchor at the minimal length (the lowest window's lower edge is the true
    boundary, so it is not trimmed there), then add averaged per-step increments."""
    n0, P = R.ANCHOR[knot]
    inc = {}
    for f in sorted(glob.glob(win_glob)):
        d = load(f); ns = sorted(d)
        lo_cut = ns[0] if ns[0] == n0 else ns[0] + 2*TRIM
        for n in ns:
            if lo_cut <= n and n + 2 <= ns[-1] - 2*TRIM and n + 2 in d:
                inc.setdefault(n, []).append(d[n+2] - d[n])
    import math
    out = {n0: math.log(P)}; n = n0
    while n in inc:
        out[n+2] = out[n] + st.mean(inc[n]); n += 2
    return out
def stitch(knot, base_glob, win_glob, n0=1400):
    base = [R.lnp(f, knot) for f in sorted(glob.glob(base_glob))]
    inc = {}
    for f in sorted(glob.glob(win_glob)):
        d = load(f); ns = sorted(d)
        for n in ns:
            if ns[0] + 2*TRIM <= n and n + 2 <= ns[-1] - 2*TRIM and n + 2 in d:
                inc.setdefault(n, []).append(d[n+2] - d[n])
    out = {n: v for n, v in zip([n0], [st.mean(b[n0] for b in base)])}
    n = n0
    while n in inc:
        out[n+2] = out[n] + st.mean(inc[n]); n += 2
    for m in sorted(base[0]):
        if m < n0: out[m] = st.mean(b[m] for b in base)
    return out
if __name__ == '__main__':
    k, bg, wg = sys.argv[1:4]
    n0 = int(sys.argv[4]) if len(sys.argv) > 4 else 1400
    o = stitch(k, bg, wg, n0)
    print('stitched up to', max(o))
