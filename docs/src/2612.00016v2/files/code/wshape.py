"""W′ の形（s′ から d−1 までの高さを L 番号で、例 "1 2 3 4 3 2 1 2 1"）を与えると、各下りについて
A で払う上り・W′ の中の証人（内側の証人）の有無・s′ より前に証人を置くときの和 S（Σ_{[w,s′)} (u−L_{h+2}) = −S）を出す。
L 番号: L_k = x − k（大きいほど低い）。"""
import sys
H=[int(v) for v in sys.argv[1].split()]   # H[0] は s′
n=len(H)
for t in range(n-1):
    if H[t+1]!=H[t]+1: continue          # 下り（L が増える）
    h=H[t]
    # 戻りの上り: t の後で最初に L_{h+1} から L_h へ上る時刻 r（u(r)=L_{h+1}, u(r+1)=L_h）
    r=next((q for q in range(t+1,n-1) if H[q]==h+1 and H[q+1]==h),None)
    if r is None: print(f"下り t={t} L{h}: W′ の中で戻らない"); continue
    base=h+2                               # 証人の高さ L_{h+2}
    val=lambda q: base-H[q]                # u − L_base = base − k
    inner=[s for s in range(t+1,r) if H[s]==base and sum(val(q) for q in range(s,r))==-1]
    S=-(-1-sum(val(q) for q in range(0,r)))   # Σ_{[w,s′)} = −1 − Σ_{[s′,r)}
    print(f"下り t={t} L{h}→L{h+1}: 戻り r={r}, 証人の高さ L{base}, 内側の証人 {inner if inner else 'なし'}, s′ より前なら和 −{S}")
