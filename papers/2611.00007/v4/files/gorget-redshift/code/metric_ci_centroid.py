"""metric_ci.py（実測の読み取りの不確かさによる指標の幅と、線 1.024 以下になる割合）を、実測の山を重心に読み直した値で走らせる。
引数 cen: 実測を全部重心（read_fig4_centroid.py）。mix: 半値が 700nm で切れた部位だけ最高点のまま。"""
import sys, io, contextlib, runpy
import residual_map
with contextlib.redirect_stdout(io.StringIO()):
    import read_fig4_centroid as C
mode = sys.argv[1]
for k, v in C.res.items():
    if mode == 'cen' or not v[3]: residual_map.EMP[k] = v[1]
print('実測の値:', {f'{a}/{b}': round(x) for (a, b), x in residual_map.EMP.items()})
runpy.run_path('metric_ci.py', run_name='__main__')
