"""Energy-condition formulas (sympy) and the comparison identity; moment-preserving extension (mpmath)."""
import sympy as sp, mpmath as mp
r,th,q,M,l=sp.symbols('r theta q M l',positive=True); f=sp.Function('f')(r)
t,ph=sp.symbols('t phi'); X=[t,r,th,ph]
g=sp.diag(-f,1/f,r**2,r**2*sp.sin(th)**2); gi=g.inv()
Ga=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c): return sum(sp.diff(Ga[a][b][c],X[a])-sp.diff(Ga[a][b][a],X[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in range(4)) for a in range(4))
R=[sp.simplify(gi[i,i]*Ric(i,i)) for i in range(4)]; S=sum(R)
G=[sp.simplify(R[i]-S/2) for i in range(4)]          # mixed Einstein tensor = 8 pi T
rho,pr,pt=[-G[0]/(8*sp.pi),G[1]/(8*sp.pi),G[2]/(8*sp.pi)]
D=r**2*f
print('rho+p_r            :',sp.simplify(rho+pr))
print('rho formula        :',sp.simplify(rho-(1-sp.diff(D/r,r))/(8*sp.pi*r**2)))
print('rho-p_t formula    :',sp.simplify(rho-pt-(2-sp.diff(D,r,2))/(16*sp.pi*r**2)))
print('conservation       :',sp.simplify(sp.diff(rho,r)+2*(rho+pt)/r))
RN=1-2*M/r+q/r**2
print('RN rho, p_t        :',sp.simplify(rho.subs(f,RN).doit()),sp.simplify(pt.subs(f,RN).doit()))
D1,D2,a,b=[sp.Function(n)(r) for n in('D1','D2','a','b')]
e=sp.diff(D1*a.diff(r)*b-D2*a*b.diff(r),r)-(D1-D2)*a.diff(r)*b.diff(r)
e=e.expand()-((sp.diff(D1*a.diff(r),r)-l*(l+1)*a)*b-(sp.diff(D2*b.diff(r),r)-l*(l+1)*b)*a).expand()
print('comparison identity:',sp.simplify(e))
# extension lemma: q has vanishing moments; Eb = b - q(t-T) int_0^d b(z)/((t-z)B(z)) dz has vanishing moments
mp.mp.dps=30
Q=lambda u: mp.exp(-4*(1-1j*u)**mp.mpf('0.6')-(-1j*u)**mp.mpf('-0.5'))
T,d=mp.mpf(1),mp.mpf('0.2')
us=[0,.2,1,2,4,8,16,32,64,128,256,400]
qi=lambda F: mp.quad(lambda u:2*u*mp.im(Q(u))*F(u*u+T),us)   # int q(t-T)F(t)dt
B=lambda z: qi(lambda t:1/(t-z))
beta=lambda z: mp.exp(-1/(z*(d-z))/20) if 0<z<d else mp.mpf(0)
xs,ws=zip(*[( (x+1)*d/2, w*d/2) for x,w in mp.gauss_quadrature(24,'legendre').__iter__()]) if False else zip(*[((x+1)*d/2,w*d/2) for x,w in zip(*mp.gauss_quadrature(24,'legendre'))])
Bz=[B(z) for z in xs]; print('B on [0,d]         :',mp.nstr(Bz[0],8),'..',mp.nstr(Bz[-1],8))
for n in range(5):
    loc=mp.fsum(w*beta(z)*z**n for z,w in zip(xs,ws))
    far=qi(lambda t:t**n*mp.fsum(w*beta(z)/((t-z)*Bb) for z,w,Bb in zip(xs,ws,Bz)))
    print('moment',n,': local',mp.nstr(loc,12),' far',mp.nstr(far,12),' rel diff',mp.nstr((loc-far)/loc,3))
