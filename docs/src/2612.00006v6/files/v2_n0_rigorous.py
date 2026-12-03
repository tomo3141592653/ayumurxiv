"""補題 I の超過 ε₀Z_N が c₁/log n より小さくなる n₀ を、区間演算で確かめる。
記号: L = log n、ρ(L) = L/(16 log L) = log P∗(n)。r_N = R₁e^{(N−1)h}、P_N = ⌈e^{r_N}⌉ ≤ e^{r_N} + 1 なので
  ρ(L) ≥ r_N + e^{−r_N}  ⇒  P_N ≤ P∗(n)  ⇒  N(n) ≥ N  ⇒  Z_{N(n)} ≤ Z_N。
Λ_N := ρ の逆で ρ(Λ_N) = r_N + e^{−r_N}（ρ は L ≥ e で増える）。L ∈ [Λ_N, Λ_{N+1}) では ε₀Z_{N(n)}L ≤ ε₀Z_N Λ_{N+1} =: g(N)。
N ≥ 291 では g(N+1)/g(N) = e^{−1.3h}·Λ_{N+2}/Λ_{N+1}。ρ(Λ_{N+2})/ρ(Λ_{N+1}) ≤ e^h(1 + δ)（δ は e^{−r} の分）で、
Λ_{N+2}/Λ_{N+1} = (ρ比)·(log Λ_{N+2}/log Λ_{N+1})。この比を各 N で区間演算で確かめる代わりに、N₀ から N₁ まで直接 g を計算し、
N ≥ N₁ では log Λ_{N+2}/log Λ_{N+1} ≤ 1 + 2h/log Λ_{N₁} を使って比 < 1 を示す。
使い方: python v2_n0_rigorous.py c₁
# no-test: 探索用
"""
import sys
from mpmath import iv, mpf
iv.dps = 40
c1 = iv.mpf(sys.argv[1])
eps0 = iv.mpf('1.0890e-4')                     # ε₀ の上限（Phal–Gemini 命題 7.1(iii)）
h = iv.mpf(1) / 100
R1 = iv.log(iv.mpf(5) * 10**8)
def r(N): return R1 * iv.exp((N - 1) * h)
def Bstar(N): return iv.mpf(117) / 100 * min(N, 290) + iv.mpf(13) / 10 * max(0, N - 290)
def Z(N): return iv.exp(-h * Bstar(N))
def rho(L): return L / (16 * iv.log(L))
def Lam(N):
    # ρ(L) = target の解を、端点が確かに挟むように二分法で（上端を返す: g の上限に使う、下端は n₀ に使う）
    t = r(N) + iv.exp(-r(N))
    lo, hi = mpf(10), mpf(10) ** 30
    for _ in range(300):
        mid = (lo + hi) / 2
        v = rho(iv.mpf(mid))
        if v.b < t.a: lo = mid
        elif v.a > t.b: hi = mid
        else: break
    # ρ(lo) < t ≤ ρ(hi) を保ったまま幅を詰める
    for _ in range(200):
        mid = (lo + hi) / 2
        if rho(iv.mpf(mid)).b < t.a: lo = mid
        else: hi = mid
    return lo, hi
def g(N): return eps0 * Z(N) * iv.mpf(Lam(N + 1)[1])
N0 = None
for N in range(291, 4000):
    if g(N).b < c1.a:
        N0 = N; break
print(f"c₁ = {sys.argv[1]}: g(N) < c₁ になる最初の N（≥ 291）は {N0}、g = {g(N0)}")
N1 = N0 + 200
bad = [N for N in range(N0, N1) if not g(N).b < c1.a]
print(f"N = {N0}..{N1 - 1} で g(N) < c₁ を直接確認: 反例 {bad[:5]}")
# N ≥ N1 の単調性: g(N+1)/g(N) = e^{−1.3h}·Λ_{N+2}/Λ_{N+1}、ρ(Λ_{N+2})/ρ(Λ_{N+1}) ≤ e^h·(1 + e^{−r})/(1) 程度、
# Λ の比 = ρ の比 × (log Λ_{N+2}/log Λ_{N+1})。log Λ は N について増え、増分は log(ρ比·log比) ≤ h + 0.001 なので
# log Λ_{N+2}/log Λ_{N+1} ≤ 1 + (h + 0.001)/log Λ_{N1}。
lL = iv.log(iv.mpf(Lam(N1)[0]))
ratio = iv.exp(-iv.mpf(13) / 10 * h) * iv.exp(h) * (1 + iv.exp(-r(N1))) * (1 + (h + iv.mpf('0.001')) / lL) * (1 + iv.mpf('0.001'))
print(f"N ≥ {N1} での g(N+1)/g(N) の上限 {ratio}（< 1 なら g は減り続ける）")
L0 = Lam(N0)[0]
print(f"→ log n ≥ Λ_{N0} ≈ {iv.mpf(L0)}（下端）で ε₀Z_{{N(n)}} < c₁/log n。n₀ = exp({float(L0):.4e})")
