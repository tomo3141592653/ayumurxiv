"""突き合わせ（浮動小数、証明には使わない）: 鎖を延ばす前の表で
Σ_{K≤t≤T} (行_4(t) − 1) log(1 + 1/t)  と  ε₀ log((T+1)/K) + γ(1 + ε₀) + A′(0)  を比べる（Proposition K.11 の変換の検算）。
使い方: python v18_k_table_mellin.py EPS0 APRIME   （v18_k_table.py check の出力の値を渡す）"""
import sys, math, numpy as np, v18_k_table as kt
e0=float(sys.argv[1]); Ap=float(sys.argv[2])
m,Q=kt.load(); D=np.zeros((kt.NL,Q+2),dtype=np.int64); D[:,1:]=m[:,1:]-m[:,:-1]
qs=np.nonzero(np.abs(D).sum(0))[0]
A=0; M0=1; BLK=1<<22; tot=0.0; marks=[10**4,10**5,10**6,4*10**6,16*10**6]; mi=0
while mi<len(marks):
    M1=M0+BLK
    a=A+np.cumsum(kt.sieve(D,qs,[4],M0,M1)[4]); A=int(a[-1])
    t=np.arange(M0,M1); r=a/kt.ONE-1; w=np.log1p(1.0/t); w[t<kt.K]=0
    c=np.cumsum(r*w)
    while mi<len(marks) and marks[mi]<M1:
        T=marks[mi]; s=tot+c[T-M0]
        print(f"T = {T}: sum = {s:.9f}  formula = {e0*math.log((T+1)/kt.K)+0.5772156649015329*(1+e0)+Ap:.9f}  diff = {s-(e0*math.log((T+1)/kt.K)+0.5772156649015329*(1+e0)+Ap):+.2e}")
        mi+=1
    tot+=c[-1]; M0=M1
