"""#542 v15: an independent floating-point check of the covering condition (4‴.24) of Section 4‴e (not a proof).

It does not use the code of v15_eta2_cells.py: Buchstab's function is integrated from the delay equation,
R_l(t) is approximated by e^gamma s int omega / log 4 without error terms, and sum_l q_l (1 - R_l(t)) is
printed on a grid of 13,000 scales t in [r_1, 1e5], with the minimum on each range.
Run: python v15_indep_float_check.py v15_profile.txt
"""
import numpy as np, sys
from math import log, exp
g=0.5772156649015329; eg=exp(g); h=0.01; r1=log(5e8); L4=log(4)
q=np.zeros(1101)
for line in open(sys.argv[1]):
    if line[0]=='#': continue
    l,k=line.split(); q[int(l)]=int(k)/2**50
qT=1-q.sum(); 
for l in range(401,1101): q[l]=qT*exp(-2*(l-1-400)*h)*(1-exp(-2*h))
deep_beyond=qT*exp(-2*(1100-400)*h)
r=r1*np.exp((np.arange(1101)-1)*h)
N=4000; dv=1/N; W=np.arange(1,400+dv/2,dv); w=np.empty_like(W)
i2=N; w[:i2+1]=1/W[:i2+1]
cum=np.zeros_like(W)  # ∫_1^W ω
for i in range(1,len(W)):
    if i>i2:
        # u ω(u) = 2ω(2) + ∫_1^{u−1} ω = 1 + cum[i−N]
        w[i]=(1+cum[i-N])/W[i]
    cum[i]=cum[i-1]+0.5*dv*(w[i]+w[i-1])
def Om(x): return np.interp(np.clip(x,1,400),W,cum)
print("ω(∞)e^γ =",w[-1]*eg, " ω(3) =", w[2*N], (1+log(2))/3)
worst=[]
ts=np.concatenate([r1+np.linspace(0,20,4001), np.exp(np.linspace(log(40),log(1.0e5),9000))])
for t in ts:
    act=r[1:]<=t
    s=r[1:][act]; R=np.where(t/s<399, eg*s*(Om(t/s)-Om((t-L4)/s))/L4, 1.0)
    val=(q[1:][act]*(1-R)).sum()+q[1:][~act].sum()+deep_beyond
    worst.append((val,t))
worst=np.array(worst)
for lo,hi in [(20,21),(21,25),(25,40),(40,100),(100,1000),(1000,7000),(7000,50000),(50000,100001)]:
    m=(worst[:,1]>=lo)&(worst[:,1]<hi); j=worst[m,0].argmin(); print(lo,hi,"min %.3e at t=%.3f"%(worst[m][j,0],worst[m][j,1]))
print("Σq r =", (q[1:]*r[1:]).sum()+ 0)
