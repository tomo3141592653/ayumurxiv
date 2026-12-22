"""L 番号の列（x 基準、k=1 が x−1、k=0 が x、負は x より上）から符号語を作り、Type I/II と Σ_{x−5}^{x} c′ を出す。"""
import sys
from prof import prof
def word_from_k(ks, x):
    u=[x-k for k in ks]
    assert u[0]==0, u[0]
    w=''.join('+' if b>a else '-' for a,b in zip(u,u[1:]))
    assert all(abs(b-a)==1 for a,b in zip(u,u[1:]))
    return w
def report(w,x):
    u,cnt,W,tab=prof(w); n=len(w)
    T1={};T2=set()
    for d in range(n):
        if w[d]=='-' and cnt[d]==2:
            if d+1<n and w[d+1]=='+': T1[u[d]]=d
            else: T2.add(u[d])
    c=lambda h:(4*tab[h][0]+tab[h][1] if h in tab else 0)
    cp=lambda h:c(h)-2*(h-1 in T2)
    print("x∈T1",x in T1,"x+1∈T1",x+1 in T1,"T2 近く",[q for q in T2 if x-7<=q<=x+1])
    print("c′(x−5..x)",[cp(h) for h in range(x-5,x+1)],"Σ",sum(cp(h) for h in range(x-5,x+1)), "W",W,"D",w.count('-'))
    for h in range(x+2,x-7,-1):
        if h in tab: print(f"  高さ x{h-x:+d}: [D0,D1,D2]={tab[h]}")
if __name__=='__main__':
    x=int(sys.argv[1]); ks=[int(v) for v in sys.argv[2].split()]
    w=word_from_k(ks,x); print(w); report(w,x)
