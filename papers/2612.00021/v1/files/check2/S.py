import numpy as np,sys
# state psi[y,h,y',h'], open box
def run(N,Ly,Lh,ts):
    th=2*np.pi/N;w=np.exp(1j*th);yc=Ly//2;up=Lh//2;dn=up-1
    I=np.indices((Ly,Lh,Ly,Lh),dtype=np.int16)
    diag=(I[0]==I[2])&(I[1]==I[3]);adj=(abs(I[0]-I[2])+abs(I[1]-I[3]))==1
    upm=(I[1]>=up);upp=(I[3]>=up)
    U=np.where(upm==upp,1,np.where(upm,w,w.conjugate()))
    same=upm==upp
    ydiff=I[0]-I[2];del I
    def G(f):
        o=np.zeros_like(f)
        for ax in range(4):
            s=[slice(None)]*4;r=[slice(None)]*4;s[ax]=slice(1,None);r[ax]=slice(None,-1);s=tuple(s);r=tuple(r)
            o[s]+=f[r];o[r]+=f[s]
        if N==3:o+=adj*f.transpose(2,3,0,1)
        o[diag]=0;return o
    def ex(f,t):  # e^{t(G-8)}
        n=max(1,int(np.ceil(t*2)));h=t/n
        for _ in range(n):
            c=f.copy();s=f.copy()
            for k in range(1,22):c=G(c)*(h/k);s+=c
            f=s*np.exp(-8*h)
        return f
    z=np.zeros((Ly,Lh,Ly,Lh));pp=z.copy();pp[yc,up,yc,dn]=1;pm=pp.copy();pp[yc,dn,yc,up]=1;pm[yc,dn,yc,up]=-1
    al,be=1-np.cos(th),np.sin(th);v=-al*pp+1j*be*pm
    t0=0;fp,fm=pp,pm
    from scipy.special import ive
    for t in ts:
        fp=ex(fp,t-t0);fm=ex(fm,t-t0);t0=t
        n2=(fp**2).sum()
        S3=-al**2*(U.real*fp*fp).sum()+be**2*(U.real*fm*fm).sum()+2*al*be*(U.imag*fp*fm).sum()
        out=[N,t,"S/|psi+|^2=%.4f"%(S3/n2),"same=%.4f"%((same*fp*fp).sum()/n2),"m=%.4f"%(fp.sum()/2),"|psi-|2=%.4e"%(fm**2).sum(),"free=%.4e"%(2*ive(0,4*t)**2*(ive(0,4*t)**2-ive(1,4*t)**2)),"lim=%.4f"%(-al**2*(1+np.cos(th))/2)]
        if t==ts[0]:
            x=ex(v*1.0,t);x=U*ex(U.conj()*x,t);out.append("direct %.3e %.0ej vs %.3e"%((v.conj()*x).sum().real,(v.conj()*x).sum().imag,S3))
            Ef=fm.transpose(0,3,2,1);out.append("Eodd %.1e"%abs(Ef+fm).max())
        print(*out,flush=True)
for N in (3,4,5,6):run(N,19,18,[.5,1,2,4,6])
