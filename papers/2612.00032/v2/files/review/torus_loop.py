"""Charge-one loop of one / two plaquettes on the periodic 2x2x2 lattice: W1(Z4,beta) against W1(Z2,beta/2). Direct sum over all chains."""
import itertools,numpy as np
L=2;P=[(x,k) for x in itertools.product(range(2),repeat=3) for k in range(3)];ix={p:i for i,p in enumerate(P)}
g=[]
for x in list(itertools.product(range(2),repeat=3))[1:]:
    r=np.zeros(24,int)
    for k in range(3):
        y=list(x);y[k]=(y[k]+1)%2;r[ix[(tuple(y),k)]]+=1;r[ix[(x,k)]]-=1
    g.append(r)
for k in range(3):g.append(np.array([int(p[1]==k and p[0][k]==0) for p in P]))
g=np.array(g);c4=np.array(list(itertools.product(range(4),repeat=10)));m4=c4@g;m2=np.array(list(itertools.product(range(2),repeat=10)))@g
for name,A in(("one plaquette",[((0,0,0),2)]),("two adjacent",[((0,0,0),2),((1,0,0),2)]),("two around a corner (not planar)",[((0,0,0),2),((0,0,0),0)]),("two diagonal",[((0,0,0),2),((1,1,0),2)])):
    a=np.zeros(24,int)
    for p in A:a[ix[p]]=1
    o4=np.abs(((m4+a)%4+1)%4-1).sum(1);z4=np.abs((m4%4+1)%4-1).sum(1);o2=((m2+a)%2).sum(1);z2=(m2%2).sum(1)   # |m| = 0,1,2,1
    for t in(.1,.3,.5,.7,.9):
        w4=(t**o4).sum()/(t**z4).sum();w2=(t**o2).sum()/(t**z2).sum();print("%-34s t=%.1f W4 %.9f W2 %.9f  W4/W2-1 = %+.2e"%(name,t,w4,w2,w4/w2-1))
