"""SC の7交点の同じ n の差 ln(p_71/p_k) を n=400..2200 で a + b/√n に当てはめ、n→∞ の a を球の鎖（Cantarella 2026 付属、n≥2^20）と比べる。
使い方: uv run --no-project --with numpy python ext7.py [seeds...]"""
import sys, glob, math, statistics as st, numpy as np
import stitch as S
K = ['7_1','7_2','7_3','7_4','7_5','7_6','7_7']
BEAD = {'7_2':-0.632,'7_3':-0.346,'7_4':+0.441,'7_5':-0.488,'7_6':-0.552,'7_7':+0.446}  # cant7.py, n>=2^20
seeds = sys.argv[1:] or ['61','62','63','64']
F = {k:[S.stitch_windows(k,'runs/u_%s_*_s%s.lng'%(k,s)) for s in seeds if len(glob.glob('runs/u_%s_*_s%s.lng'%(k,s)))>=7] for k in K}
print({k:len(v) for k,v in F.items()})
NS = list(range(int(__import__('os').environ.get('NLO','400')), 2201, 100))
POW = float(__import__('os').environ.get('POW','0.5'))
for k in K[1:]:
    rows=[]
    for n in NS:
        a=[r[n] for r in F['7_1'] if n in r]; b=[r[n] for r in F[k] if n in r]
        if len(a)<2 or len(b)<2: continue
        rows.append((n, st.mean(a)-st.mean(b), math.hypot(st.stdev(a)/math.sqrt(len(a)), st.stdev(b)/math.sqrt(len(b)))))
    n=np.array([r[0] for r in rows]); y=np.array([r[1] for r in rows]); e=np.array([r[2] for r in rows])
    X=np.c_[np.ones_like(n,dtype=float),1/n**POW]; W=1/e**2
    c=np.linalg.solve(X.T@(X*W[:,None]),X.T@(W*y))
    # 誤差: 窓どうしの相関を無視しないよう、seed ごとの切片のばらつきで見る
    ints=[]
    for i in range(min(len(F['7_1']),len(F[k]))):
        yy=np.array([F['7_1'][i][m]-F[k][i][m] for m in n]); ints.append(np.linalg.lstsq(X,yy,rcond=None)[0][0])
    se=st.stdev(ints)/math.sqrt(len(ints)) if len(ints)>1 else float('nan')
    print('%s  a(n→∞)=%+.2f ± %.2f (seedごと %s)  b=%+.1f | n=400 %+.2f  n=2200 %+.2f | 球の鎖 %+.2f'%(k,c[0],se,' '.join('%+.2f'%v for v in ints),c[1],y[0],y[-1],BEAD[k]))
