"""R ノード2つ（K_4 の骨格、辺は全部仮想）を S の外の道でつなぎ、葉の鎖を S の点1つにした例。
並列の鎖が無い「本当に難しい」場合が大きい位数で起きるか、予想51と主張A を確かめる。使い方: python3 rnode_example.py p（道の内点の数の合計）"""
import sys, itertools
sys.argv=[sys.argv[0],'3'] if len(sys.argv)<2 else sys.argv
p=int(sys.argv[1]); sys.argv=[sys.argv[0],'21']
exec(open('min51.py').read().split("cnt=collections.Counter()")[0])
G=nx.Graph(); nid=[0]
def new():
    nid[0]+=1; return nid[0]-1
a,b,c,d,u,v,w,z=[new() for _ in range(8)]
S=[]
def leaf(x,y):
    q=new(); G.add_edge(x,q); G.add_edge(q,y); S.append(q)
for x,y in [(a,c),(a,d),(b,c),(b,d),(c,d)]: leaf(x,y)
for x,y in [(u,w),(u,z),(v,w),(v,z),(w,z)]: leaf(x,y)
# a – 道1 – u、v – 道2 – b（内点を p1, p2 個）
p1=p//2+p%2; p2=p//2
prev=a
for _ in range(p1): q=new(); G.add_edge(prev,q); prev=q
G.add_edge(prev,u)
prev=v
for _ in range(p2): q=new(); G.add_edge(prev,q); prev=q
G.add_edge(prev,b)
k=G.number_of_nodes(); l=len(S); m=k-l
print("位数",k,"ℓ",l,"m",m,"2連結",nx.is_biconnected(G),"極小",minimal(G))
F=F_of(G); Sm=sum(1<<s for s in S)
print("N(B)_S =",int(F[Sm]),"下界 1+µ =",1+mu(l,m))
# 主張A: S の外の次数2の点 v ごとに D(v)=N(B)_S−N(B/v)_S を出し、必要量 ⌊(k−1−ℓ)/ℓ⌋+1 と比べる
need=(k-1-l)//l+1; best=0
for vv in [x for x in G if G.degree(x)==2 and x not in S]:
    x,y=list(G[vv]); H=G.copy(); H.remove_edges_from(list(G.edges(vv))); FH=F_of(H)
    D=int(FH[Sm|1<<x]+FH[Sm|1<<y]-FH[Sm|1<<x|1<<y]); best=max(best,D)
print("主張A: 最大の D(v) =",best,"必要量",need)
