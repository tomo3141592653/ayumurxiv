"""n = Qt − 1 のとき、t で平均した g(⌊(Qt−1)/k⌋) が ∏_{p∤a}(1−p^-2)·(1/b)Σ_{1≤j≤b} h_S(j) と一致するか。"""
import math
def g_of(m):
    r=1.0; x=m; p=2
    while p*p<=x:
        if x%p==0:
            r*=1-1/p
            while x%p==0: x//=p
        p+=1
    if x>1: r*=1-1/x
    return r
def primes_of(n):
    s=set(); p=2
    while p*p<=n:
        while n%p==0: s.add(p); n//=p
        p+=1
    if n>1: s.add(n)
    return s
for Q,k in [(12,8),(30,4),(60,7),(36,10),(210,9),(8,3),(720,25),(30,30),(60,1)]:
    gg=math.gcd(Q,k); a,b=Q//gg,k//gg; S=primes_of(a)
    hS=lambda j: math.prod(1-1/p for p in S if j%p==0)
    muS=math.prod(1-1/p**2 for p in S)
    formula=(6/math.pi**2)/muS*sum(hS(j) for j in range(1,b+1))/b
    n_t=200000
    avg=sum(g_of((Q*t-1)//k) for t in range(1,n_t+1))/n_t
    print(f"Q={Q} k={k} a/b={a}/{b}  formula={formula:.5f} brute={avg:.5f} diff={avg-formula:+.5f}")
