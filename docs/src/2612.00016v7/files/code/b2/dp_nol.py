"""定理 5.2 の閉包で、(B_2) を x+1 ∉ S、さらに x−1 ∉ S のときだけに弱めても足りるか。b3/dp_nomid.py と同じ状態。"""
from collections import deque
def closure(nm, nol2, nol3=0, nol4=0, b=(8, 8, 6, 6), c3=14, t013=14, t014=12, s=3):
    start = (0, (0,) * 9); best = {start: 0}; q = deque([start])
    while q:
        m, d = q.popleft()
        for a in (0, 1):
            z = 0
            if a:
                z = max(z, d[4] + s)
                if m & 3 == 1: z = max(z, d[5] + b[0])
                if m & 2 and not (nm and m & 1) and not (nol2 and m & 4): z = max(z, d[6] + b[1])
                if m & 4 and not (nm and m & 3) and not (nol3 and m & 8): z = max(z, d[7] + b[2])
                if m & 8 and not (nm and m & 7): z = max(z, d[8] + b[3])
                if m & 3 == 3: z = max(z, d[6] + c3)
                if m & 6 == 6: z = max(z, d[7] + t013)
                if m & 12 == 12: z = max(z, d[8] + t014)
            v = best[m, d] + z - 2 * a
            if v < 0: return None, len(best)
            key = ((2 * m + a) % 16, (0,) + tuple(x - z for x in d[:8]))
            if key not in best or v < best[key]: best[key] = v; q.append(key)
    return min(best.values()), len(best)
for t in [(1,0),(1,1),(1,1,1)]: print("nomid, x-1 not in S (B2,B3):", t, closure(*t))
