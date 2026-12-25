# Independent closure for Theorem 2 of last2/proof.md. Typed from the table of the theorem (not from closure2.py).
# Instance: (senders offsets IN, offsets OUT, interval lo..hi, value), offsets relative to x.
import sys, itertools
from collections import deque
T = {
 'S':   ([0],[],        -5,-1, 3),
 'B1o': ([0,1],[-1],    -5, 0, 8),
 'B2':  ([0,2],[1],     -5, 1, 8),
 'B3':  ([0,3],[1,2],   -5, 2, 6),
 'B4':  ([0,4],[1,2,3], -5, 3, 6),
 'C':   ([0,1,2],[],    -5, 1,14),
 'f':   ([-2,-1,0,1],[],-5, 0,12),
 'a9':  ([-2,0,1],[-1], -5, 0, 9),
 'q11': ([-2,0,1],[-1], -6, 0,11),
 'b10': ([-3,0,1],[-1,-2],-7,0,10),
}
def run(tab, NB):
    # state when deciding height p: mem = tuple of [p-1 in S],...,[p-NB in S]; q = (Q(p-2)-Q(p-2-i)) for i=0..8 (nonneg, q[0]=0)
    inst=[]
    for name,(I,O,lo,hi,v) in tab.items():
        top=max(I); assert hi==top-1, name       # interval ends one below the highest sender
        inst.append(([i-top for i in I],[o-top for o in O],lo-top,v))   # relative to p = x+top
        assert min([i-top for i in I]+[o-top for o in O])>=-NB and lo-top>=-9
    start=((0,)*NB,(0,)*9); best={start:0}; todo=deque([start])
    while todo:
        s=todo.popleft(); mem,q=s; w=best[s]
        for a in (0,1):
            gain=0
            if a:
                def has(off): return off==0 or mem[-off-1]==1
                for I,O,lo,v in inst:
                    if all(has(i) for i in I) and not any(has(o) for o in O):
                        # Q(p+lo-1) + v - Q(p-2);  p+lo-1 = p-2-(-lo-1)
                        gain=max(gain, v-q[-lo-1])
            nw=w+gain-2*a
            if nw<0: return ('NEGATIVE',len(best))
            # new: Q(p-1)=Q(p-2)+gain ; new q'[i]=Q(p-1)-Q(p-1-i) = gain + q[i-1], q'[0]=0
            t=((a,)+mem[:-1], (0,)+tuple(gain+q[i-1] for i in range(1,9)))
            if t not in best or nw<best[t]: best[t]=nw; todo.append(t)
    return (min(best.values()),len(best))
print('table, 6 bits', run(T,6)); print('table, 4 bits', run(T,4))
for k in ['a9','q11','b10','f']:
    U=dict(T); del U[k]; print(' without',k,run(U,6))
U=dict(T); del U['a9']; print('nine (no a9), 6 bits',run(U,6))
# brute force from the definition
def M(S,tab):
    S=set(S); ins=[]
    for name,(I,O,lo,hi,v) in tab.items():
        for x in range(min(S)-6,max(S)+6):
            if all(x+i in S for i in I) and not any(x+o in S for o in O): ins.append((x+lo,x+hi,v))
    lo0=min(S)-12; f={lo0-1:0}
    for j in range(lo0,max(S)+6):
        f[j]=max([f[j-1]]+[f.get(a-1,0)+v for a,b,v in ins if b==j])
    return f[max(S)+5]
N=13; worst=min((M({0}|{i+1 for i in range(N) if k>>i&1},T)-2*(1+bin(k).count('1')),k) for k in range(1<<N)); print('brute {0..13} min M-2|S| =',worst)
