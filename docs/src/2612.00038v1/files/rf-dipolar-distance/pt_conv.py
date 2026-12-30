"""PT の Q 行列を核の組ごとに出し、TrpC・TrpD の強さ、向きの平均、向きによる幅を出す。
使い方: pt_conv.py "3,3 4,3 5,3 ..." ; 出力 pt_conv.jsonl に足す
# no-test"""
import sys, json, time
from core import *; import pt2
R = rotation_CtoD()[0][1]; rng = np.random.default_rng(1); ns = rng.normal(size=(4000, 3))
D0 = np.array([point_dipole(1.76, n).reshape(9) for n in ns])
for s in sys.argv[1].split():
    a, b = map(int, s.split(',')); t = time.time(); A = nuclei('fad', a)
    for pr, rot, D in (('C', None, DC), ('D', R, DD)):
        q, info = pt2.Q(A, nuclei('trp', b, rot=rot), field())
        v = np.einsum('ki,ij,kj->k', D0, q, D0)
        rec = dict(fad=a, trp=b, pair=pr, S=float(pt2.strength(q, D)), iso176=float(v.mean()), smin=float(v.min()), smax=float(v.max()), **{k: float(x) for k, x in info.items()}, sec=round(time.time() - t, 1))
        rec['orient_factor'] = rec['S'] / (rec['iso176'] * (np.linalg.eigvalsh(D)[0] / (-KAPPA / 1.76**3))**2)
        print(json.dumps(rec), flush=True); open('pt_conv.jsonl', 'a').write(json.dumps(rec) + '\n')
        np.save(f'Q_f{a}t{b}{pr}.npy', q)
