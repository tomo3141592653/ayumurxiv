"""標識の抜け: FAD5·Trp4 の PT で、核を1つだけ天然に戻したときの強さ（標識ずみの値との比）。基準帯 35–45 MHz の強さとの比も exact(3,3) で。
# no-test"""
from core import *; import pt2
R = rotation_CtoD()[0][1]; B = field(); q0 = {}
for nm, rot, D in (('C', None, DC), ('D', R, DD)):
    base = pt2.strength(pt2.Q(nuclei('fad', 4), nuclei('trp', 4, rot=rot), B)[0], D); print(nm, 'FAD4·Trp4 全標識 PT %.4e' % base, flush=True)
    for w in ('fad', 'trp'):
        for n in order(w)[:4]:
            A = nuclei('fad', 4, unlabelled=(n,) if w == 'fad' else ()); T = nuclei('trp', 4, rot=rot, unlabelled=(n,) if w == 'trp' else ())
            if max(span(A, B), span(T, B)) > 74: print(nm, w, n, '幅が帯に入る', span(A, B), span(T, B)); continue
            print(nm, w, n, '比 %.3f' % (pt2.strength(pt2.Q(A, T, B)[0], D) / base), flush=True)
    fq, it, N = spectrum(nuclei('fad', 3), nuclei('trp', 3, rot=rot), D, B); print(nm, '基準帯', [(lo, float('%.4g' % band(fq, it, N, lo, lo + 10))) for lo in (5, 15, 25, 35, 45, 55, 65, 75)], flush=True)
