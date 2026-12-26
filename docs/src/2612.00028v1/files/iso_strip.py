import sys
from strip import strip;from charge_ssa import worst
import time;t0=time.time()
for N,L in((6,9),(8,9),(10,8),(12,8),(16,7),(20,7),(24,6)):
    best=min(((worst(strip(N,L,b*N,1.,N//2))),b*N) for b in(.05,.1,.2,.3,.5,.7,1.,1.5,2.5))
    pos=[round(float(worst(strip(N,L,b*N,1.,N//2))[0]),8) for b in(.1,.3,.7,1.5)]
    print(N,L,"最小D",best,"β/N=.1,.3,.7,1.5:",pos,round(time.time()-t0),flush=True)
