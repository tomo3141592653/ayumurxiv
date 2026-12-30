"""TrpC と TrpD の対で 75–85 MHz の強さを比べる。使い方: compare.py <FAD数> <Trp数> <磁場 z|x|y|xyz> [nat]
TrpD は D テンソルと Trp の超微細テンソルの向きの両方を替える（Wong 2021 SI 表 S2・S3）。
# no-test"""
import sys, json
from core import *; import pt2
a, b, fl = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; lab = 'nat' not in sys.argv
R = rotation_CtoD()[0][1]; A = nuclei('fad', a, lab)
TC, TD = nuclei('trp', b, lab), nuclei('trp', b, lab, rot=R)
for f in fl:
    B = field(dict(x=(1, 0, 0), y=(0, 1, 0), z=(0, 0, 1))[f]); r = {}
    for name, T, D in (('C', TC, DC), ('D', TD, DD)) + ((('C核+D_D', TC, DD),) if lab and a * b < 10 else ()):
        fq, it, N, e1 = spectrum(A, T, D, B, eq1=True); s = band(fq, it, N); w = band(fq, e1, N); r[name] = (s, w)
        cum = [band(fq, it, N, lo, 400) for lo in (65, 70, 75, 80, 85, 90, 95, 100)]
        ex = ''
        if lab:
            q, _ = pt2.Q(A, T, B); ex = f'PT {pt2.strength(q, D):.4e}'
        print(json.dumps(dict(fad=a, trp=b, B=f, lab=lab, pair=name, N=N, S=float(s), eq1=float(w), nuA=span(A, B), nuB=span(T, B), above=[float(f'{c:.4g}') for c in cum])), ex, flush=True)
    print(f'  比 C/D 強さ {r["C"][0]/r["D"][0]:.3f} 式1 {r["C"][1]/r["D"][1]:.3f}', flush=True)
