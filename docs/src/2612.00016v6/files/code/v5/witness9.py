"""第5版 §5.3 の表。9本の組（表の形）で、1本外す・値を1下げると M(S) < 2|S| になる S を、閉包の探索の道から取り出し、定義どおりの M(S) で確かめる。
python3 witness9.py。closure2.py（last2）と同じ状態（6ビットと差9個）を使うが、こちらは道を覚える。"""
from collections import deque
F9=[("S",(0,),(),-5,-1,3),("B1o",(0,1),(-1,),-5,0,8),("B2",(0,2),(1,),-5,1,8),("B3",(0,3),(1,2),-5,2,6),("B4",(0,4),(1,2,3),-5,3,6),
    ("C",(0,1,2),(),-5,1,14),("f",(-2,-1,0,1),(),-5,0,12),("q11",(-2,0,1),(-1,),-6,0,11),("b10",(-3,0,1),(-1,-2),-7,0,10)]
def inst(p,has,F):
    for n,R,N,lo,hi,v in F:
        x=p-max(R)
        if all(has(x+r) for r in R) and not any(has(x+r) for r in N): yield x+lo,v,n
def M(S,F):
    """定義どおり: 互いに交わらない実例の値の和の最大（重み付き区間の詰め込み）"""
    Q={}; g=lambda j:Q.get(j,0); has=S.__contains__
    for j in range(min(S)-12,max(S)):
        Q[j]=max([g(j-1)]+[g(lo-1)+v for lo,v,_ in inst(j+1,has,F)])
    return Q[max(S)-1]
def closure(F,bits=6,L=8):
    s0=((0,)*bits,(0,)*(L+1)); lab={s0:0}; par={s0:None}; st=deque([s0])
    while st:
        s=st.popleft(); m,d=s; w=lab[s]
        for a in (0,1):
            D=0
            if a:
                has=lambda h:h==0 or (h<0 and -h<=bits and m[-h-1])
                for lo,v,_ in inst(0,has,F): D=max(D,d[-1-lo]+v)
            nw=w+D-2*a
            if nw<0:
                seq=[a]; t=s
                while par[t]: seq.append(par[t][1]); t=par[t][0]
                seq.reverse(); S={i for i,b in enumerate(seq) if b}; lo=min(S)
                return None,len(lab),sorted(x-lo for x in S)
            t=((a,)+m[:-1],(0,)+tuple(d[i]-D for i in range(L)))
            if t not in lab or nw<lab[t]: lab[t]=nw; par[t]=(s,a); st.append(t)
    return min(lab.values()),len(lab),None
def show(name,F):
    r=closure(F)
    if r[0] is None:
        S=set(r[2]); print(f"{name}: 破れる（{r[1]} 状態まで）S={r[2]} M={M(S,F)} 2|S|={2*len(S)}"); assert M(S,F)<2*len(S)
    else: print(f"{name}: 成り立つ {r[1]} 状態、最小 {r[0]}")
if __name__=="__main__":
    show("9本",F9)
    for i,f in enumerate(F9):
        show(f"{f[0]} を {f[5]-1} に",F9[:i]+[f[:5]+(f[5]-1,)]+F9[i+1:]); show(f"{f[0]} を外す",F9[:i]+F9[i+1:])
    # 総当たり: S ⊂ {0..15}, 0 ∈ S
    N=15; b=min((M(S,F9)-2*len(S),sorted(S)) for S in ({0}|{i+1 for i in range(N) if k>>i&1} for k in range(1<<N)))
    print(f"総当たり S ⊂ {{0..{N}}}, 0 ∈ S: 最小 {b}")
    # 4ビットでも同じか
    print("4ビット:",closure(F9,bits=4)[:2])
