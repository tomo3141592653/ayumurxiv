"""逆順 f_x < s′ で、形ごとに t を一つずつ緩和の値を出す。python3 rev_t_scan.py "W" tmin tmax [K]"""
import sys, os
W=tuple(int(a) for a in sys.argv[1].split()); t0=int(sys.argv[2]); t1=int(sys.argv[3]); K=sys.argv[4] if len(sys.argv)>4 else '8'
sys.argv=['ba_auto.py',K,'9','x','--rev','--fxpre']
import ba_auto as B
for t in range(t0,t1+1):
    B.REVT=(t,t)
    r=B.analyse(W)
    print(t, r[0] if r else None)
