"""補題4の付録の評価の確かめ（a=0）。G の上界の定数と、u, F の漸近の誤差。30秒ほど"""
import mpmath as mp, random, math
from scipy.integrate import solve_ivp
mp.mp.dps=25; random.seed(1)
def G(k,x,y): return mp.sqrt(x*y)*(mp.besseli(0,k*x)*mp.besselk(0,k*y)-mp.besselk(0,k*x)*mp.besseli(0,k*y))
m=0
for _ in range(4000):
    r=10**random.uniform(-3,3); t=random.choice([math.pi/2,random.uniform(0,math.pi/2)]); k=mp.mpc(r*math.cos(t),r*math.sin(t))
    x=random.uniform(.01,2); y=x*10**random.uniform(-5,0)
    b=mp.sqrt(x*y)*(1+mp.log(x/y))/mp.sqrt((1+abs(k)*x)*(1+abs(k)*y))*mp.exp((x-y)*k.real); m=max(m,abs(G(k,x,y))/b)
print('sup |G|/上界 =',mp.nstr(m,5))
# 例: V=-1/(4 sinh^2 x)+0.7 exp(-2x)cos x。u を小さい x から級数の初期値で解き、F と sqrt(2k/pi) を比べる
V=lambda x:-0.25/math.sinh(x)**2+0.7*math.exp(-2*x)*math.cos(x)
q0=1/12+0.7
def solve(k,X=16.):
    e=1e-4; c=(k*k+q0)/4     # u=sqrt(x)(1+c x^2+..)
    u0=math.sqrt(e)*(1+c*e*e); d0=0.5/math.sqrt(e)+2.5*c*e**1.5
    # u=exp(Re k x)v の形で大きさを抑える
    s=k.real
    f=lambda x,Y:[Y[1]-s*Y[0],(k*k+V(x))*Y[0]-s*Y[1]]
    r=solve_ivp(f,(e,X),[complex(u0)*math.exp(-s*e),complex(d0)*math.exp(-s*e)],method='DOP853',rtol=1e-11,atol=1e-14)
    v,d=r.y[:,-1]; return (d+k*v)*mp.exp(-1j*k.imag*X)   # Wr(e^{-kx},u)
for t in (0,1.2,math.pi/2):
    for r in (5,10,20,40):
        k=r*complex(math.cos(t),math.sin(t)) if t<1.5 else complex(0,r)
        F=solve(k); L=mp.sqrt(2*k/mp.pi); print('arg %.2f |k| %d  |k| |F/lead-1| = %s'%(t,r,mp.nstr(r*abs(F/L-1),4)))
