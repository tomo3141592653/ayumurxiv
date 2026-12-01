import numpy as np, time, sys
from tm_core import cross_sections
from aggregate import make_aggregate
N=int(sys.argv[1]); lmax=int(sys.argv[2])
X=make_aggregate(N,2.8,seed=1)*15.0
t=time.time(); print(N,lmax,cross_sections(X,15.,1.95+0.79j,550.,lmax=lmax,ndir=1), round(time.time()-t,1),"s",flush=True)
