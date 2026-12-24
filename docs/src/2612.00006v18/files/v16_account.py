"""LP の最適な双対を (4″.1) の勘定に分ける: L(Σω−1) = ΣΛ(a)σ_a + Σω log(n/m) − (L − ΣΛ(a)/a)。 # no-test: 探索用"""
import sys, math, numpy as np
n=int(sys.argv[1]); z=np.load(f"sol_n{n}.npz"); h=n//2; L=math.log(n)
a=np.arange(n+1); om=np.zeros(n+1); om[h+1:]=1/a[h+1:]+z["e"]
Z=float(np.sum(om[h+1:]*np.log(n/a[h+1:])))
sieve=np.ones(n+1,bool); sieve[:2]=False
for p in range(2,int(n**.5)+1):
    if sieve[p]: sieve[p*p::p]=False
primes=np.nonzero(sieve)[0]
cs=np.cumsum(om)
def sig(q):  # σ_q = Σ_{q|m} ω(m) − 1/q
    return float(om[q::q].sum()-1/q)
Y={}; X=0.0; psi=0.0; Ymid=0.0
for p in primes:
    q=p; s=0.0
    while q<=n:
        s+=math.log(p)*sig(q); psi+=math.log(p)/q; q*=p
    if p>n**.5: X+=s
    elif p<50: Y[int(p)]=s
    else: Ymid+=s
tot=float(om.sum())
print(f"n={n} Σω={tot:.8f} s=(1−Σω)L={(1-tot)*L:.5f}")
print(f"位置の項 Z={Z:.5f}  X(p>√n)={X:.5f}  Y(p<50)={sum(Y.values()):.5f}  Y(50≤p≤√n)={Ymid:.5f}  γ_n=L−ΣΛ/a={L-psi:.5f}")
print("check: γ_n − (X+Y+Z) =", L-psi-(X+sum(Y.values())+Ymid+Z))
print("Y の内訳:", {k: round(v,5) for k,v in Y.items()})
