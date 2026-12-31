import sympy as sp, itertools
s,t=sp.symbols('s t',positive=True); A,B,C=sp.symbols('A B C')
M=sp.Matrix([[sp.sqrt(s),A/sp.sqrt(s),0,C/sp.sqrt(t)],[0,C/sp.sqrt(s),sp.sqrt(t),B/sp.sqrt(t)]])
minors={(i,j):sp.simplify(M[:,[i,j]].det()) for i,j in itertools.combinations(range(4),2)}
print(minors)
H2=sp.expand(s*t*sum(m**2 for m in minors.values()))
print('H2 =',sp.factor(H2))
rhs=(s*t+1)**2+(t*A)**2+(s*B)**2+(A*B-1)**2-1
print('identity with C^2=1:',sp.simplify(H2.subs(C,1)-rhs), sp.simplify(H2.subs(C,-1)-rhs))
# also via det(ZaZa^T+ZbZb^T)
Za=M[:,:2]; Zb=M[:,2:]
print('(17) form diff:',sp.simplify(s*t*(Za*Za.T+Zb*Zb.T).det()-H2))
print('detZa, detZb:',sp.simplify(Za.det()),sp.simplify(Zb.det()))
# Plucker check generic 2x4
a=sp.Matrix(2,4,sp.symbols('m0:8')); p=lambda i,j:a[:,[i,j]].det()
print('Plucker:',sp.expand(p(0,1)*p(2,3)-p(0,2)*p(1,3)+p(0,3)*p(1,2)))
# increments small table
for n in range(4,9):
    ss,tt=2,n-2
    vals=sorted({(tt*x)**2+(ss*y)**2+(x*y-1)**2-1 for x in range(-4,5) for y in range(-4,5)})
    print(n,vals[:5], [(x,y) for x in range(-4,5) for y in range(-4,5) if (tt*x)**2+(ss*y)**2+(x*y-1)**2-1==4])
