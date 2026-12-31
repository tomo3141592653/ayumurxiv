# Theorem K の (T4)・(T5) と B_k の独立な再計算（第19版の査読で codex が書いたもの、第20版で照合に使用）。付属ファイルの置き場で python3 v20_k_check_independent.py（mpmath、約3秒）
from fractions import Fraction as F
from mpmath import iv

iv.prec = 150
I, log = iv.mpf, iv.log

def ends(x):
    return tuple((-1)**s * F(m) * F(2)**e for s, m, e, _ in x._mpi_)

def box(x, n):
    a, b = ends(x)
    print((a*10**n).__floor__(), (b*10**n).__ceil__())

def rat(a):
    return I(a.numerator) / a.denominator

P = [2, 3, 5, 7]
W = [{} for _ in range(5)]
for line in open("v18_k_table_K4.txt"):
    if not line.strip() or line.startswith("#"):
        continue
    i, q, m = map(int, line.split())
    assert 0 <= i < 5 and q >= 4 and 0 < m <= 2**31 and q not in W[i]
    W[i][q] = m

H, J, V0 = [], [], []
for w in W:
    h = j = I(0)
    for q, m in w.items():
        l = log(I(q+1)/q)
        h += I(m)*l/2**30
        j -= I(m)*l*(log(I(q+1)/4) + log(I(q)/4))/2**31
    H.append(h)
    J.append(j)
    V0.append(F(sum(q*abs(w.get(q,0) - w.get(q-1,0))
                    for q in w.keys() | {q+1 for q in w}), 2**30))

beta = [next((i for i,p in enumerate(P) if u % p == 0), 4)
        for u in range(1, 211)]
B = [248, 9082, 77958, 162921, 52712858]
for k in range(5):
    L, V, Ap = I(-1), F(0), I(0)
    for i in range(k+1):
        hits = [int(min(k,v) == i) for v in beta]
        a = F(sum(hits), 210)
        r = [F(0)]
        for z in hits:
            r.append(r[-1] + z - a)
        V += (max(r) - min(x-a for x in r[:-1]))*V0[i]
        L += rat(a)*H[i]
        if k == 4:
            g = sum(log(p)/(p-1) for p in P[:i])
            if i < 4:
                g -= log(P[i])
            Ap += rat(a)*(g*H[i] + J[i])
    u, v = ends(L)
    assert V//v == V//u == B[k]-1
    assert u*B[k] > V
    box(rat(V)/L, 6)

box(L, 18)
box(Ap, 18)
box(rat(F("0.0039189")/F("0.000108893450058169"))*L, 14)
box(rat(V)/(4*L), 6)

# γ は調和数の Euler–Maclaurin 展開で挟む。
# -1/(120 n^4) で止めた γ の下界に対し、誤差は 0 から 1/(252 n^6)。
n = 1024
harm = sum(F(1,i) for i in range(1,n+1))
g = rat(harm - F(1,2*n) + F(1,12*n**2) - F(1,120*n**4)) - log(n)
gam = g + I([0,1])/(252*n**6)
box(gam+Ap, 16)

c = (gam + Ap + L*(log(2) - I("28.01139") + gam)
     - log(I(6)/5)/30 - I(79)*log(I(12)/11)/4620)
box(c, 16)
assert ends(c)[0] > F("0.0470262")
assert ends(c)[1] < F("0.0470262804")

tight = c + L*rat(F("28.01139") - F("28.0112170") - F("0.0001625"))
box(tight, 16)
assert ends(tight)[0] > F("0.0470262804")
