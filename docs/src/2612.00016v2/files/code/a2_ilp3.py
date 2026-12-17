"""A2 を閉じる計算: W₂ の二窓（等号）+ d の B 窓 (0, −3)・A 窓 (2, −14)（どちらも d より前の証人、和は芯から）で ILP。
W′ の下り k 本が全部 A なら合計 ≥ ILP + k + 余分な道の下り、1 本でも払われなければ ≥ ILP(W₂ だけ) + k + 3。要るのは 13。"""
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS
from a2_anneal import WVS, PATHS, core

def dwin(wv, path):
    C = core(wv, path, 0); h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    d, sp = 2, 9
    assert hs[d] == 0 and C[d] == '-' and C[d + 1] == '+' and hs[sp] == -1
    tau0 = next(i for i in range(len(hs)) if hs[i] == 1 and hs[i + 1] == 2)
    B = -1 + sum(hs[i] for i in range(tau0, sp))          # Σ_{[σ, s′)} (u − x)
    A = -1 + sum(hs[i] + 2 for i in range(d + 1, sp))     # Σ_{[w_d, s′)} (u − (x−2))
    return (0, -B), (2, -A)

if __name__ == '__main__':
    worst = None
    for wv in WVS:
        for path in PATHS:
            q2, q3, wd = analyse_core(wv, path)
            qb, qa = dwin(wv, path)
            v4 = solve([q2, q3, qb, qa], before=((2, ('B', 0)), (3, ('B', 0))), **kw)[0]
            v2 = solve([q2, q3], **kw)[0]
            k = len(wd); pu = PATH_UNITS[''.join(path)]
            allA = v4 + k + pu; oneU = v2 + k + 3 + pu
            tot = min(allA, oneU)
            print('W′', ''.join(wv), '道', ''.join(path), 'W₂', q2, q3, 'd の窓', qb, qa, 'ILP4', v4, 'ILP2', v2, 'k', k, '全部A', allA, '一つ払わず', oneU, '最小', tot, '要る 13', flush=True)
            worst = tot if worst is None else min(worst, tot)
    print('全体の最小', worst)
