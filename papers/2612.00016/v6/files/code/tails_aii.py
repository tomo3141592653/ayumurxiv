"""(a-ii) の尾: [f_x, d) は x, x+1 の往復 k 回、d+1 = x−1、d+2 = x。(d, d′) に x からの下りが少なくとも一つ。
[d+2, d′] の道（r = u − x ≥ −RMIN）を、x 以下の高さからの下りの数 ≤ UMAX で全部並べ、
 τ（最初の x+1 → x+2）の窓: σ ≤ d（[σ, d) の x+1 の時刻 a 個）で Σ_{[d+2, τ)} r = −a、
 d′: τ₃ の最早の証人 σ₃ が（d′ より前の最後の x+1 の下り, d′] にあり、それより前の x+1 の時刻 σ′（d の前の往復も含む）で和が等しいものが無い（後ろの和 R は自由）、
を満たすものについて v = P − 3k = 1 + Q′ と、x 以下の高さからの下りの数（k ≥ 1 なら全部単位）を出す。"""
import sys, collections
K=int(sys.argv[1]); SHOW=int(sys.argv[4]) if len(sys.argv)>4 else -1; UMAX=int(sys.argv[2]) if len(sys.argv)>2 else 3; RMIN=3; QMAX=int(sys.argv[3]) if len(sys.argv)>3 else 20
best=collections.defaultdict(lambda:99)
pre=[0,1]*K   # [f_x, d) の r
def check(path):
    # path: [d+2, d′] の r。path[0]=0、path[-1]=1（d′）、次は 0、その次 1
    full=pre+[0,-1]+path+[0,1]   # f_x .. d′+2
    D=len(pre)            # d の位置
    o=D+2                 # d+2 の位置
    dp=len(full)-3        # d′ の位置
    # τ: d+2 以後で最初の 1 → 2
    tau=next((i for i in range(o,len(full)-1) if full[i]==1 and full[i+1]==2),None)
    if tau is None or tau>dp: return
    # x の下りが (d, d′) に
    if not any(full[i]==0 and full[i+1]==-1 for i in range(o,dp)): return
    # x+3 は d′ より前に来ない（τ₃ > d′）、x+2 は τ より前に来ない
    if any(full[i]>=3 for i in range(0,dp+1)): return
    if any(full[i]>=2 for i in range(0,tau+1)): return
    S=sum(full[i] for i in range(o,tau))
    if not (-K<=S<=0): return
    # d′ の B: σ₃ の候補
    downs1=[i for i in range(dp) if full[i]==1 and full[i+1]==0]
    last=max([i for i in downs1 if i<dp],default=-1)
    ok=False
    for s in range(last+1,dp+1):
        if full[s]!=1: continue
        tot=sum(full[q]-1 for q in range(s,dp+2))   # [σ, d′+2)
        if any(full[sp]==1 and sum(full[q]-1 for q in range(sp,dp+2))==tot for sp in range(0,s)): continue
        ok=True; break
    if not ok: return
    Qp=sum(full[i]+1 for i in range(o,dp+1))
    v=1+Qp
    units=sum(1 for i in range(o,dp) if full[i]<=0 and full[i+1]==full[i]-1)
    if units<best[v]: best[v]=units
    if v==SHOW and units<=2: print('  例', ' '.join(map(str,full)), '単位', units)
def gen(path,nd,Q):
    if Q>QMAX+12: return   # 深い谷で Q は減りうるので余裕を持たせる（下り ≤ UMAX で減る量は有限）
    if len(path)>40: return
    if path[-1]==1 and len(path)>1: check(path)
    for st in (1,-1):
        r=path[-1]+st
        if r<-RMIN or r>2: continue
        nd2=nd+(1 if st==-1 and path[-1]<=0 else 0)
        if nd2>UMAX: continue
        gen(path+[r],nd2,Q+r+1)
gen([0],0,1)
for v in sorted(best): print("v = P − 3k =",v,"x 以下からの下りの最小",best[v])
