"""規則 V3（anneal_det3.c と同じ: Type I はまず p−2..p−4 の払われない下りのある一番近い高さへ 2）の送り先と、破れた高さの周りを出す。python3 detrule2.py ファイル"""
import sys, collections
args=sys.argv[1:]; sys.argv=['x']
from prof import prof
def senders(w):
    u,cnt,W,tab=prof(w); n=len(w)
    D0=lambda h: tab[h][0] if h in tab else 0
    c=lambda h: 4*tab[h][0]+tab[h][1] if h in tab else 0
    S=collections.defaultdict(list); typ={}
    for d in range(n):
        if w[d]!='-' or cnt[d]!=2: continue
        p=u[d]; add=lambda h,k,r: S[h].append((p,r,k))
        if not (d+1<n and w[d+1]=='+'): typ[p]="II"; add(p+1,2,"II"); continue
        typ[p]="I"
        z=[h for h in (p-2,p-3,p-4) if D0(h)]
        if z: add(z[0],2,"I0")
        elif c(p-2)>=2: add(p-2,2,"Ia")
        elif c(p-2)==1:
            add(p-2,1,"Ib")
            for h in ([p-3] if D0(p-3) else [])+([p-4] if D0(p-4) else [])+([p-3] if c(p-3) else [])+([p-4] if c(p-4) else [])+[p-1]:
                add(h,1,"Ib2"); break
        else:
            if D0(p-3): add(p-3,2,"Ic")
            elif D0(p-4): add(p-4,2,"Ic")
            elif c(p-3)>=1 and c(p-4)>=1: add(p-3,1,"Ic"); add(p-4,1,"Ic")
            else: add(p-3,2,"Ic")
    return S,tab,c,typ,u
if __name__=="__main__":
    for line in open(args[0]):
        w=line.split()[-1]
        if not (set(w)<=set("+-") and len(w)>3): continue
        S,tab,c,typ,u=senders(w)
        for h,L in S.items():
            T=sum(k for *_,k in L)
            if T>c(h):
                print("長さ",len(w),"高さ",h,"受け取り",T,"容量",c(h),"送り手",L)
                for x in range(h+5,h-6,-1): print("  ",x,tab.get(x,[0,0,0]),"c=",c(x),typ.get(x,""))
