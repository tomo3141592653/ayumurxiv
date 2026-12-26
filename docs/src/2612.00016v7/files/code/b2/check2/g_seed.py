"""手元の語の (x, x+g) の組を ./back_guide の入力にする。g=0 は (S)。g=1 は d_x が d_y の後になりうるので扱わない。間の高さと（g≥1 なら）x−1 は T_1 でない組だけ。
払いはここで定義どおりに計算する（back.cpp や fast_inspect.py と別の実装）: A = 直前の q+1 からの下り、無ければ B = 一番早い証人からの窓の最初の q−1 からの下り。
使い方: python guide.py 最大語数 語のファイル… | ./back_guide"""
import sys, re, random
def charges(w):
    u=[0]
    for c in w: u.append(u[-1]+(1 if c=='+' else -1))
    n=len(w); P=[0]
    for i in range(n): P.append(P[-1]+u[i])
    at={}; last={}; A=set(); B=set()
    for t in range(n):
        q=u[t]; at.setdefault(q,[]).append(t)
        if w[t]=='-': last[q]=t; continue
        L=q-1; s=next((s for s in at.get(L,()) if P[t]-P[s]-L*(t-s)==-1),None)
        if s is None: continue
        if q+1 in last: A.add(last[q+1])
        else: B.add(next(i for i in at[L] if i>=s and w[i]=='-'))
    k=''.join('.' if w[i]=='+' else 'uabd'[(i in A)+2*(i in B)] for i in range(n))
    return u,k
def main():
    ws=set()
    for f in sys.argv[2:]:
        for m in re.finditer(r'(?<![+\-])[+\-]{12,900}(?![+\-])', open(f,errors='ignore').read()): ws.add(m.group(0))
    ws=sorted(ws); random.Random(20261222).shuffle(ws)
    for w in ws[:int(sys.argv[1])]:
        h=m=0
        for c in w: h+=1 if c=='+' else -1; m=max(m,h)
        w+='+'*(m-h+12); u,k=charges(w)
        T1={u[i] for i in range(len(w)) if k[i]=='d' and w[i+1]=='+'}
        for x in T1:
            for g in range(0,5):
                if x+g in T1 and not any(x+j in T1 for j in range(1,g)) and not (g and x-1 in T1) and g!=1: print(g,x,w,k)
if __name__ == "__main__": main()
