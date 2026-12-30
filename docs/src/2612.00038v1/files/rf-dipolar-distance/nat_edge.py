"""同位体を替えない対で、幅のすぐ上の帯（端+Δ 〜 端+Δ+10）の強さを PT で。替えた対の同じ取り方と比べる。
使い方: nat_edge.py <FAD> <Trp> <nat|lab> <Δ...>; # no-test"""
import sys, time
from core import *; import pt2
a, b, lab = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == 'lab'; R = rotation_CtoD()[0][1]; B = field()
for d in map(float, sys.argv[4:]):
    o = []
    for nm, rot, D in (('C', None, DC), ('D', R, DD)):
        A, T = nuclei('fad', a, lab), nuclei('trp', b, lab, rot=rot); sA, sB = span(A, B), span(T, B); e = max(sA, sB); t = time.time()
        q, i = pt2.Q(A, T, B, e + d, e + d + 10); s = pt2.strength(q, D); x = float('nan')
        if i['dim'] <= 1200: x = band(*spectrum(A, T, D, B), e + d, e + d + 10)
        o.append((s, x)); print(f'{sys.argv[3]} FAD{a}·Trp{b} N={i["dim"]} {nm} 幅 {sA:.1f}/{sB:.1f} 帯 {e+d:.1f}–{e+d+10:.1f} PT {s:.3e} exact {x:.3e} quads {i["quads"]:.2e} {time.time()-t:.0f}s', flush=True)
    print(f'   C/D PT {o[0][0]/o[1][0]:.2f} exact {o[0][1]/o[1][1]:.2f}', flush=True)
