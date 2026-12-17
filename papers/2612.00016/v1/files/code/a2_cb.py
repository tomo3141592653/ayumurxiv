"""(C) Case B（s₂ < T₁ = d′）を (B₁) A2 の芯で: W₂ の証人 s₂（高さ x）が前置きにあるとき、要求
Σ_{[s₂, s′)} (u − x) = −S₀、S₀ = 1 + Σ_{[s′, d′)} (u − x) + R（R = Σ_{[d′, d₂+1)} (u − x) ≥ CBR、大きい方は共有ずらし）。
芯の中（d 以後 s′ より前）の x の時刻に s₂ が立ちうるかも見る。合計 = ILP（区切り d、x+1..x−5 を数える）+ W′ の下り k。要るのは 16。"""
import os, time
import ladder_ilp
from ladder_ilp import solve
from a2_ilp2 import kw, SP
from a2_ilp3 import dwin
from a2_anneal import core, WVS, PATHS
CBR = int(os.environ.get('CBR', '4'))
for wv in WVS:
    path = PATHS[0]
    C = core(wv, path, 0); h = -2; hs = [h]
    for ch in C: h += 1 if ch == '+' else -1; hs.append(h)
    dp = SP + len(wv) + 2
    assert hs[dp] == 1
    sW = sum(hs[t] for t in range(SP, dp))            # Σ_{[s′, d′)} (u − x)
    S0 = 1 + sW + CBR
    inner = [t for t in range(2, SP) if hs[t] == 0 and sum(hs[q] for q in range(t, dp)) + CBR <= -1]
    k = sum(1 for t in range(SP, SP + len(wv)) if C[t] == '-')
    qb, qa = dwin(wv, path)
    t0 = time.time()
    v = solve([(0, S0, 'sh', 1, 0), qb, qa], before=((1, ('B', 0)), (2, ('B', 0))), **kw)[0]
    v0 = solve([qb, qa], before=((0, ('B', 0)), (1, ('B', 0))), **kw)[0]
    print('W′', ''.join(wv), 'Σ_[s′,d′)', sW, 'S₀', S0, '芯の中の s₂ 候補', inner, 'ILP（s₂ 前置き）', v, '+k', k, '=', None if v is None else v + k,
          '／要求なし', v0 + k, '要る 16', '打ち切り', len(ladder_ilp.STOPS), f'{time.time()-t0:.0f}s', flush=True)
