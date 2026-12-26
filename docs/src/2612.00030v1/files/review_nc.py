"""査読: 3マスの鎖 F,h,F,h の恒等式  D=log <a*B,b*E>^2/(|a*B|^2|b*E|^2), a=h^2,b=h h_q,B=F F_q,E=F^2。
(1) 非コンパクト(実数の高さ)でも、ガウスでない重みなら D<0。(2) Villain U(1): q 奇数で負、偶数で 0。"""
import numpy as np
dx=.05; s=np.arange(-40,40+dx/2,dx)
def DD(F,h,s,dx,q):
    a=h(s)**2;b=h(s)*h(s+q);B=F(s)*F(s+q);E=F(s)**2
    u=np.convolve(a,B)*dx; v=np.convolve(b,E)*dx
    return np.log((u@v)**2/(u@u)/(v@v))
G=lambda k:(lambda s:np.exp(-k*s*s/2))
mix=lambda s:.5*np.exp(-s*s/2)+.5*np.exp(-s*s/20)
K=lambda b:(lambda s:np.exp(-b*(np.sqrt(1+s*s)-1)))
print('(1) R: ガウス・ガウス',DD(G(1),G(.3),s,dx,1.)); print('    ガウスと混合',[DD(G(1),mix,s,dx,q) for q in (.5,1.,2.,4.)])
print('    exp(-b sqrt(1+s^2)) b=0.5 と 3',[DD(K(3.),K(.5),s,dx,q) for q in (.5,1.,2.,4.)])
# 全部有限の結合: 上3点・下3点の6次元ガウスの混合を行列式で厳密に
def full(F,H,lam,dl,q=1.):
    """F,H: [(p,k)], 上下の辺 F:(0,i),(c,j) H:(i,c),(j,0)。lam=残りの外への辺、dl=面を貫く辺の剛性"""
    import itertools
    sets={'U':(0,1,2),'I':(1,),'A':(0,1),'B':(1,2)}; Z=dict.fromkeys(sets,0.)
    for t in itertools.product(F,H,F,H,repeat=2):
        p=np.prod([x[0] for x in t]); M=np.zeros((6,6))
        for o,u in ((0,t[:4]),(3,t[4:])):
            f1,h1,f2,h2=[x[1] for x in u]; m=np.diag([f1+h1+lam,h1+f2+lam,f2+h2+lam]); m[0,1]=m[1,0]=-h1; m[1,2]=m[2,1]=-f2
            M[o:o+3,o:o+3]=m
        for i in range(3):
            M[i,i]+=dl;M[i+3,i+3]+=dl;M[i,i+3]-=dl;M[i+3,i]-=dl
        Mi=np.linalg.inv(M); dt=np.linalg.det(M)**-.5
        for n,A in sets.items():
            m=np.zeros(3); m[list(A)]=q; J=dl*np.r_[m,-m]; Z[n]+=p*dt*np.exp(-.5*(dl*m@m-J@Mi@J))
    return np.log(Z['U']*Z['I']/Z['A']/Z['B'])
g=[(1,1.)]; hm=[(.5,1.),(.5,.1)]
for lam,dl in ((1e-4,1e4),(1e-3,100),(.01,30),(.05,10)): 
  for q in (1.,2.): print('    有限の結合 lam,dl,q',lam,dl,q,'混合',full(g,hm,lam,dl,q),'ガウスだけ',full(g,[(1,.3)],lam,dl,q))
z=np.arange(-60,61.)
print('(2) Villain 有限の F(k=3) と h(k=1/beta)')
for q in (1,2,3,4): print('  q',q,[DD(G(3.),G(1/be),z,1,q) for be in (.3,1.5,5)])
print('  eps->0 の式 q=1:')
for be in (.3,1,1.5,3):
    a=np.exp(-z*z/be); b=np.exp(-(z**2+(z+1)**2)/2/be); u=a+np.exp(-(z+1)**2/be); print('  ',be,np.log((u@b)**2/(u@u)/(b@b)))
