"""A2 の芯で、d と d′ の間の帯（x−5..x+1）の下りごとに、A の印の証人が芯の中（d 以後）に立つか、前置きへの要求 (j, S)（基準 s′）が要るか。
B は付かない（その高さ + 2 への最初の上りは τ₀+1 までに済んでいる）。"""
from a2_anneal import core, WVS, PATHS
from a2_ilp2 import SP
def core_downs(wv, path):
    C = core(wv, path, 0); h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    d = 2; dp = SP + len(wv) + 2
    out = []
    for e in range(d + 1, dp):
        if C[e] != '-' or not (-5 <= hs[e] <= 1): continue
        y = hs[e]; r = next(t for t in range(e + 1, len(hs)) if hs[t] == y); rr = r - 1
        j = 2 - y; wl = y - 2
        inner = any(hs[s] == wl and sum(hs[t] - wl for t in range(s, rr)) == -1 for s in range(d, rr))
        S = 1 + sum(hs[t] + j for t in range(SP, rr))
        out.append((e, y, None if inner else (j, S)))
    return out
if __name__ == '__main__':
    for wv in WVS:
        for p in PATHS:
            print(''.join(wv), ''.join(p), core_downs(wv, p))
