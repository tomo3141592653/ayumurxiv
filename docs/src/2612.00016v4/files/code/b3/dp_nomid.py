"""定理 5.2 の状態の閉包を、(B_3) を「x+1, x+2 ∉ S のときだけ」に弱めてやり直す。(B_2)・(B_4) も同じ弱め方で試す。
dp_reduction/dp_closure.py の写しに条件を足しただけ。"""
from collections import deque
def closure(nm2, nm3, nm4, b=(8, 8, 6, 6), c3=14, t013=14, t014=12, s=3):
    start = (0, (0,) * 9); best = {start: 0}; q = deque([start])
    while q:
        m, d = q.popleft()
        for a in (0, 1):
            z = 0
            if a:
                z = max(z, d[4] + s)
                if m & 3 == 1: z = max(z, d[5] + b[0])
                if m & 2 and not (nm2 and m & 1): z = max(z, d[6] + b[1])
                if m & 4 and not (nm3 and m & 3): z = max(z, d[7] + b[2])
                if m & 8 and not (nm4 and m & 7): z = max(z, d[8] + b[3])
                if m & 3 == 3: z = max(z, d[6] + c3)
                if m & 6 == 6: z = max(z, d[7] + t013)
                if m & 12 == 12: z = max(z, d[8] + t014)
            v = best[m, d] + z - 2 * a
            if v < 0: return None, len(best)
            key = ((2 * m + a) % 16, (0,) + tuple(x - z for x in d[:8]))
            if key not in best or v < best[key]: best[key] = v; q.append(key)
    return min(best.values()), len(best)
for t in [(0,0,0),(0,1,0),(1,1,0),(0,1,1),(1,1,1)]: print("nomid(B2,B3,B4)=", t, closure(*t))
