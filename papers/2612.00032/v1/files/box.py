"""A three-dimensional box with free boundary conditions around a plane: cubes, plaquettes, the modified couplings of Theorem 3."""
import itertools
from lat import *
L0=(0,0,0)
class Box:
    def __init__(s,nx,ny,hu,hd):
        s.dim=(nx,ny,hu,hd);s.cells=[(x,y) for x in range(nx) for y in range(ny)]
        s.cubes=[(x,y,z) for x,y in s.cells for z in range(-hd,hu)];s.cid={c:k for k,c in enumerate(s.cubes)}
        s.side={}                                  # plaquette -> (cube below/behind or None, cube above/in front or None)
        for c in s.cubes:
            for i,j in((0,1),(0,2),(1,2)):
                k=3-i-j;lo=(c,i,j);hi=(shift(c,k,L0),i,j)
                a=s.side.get(lo,(None,None));s.side[lo]=(a[0],c)
                a=s.side.get(hi,(None,None));s.side[hi]=(c,a[1])
        s.plaq=sorted(s.side)
    def loop(s,A):
        """integer boundary of the set A of cells of the plane"""
        T={}
        for x,y in A:
            for e,c in bd(((x,y,0),0,1),L0).items():T[e]=T.get(e,0)+c
        return {e:c for e,c in T.items() if c}
    def outer(s,A):
        return [(x,y,0) for x,y in s.cells if (x,y) not in A and (x,y,0) in s.cid]
    def cut(s,A):
        """plaquettes whose coupling is set to zero: faces of a cube of O shared with another cube of O or with the exterior"""
        O=set(s.outer(A));Z=set()
        for p,(a,b) in s.side.items():
            if p[1:]==(0,1) and p[0][2]==0:continue           # plaquettes of the plane are kept
            if (a in O and (b in O or b is None)) or (b in O and (a in O or a is None)):Z.add(p)
        return Z
    def no_holes(s,A):
        """every face-connected component of O contains a cube with a face on the boundary of the box"""
        O=set(s.outer(A));seen=set()
        for c in O:
            if c in seen:continue
            comp={c};st=[c]
            while st:
                u=st.pop()
                for k in range(3):
                    for sg in(1,-1):
                        v=shift(u,k,L0,sg)
                        if v in O and v not in comp:comp.add(v);st.append(v)
            seen|=comp
            if not any(None in s.side[p] and not(p[1:]==(0,1) and p[0][2]==0) for u in comp for p in cube_faces(u,L0)):return False
        return True
