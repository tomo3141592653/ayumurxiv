"""D''(s) = 2 + 16 pi y^2 (p_r+p_t) を曲率から直接確かめる（G=1, アインシュタイン方程式）。"""
import sympy as sp
t,s,th,ph=sp.symbols('t s th ph'); D=sp.Function('D')(s); y=sp.Function('y')(s)
X=[t,s,th,ph]; g=sp.diag(-D/y**2,y**2/D,y**2,y**2*sp.sin(th)**2); gi=g.inv()
G=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
def Ric(b,c): return sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(4)) for a in range(4))
R=[sp.simplify(Ric(i,i)*gi[i,i]) for i in range(4)]; Rs=sum(R)
pr,pt=[(R[i]-Rs/2)/(8*sp.pi) for i in (1,2)]   # 混合成分 G^i_i = 8 pi p_i
print('D''-2-16pi y^2(pr+pt) =',sp.simplify(sp.diff(D,s,2)-2-16*sp.pi*y**2*(pr+pt)))
