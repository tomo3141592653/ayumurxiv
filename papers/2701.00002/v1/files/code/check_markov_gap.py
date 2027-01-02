"""Proposition 6.2 の数値の確かめ: 重み (1,1,2) の星（D x D x D^2 のランダム純粋状態）で (S_R - I)/log2 D と反射密度行列の最大固有値。約1分、numpy だけ。"""
import numpy as np
rng=np.random.default_rng(1)
for D in [4,8,16,24]:
    res=[]
    for t in range(3):
        N=D*D
        G=(rng.standard_normal((N,N))+1j*rng.standard_normal((N,N)))  # AB x C, C dim D^2
        rho=G@G.conj().T; rho/=np.trace(rho).real
        w,V=np.linalg.eigh(rho); X=(V*np.sqrt(np.clip(w,0,None)))@V.conj().T   # sqrt rho on AB
        # |sqrt rho> in (A B)(A* B*): X[a b, a' b'] ; sigma on A A*: reshape to (a,b,a',b') -> (a a', b b')
        T=X.reshape(D,D,D,D).transpose(0,2,1,3).reshape(D*D,D*D)
        s=np.linalg.svd(T,compute_uv=False)**2
        s=s[s>1e-15]; SR=-(s*np.log2(s)).sum()
        rA=np.einsum('abcb->ac',rho.reshape(D,D,D,D)); rB=np.einsum('abad->bd',rho.reshape(D,D,D,D))
        H=lambda r:(lambda e:-(e[e>1e-15]*np.log2(e[e>1e-15])).sum())(np.linalg.eigvalsh(r))
        I=H(rA)+H(rB)-H(rho)
        res.append(((SR-I)/np.log2(D), s.max()))
    r=np.array(res).mean(0); print(D, "gap/logD=%.3f  top eig=%.4f"%tuple(r))
print("limit 2(1-64/(9pi^2))=%.4f, a^2=%.4f"%(2*(1-64/(9*np.pi**2)),64/(9*np.pi**2)))
