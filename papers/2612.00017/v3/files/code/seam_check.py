"""継ぎ目の照合: 根から独立に作った2つの控え（ptree の .ckpt と ptree2 の .ckpt2）の頂点の集合が同じかを、整数に直して整列して比べる。
使い方: uv run --no-project --with gmpy2 python seam_check.py A.ckpt B.ckpt2"""
import hashlib
import sys
from verify_tail import read_ckpt

res = []
for fn in sys.argv[1:3]:
    b, L, total, vs = read_ckpt(fn)
    s = sorted(int(v) for v in vs)
    h = hashlib.sha256('\n'.join(map(str, s)).encode()).hexdigest()
    res.append((b, L, total, len(s), s, h))
    print(f'{fn}: base {b} level {L} cumulative {total} vertices {len(s)} sha256 {h[:16]}')
a, c = res
print('same set' if a[4] == c[4] and a[:4] == c[:4] else 'DIFFERENT')
