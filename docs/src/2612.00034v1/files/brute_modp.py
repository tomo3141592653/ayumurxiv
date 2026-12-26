"""Independent check of the polynomials Z(A): brute-force sum over all dual spin configurations of the box
(6^(number of cubes) terms), evaluated at integer points modulo a prime, with no transfer matrix and no Fourier transform.
Compared with the polynomials of vertical.py through the cross products Z(A) Z'(0) = Z'(A) Z(0) (mod p), which removes
the constant between normalisations.   usage: python brute_modp.py Lx Ly [r]   (one layer on each side; r = 1/1 or 0)"""
import sys,itertools,numpy as np
import vertical
Lx,Ly=int(sys.argv[1]),int(sys.argv[2]);r=sys.argv[3] if len(sys.argv)>3 else '1/1'
cubes=[(x,y,k) for x in range(Lx) for y in range(Ly) for k in (0,1)];cid={c:i for i,c in enumerate(cubes)};nc=len(cubes);n=Lx*Ly
assert nc<=8
Zv,_=vertical.allZ(Lx,Ly,1,r)
idx=np.arange(6**nc,dtype=np.int64);sp=[(idx//6**i)%6 for i in range(nc)]            # spin of cube i in configuration idx
ok=True
for p,z in ((2147483647,3),(2147483647,1234567),(2147483629,987654321),(1000000007,5)):
    hp=lambda zz:[(1+2*zz+2*zz**3+zz**4)%p,(1+zz-zz**3-zz**4)%p,(1-zz-zz**3+zz**4)%p,(1-2*zz+2*zz**3-zz**4)%p,(1-zz-zz**3+zz**4)%p,(1+zz-zz**3-zz**4)%p]
    h=np.array(hp(z),dtype=np.int64);c=np.array([1,0,0,0,0,0],dtype=np.int64) if r=='0' else h
    com=np.ones(6**nc,dtype=np.int64)                                                  # all plaquettes except the cells of the plane
    for (x,y,k),i in cid.items():
        for d,(dx,dy,dk) in enumerate(((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))):
            nb=(x+dx,y+dy,k+dk)
            if nb in cid:
                if dk==0 and cid[nb]>i:com=com*h[(sp[i]-sp[cid[nb]])%6]%p              # bond inside a layer, counted once
            else:com=com*h[sp[i]]%p                                                     # plaquette on the surface
    cell=lambda x,y:x*Ly+y                                                             # numbering of vertical.py
    f0={};f1={}
    for x in range(Lx):
        for y in range(Ly):
            dlt=(sp[cid[x,y,1]]-sp[cid[x,y,0]])%6;f0[cell(x,y)]=c[dlt];f1[cell(x,y)]=c[(dlt+3)%6]
    Zb={}
    for A in range(2**n):
        t=com
        for q in range(n):t=t*(f1[q] if A>>q&1 else f0[q])%p
        Zb[A]=int(t.sum()%p)
    ev=lambda P:sum(int(cf)*pow(z,k,p) for k,cf in enumerate(P.coeffs()))%p
    bad=[A for A in range(2**n) if Zb[A]*ev(Zv[0])%p!=ev(Zv[A])*Zb[0]%p]
    print(f"box {Lx}x{Ly}, one layer, r={r}: p={p}, z={z}: Z(0) brute {Zb[0]}  nonzero {Zb[0]!=0}  regions that disagree: {len(bad)} of {2**n}")
    ok&=not bad and Zb[0]!=0
print("ALL AGREE" if ok else "DISAGREEMENT")
