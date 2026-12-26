"""Smallest sets of plaquettes S in Z^3 with boundary = planar loop (mod 2) and no lift, uniform infinite lattice.
S = P + dQ (P = flat filling, Q = finite set of cubes). |dQ| <= |S|+|P|, |Q| <= (|dQ|/6)^{3/2} (Loomis-Whitney).
Q grows face by face from the cubes next to P.  No lift is tested by looking for signs s with d(s S)=loop mod 4
by propagation and backtracking, not by linear algebra over F_2."""
import sys
def faces(c):
    x,y,z=c
    return [(0,x,y,z),(0,x+1,y,z),(1,x,y,z),(1,x,y+1,z),(2,x,y,z),(2,x,y,z+1)]   # (normal, corner)
def bd(p):                                                    # oriented edges of a plaquette, right-hand rule
    n,*v=p;a,b=(n+1)%3,(n+2)%3;v=tuple(v)
    s=lambda k:tuple(v[i]+(i==k) for i in range(3))
    return [((a,)+v,1),((b,)+s(a),1),((a,)+s(b),-1),((b,)+v,-1)]
def loop(P):
    L={}
    for p in P:
        for e,c in bd(p):L[e]=L.get(e,0)+c
    return {e:c for e,c in L.items() if c}
def liftable(S,L):
    # at each edge: sum of s_p c_p = L_e mod 4
    E={}
    for p in S:
        for e,c in bd(p):E.setdefault(e,[]).append((p,c))
    S=list(S);order=[];seen={S[0]};todo=[S[0]]
    nb={p:set(q for e,_ in bd(p) for q,_ in E[e] if q!=p) for p in S}
    while len(order)<len(S):
        if not todo:
            r=next(p for p in S if p not in seen);seen.add(r);todo=[r]
        p=todo.pop(0);order.append(p)
        for q in nb[p]:
            if q not in seen:seen.add(q);todo.append(q)
    s={}
    def ok(p):
        for e,_ in bd(p):
            v=[(q in s) for q,_ in E[e]]
            if all(v) and (sum(s[q]*c for q,c in E[e])-L.get(e,0))%4:return False
        return True
    def rec(k):
        if k==len(order):return True
        for x in(1,-1):
            s[order[k]]=x
            if ok(order[k]) and rec(k+1):return True
        del s[order[k]];return False
    return rec(0)
def run(cells,amax):
    P=frozenset((2,x,y,0) for x,y in cells);L=loop(P);fmax=amax+len(P)
    kmax=int((fmax/6)**1.5+1e-9)
    seeds=[(x,y,z) for x,y in cells for z in(0,-1)]
    level={frozenset()};res={};hits={};tot=0
    for k in range(kmax+1):
        nxt=set()
        for Q in level:
            d=set()
            for c in Q:d^=set(faces(c))
            S=d^P
            if len(S)<=amax:
                tot+=1
                if not liftable(S,L):res[len(S)]=res.get(len(S),0)+1;hits.setdefault(len(S),set()).add(len(Q))
            if k<kmax:
                cand=set(seeds)
                for x,y,z in Q:cand|={(x+1,y,z),(x-1,y,z),(x,y+1,z),(x,y-1,z),(x,y,z+1),(x,y,z-1)}
                for c in cand-Q:
                    R=Q|{c}
                    proj=sum(len({tuple(v[j] for j in range(3) if j!=i) for v in R}) for i in range(3))
                    if 2*proj<=fmax:nxt.add(R)
        print(f"  |Q|={k}: {len(level)} sets of cubes",flush=True);level=nxt
    print(cells,"amax",amax,"kmax",kmax,"sets S tested",tot,"without lift by area",res,"|Q|",hits,flush=True)
run([(0,0)],int(sys.argv[1]) if len(sys.argv)>1 else 17)
run([(0,0),(1,0),(0,1)],17)
run([(0,0),(1,0)],20)
