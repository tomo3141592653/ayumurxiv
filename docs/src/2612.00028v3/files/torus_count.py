# 周期 2^3 の3次元トーラス: Z4 の閉2-鎖の Lee 重み母関数と、Z2 の閉2-鎖の母関数の2乗（整数の数え上げ）
import numpy as np, itertools
pid={(v,a):i for i,(v,a) in enumerate(itertools.product(itertools.product(range(2),repeat=3),range(3)))} # a=法線
sh=lambda v,a:tuple((x+(i==a))%2 for i,x in enumerate(v))
g=[]
for v in list(itertools.product(range(2),repeat=3))[:-1]:
    r=np.zeros(24,int)
    for a in range(3): r[pid[sh(v,a),a]]+=1; r[pid[v,a]]-=1
    g.append(r)
for a in range(3):
    r=np.zeros(24,int)
    for v in itertools.product(range(2),repeat=3):
        if v[a]==0:r[pid[v,a]]=1
    g.append(r)
g=np.array(g)
def enum(N,wt,top):
    c=np.array(np.meshgrid(*[range(N)]*10,indexing='ij'),dtype=np.int8).reshape(10,-1).T
    out=np.zeros(top+1,dtype=object)
    for i in range(0,len(c),1<<16):
        m=(c[i:i+(1<<16)].astype(int)@g)%N; w=np.array(wt)[m].sum(1); out+=np.bincount(w,minlength=top+1).astype(object)
    return out
A=enum(4,[0,1,2,1],48);B=enum(2,[0,1],24);B2=np.convolve(B,B)
print("Z4 ",list(A));print("Z2^2",list(B2));print("差",list(B2-A), sum(A),sum(B2))
for t in(.2,.5,.8):print(t,sum(int(a)*t**i for i,a in enumerate(A))/sum(int(a)*t**i for i,a in enumerate(B2)))
# Charge 2 around one plaquette p on the same torus: sum over closed chains of prod u(m) with u at p replaced by u(m_p - 2) (Z_4), and u(m_p - 1) (Z_2)
def loop(N,q,u):
    c=np.array(np.meshgrid(*[range(N)]*10,indexing='ij'),dtype=np.int8).reshape(10,-1).T;a=b=0.
    for i in range(0,len(c),1<<16):
        m=(c[i:i+(1<<16)].astype(int)@g)%N;r=u[m[:,1:]].prod(1);a+=(r*u[(m[:,0]-q)%N]).sum();b+=(r*u[m[:,0]]).sum()
    return a/b
for t in(.3,.5,.7):print("one plaquette, t=%g: W2[Z4]=%.9f  W1[Z2]^2=%.9f"%(t,loop(4,2,np.array([1,t,t*t,t])),loop(2,1,np.array([1,t]))**2))
# Charge 1 around one plaquette, uniform coupling, Z_4 at beta against Z_2 at beta/2 (equal in a box, not on the torus)
for t in(.3,.5,.7):print("one plaquette, t=%g: W1[Z4]=%.9f  W1[Z2]=%.9f"%(t,loop(4,1,np.array([1,t,t*t,t])),loop(2,1,np.array([1,t]))))
