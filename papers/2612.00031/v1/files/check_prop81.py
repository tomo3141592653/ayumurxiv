# Check of Proposition 8.1: Delta_n, and the Gaussian formula for the term J of the
# sum-zero lattice against the contour integral (2.2), for n=3, c=6, k_-=3, k_+=7, s=3/2.
# Monte Carlo in batches (about 0.3 GB of memory).
import numpy as np, math
D=lambda n:(n-2)/2+(n-2)*math.log(n)-(n-1)*math.log(n-1)-(n-2)/2*math.log(2)
print("Delta_n", {n:round(D(n),6) for n in (10,11,12,13,20)})
n,c,s=3,6,1.5; ys=1+s; km,kp=3,7
M=96; th=2*np.pi*(np.arange(M)+0.5)/M; r=1.2
y=ys+r*np.exp(1j*th); dy=1j*r*np.exp(1j*th)*(2*np.pi/M)
rho=sum((-s)**N/(y-ys)**(N+1) for N in range(km,kp))
w=rho*dy/(2j*np.pi)
Y1,Y2,Y3=np.meshgrid(y,y,y,indexing='ij')
J=np.einsum('i,j,k,ijk->',w,w,w,((Y1*Y2+Y2*Y3+Y1*Y3)**2)**(-c/2)).real
rng=np.random.default_rng(1); y0=2*(n-1)/n
C=(np.eye(n-1)-np.ones((n-1,n-1))/n)/(2*np.pi*y0); A=np.linalg.cholesky(C)
om=lambda t: sum(s**N*t**N/math.factorial(N) for N in range(km,kp))*np.exp(-ys*t)  # = e^{-t} omega(t)
tot=tot2=0.0; S=0; Tm=np.zeros(n); Tv=np.zeros(n)
for b in range(10):
    B=400_000
    p=np.einsum('ab,sbk->sak',A,rng.standard_normal((B,n-1,2*c)))
    p=np.concatenate([p,-p.sum(1,keepdims=True)],1)
    T=np.pi*(p**2).sum(2)
    g=np.prod(om(T),1)*np.exp(y0*T.sum(1))
    tot+=g.sum(); tot2+=(g*g).sum(); S+=B; Tm+=T.sum(0); Tv+=(T*T).sum(0)
mean=tot/S; sd=math.sqrt(tot2/S-mean**2)
k=n**(-c)*y0**(-(n-1)*c)
print("contour J = %.6e   Monte Carlo = %.6e +- %.1e"%(J,k*mean,k*sd/math.sqrt(S)))
Tm/=S; print("T_j mean",Tm.round(3),"var",(Tv/S-Tm**2).round(3),"expected",c/2,c/4)
