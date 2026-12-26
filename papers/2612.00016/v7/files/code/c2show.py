import sys
w=sys.argv[1]; sys.argv=['x']
from prof import prof
u,cnt,W,tab=prof(w); n=len(w)
first={}
for i in range(n+1): first.setdefault(u[i],i)
m={}
for d in range(n):
    if w[d]=='-': m[u[d]]=m.get(u[d],0)+1
t1={u[d]:d for d in range(n) if w[d]=='-' and cnt[d]==2 and d+1<n and w[d+1]=='+'}
for h,dh in t1.items():
    if h+1 in t1 and not first.get(h+2,10**9)<t1[h+1]:
        d1=t1[h+1]
        print("h",h,"d_h",dh,"d_h+1",d1,"t2(h)",first.get(h+2)-1,"m(h..h+2)",[m.get(x,0) for x in (h,h+1,h+2)],"tab",[tab[x] for x in range(h-4,h+3)])
        lo=min(dh,d1)-15; hi=max(first[h+2],d1)+5
        print(" heights",lo,":", [u[i]-h for i in range(max(0,lo),hi)])
