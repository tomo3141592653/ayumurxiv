"""§5 の帰着の強化（平田さん経由の ChatGPT の案、2026-12-22）の検証。
P_x = 「高さ x−1 以下の f の和」の保証値。重ならない区間の詰め込みの漸化式を、状態（直近4高さの所属 m、P の差 d）の閉包で全部たどる。
best = その状態に来るときの P − 2·(送り手の数) の最小。全部 ≥ 0 なら Σf ≥ 2|S|。
# no-test: 探索用
"""
import sys
from collections import deque
def closure(c3=14, t013=14, t014=12, b=(8, 8, 6, 6), s=3):
    start = (0, (0,) * 9); best = {start: 0}; q = deque([start])
    while q:
        m, d = q.popleft()
        for a in (0, 1):
            z = 0
            if a:
                z = max(z, d[4] + s)
                if m & 3 == 1: z = max(z, d[5] + b[0])
                if m & 2: z = max(z, d[6] + b[1])
                if m & 4: z = max(z, d[7] + b[2])
                if m & 8: z = max(z, d[8] + b[3])
                if m & 3 == 3: z = max(z, d[6] + c3)
                if m & 6 == 6: z = max(z, d[7] + t013)
                if m & 12 == 12: z = max(z, d[8] + t014)
            v = best[m, d] + z - 2 * a
            if v < 0: return None, len(best)
            key = ((2 * m + a) % 16, (0,) + tuple(x - z for x in d[:8]))
            if key not in best or v < best[key]:
                best[key] = v; q.append(key)
    return min(best.values()), len(best)
if __name__ == "__main__":
    print("提案の値:", closure())
    for name, kw in [("c3=13", dict(c3=13)), ("t013=13", dict(t013=13)), ("t014=11", dict(t014=11)),
                     ("b1=7", dict(b=(7, 8, 6, 6))), ("b2=7", dict(b=(8, 7, 6, 6))), ("b3=5", dict(b=(8, 8, 5, 6))), ("b4=5", dict(b=(8, 8, 6, 5))), ("s=2", dict(s=2))]:
        print(name, closure(**kw))
