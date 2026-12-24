"""A2: W₂ の二窓 + d の二窓 + d′（x+1 の Type I の下り、D₂）の A の証人の要求。
d′ が A を受けるのは道の最初の上り（x → x+1）からで、証人は x−1。芯の中（s′ 以後）に証人が無ければ、前置きへの要求 (1, S)。
引数: W′ の形 道（無ければ 12 個全部）。"""
import sys, time
import ladder_ilp
from ladder_ilp import solve
from a2_ilp2 import analyse_core, kw, PATH_UNITS, SP
from a2_ilp3 import dwin
from a2_anneal import WVS, PATHS, core

def dprime_req(wv, path):
    C = core(wv, path, 0); h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    dp = SP + len(wv) + 2                      # d′ の時刻（x+1、道の最初の '-'）
    assert hs[dp] == 1 and C[dp] == '-', (hs[dp], C[dp])
    r = next(t for t in range(dp + 1, len(hs)) if hs[t] == 1); rr = r - 1   # 戻りの上り（x → x+1）の時刻
    j = 1                                      # 証人の高さ x − 1 = L₁
    inner = any(hs[s] == -1 and sum(hs[t] + j for t in range(s, rr)) == -1 for s in range(SP, rr))
    S = 1 + sum(hs[t] + j for t in range(SP, rr))
    return None if inner else (j, S)

if __name__ == '__main__':
    todo = [(w, p) for w in WVS for p in PATHS]
    if len(sys.argv) > 2: todo = [(w, p) for w, p in todo if ''.join(w) == sys.argv[1] and ''.join(p) == sys.argv[2]]
    for wv, path in todo:
        q2, q3, wd = analyse_core(wv, path); qb, qa = dwin(wv, path); qd = dprime_req(wv, path)
        t0 = time.time()
        reqs = [q2, q3, qb, qa] + ([qd] if qd else [])
        v = solve(reqs, before=((2, ('B', 0)), (3, ('B', 0))), **kw)[0]
        k = len(wd); pu = PATH_UNITS[''.join(path)]
        print('W′', ''.join(wv), '道', ''.join(path), 'd′ の要求', qd, 'ILP', v, '全部A', v + k + pu, '要る 13', '打ち切り', len(ladder_ilp.STOPS), f'{time.time()-t0:.0f}s', flush=True)
