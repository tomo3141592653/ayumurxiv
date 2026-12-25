"""手元の語から、REQ ⊂ T_1 かつ FORB ∩ T_1 = ∅ の組を prover_guide の入力にする。払いは b2/back/guide.py の charges（定義どおり）。
使い方: python guide.py REQ FORB 最大語数 語のファイル… | sort -u | ./prover_guide REQ FORB 1 [- - 床]"""
import sys,re,random
sys.path.insert(0,'../../b2/back')
from guide import charges
P=lambda s:[] if s=='-' else [int(a) for a in s.split(',')]
R,F=P(sys.argv[1]),P(sys.argv[2]); ws=set()
for f in sys.argv[4:]:
    for m in re.finditer(r'(?<![+\-])[+\-]{12,900}(?![+\-])',open(f,errors='ignore').read()): ws.add(m.group(0))
ws=sorted(ws); random.Random(1).shuffle(ws)
for w in ws[:int(sys.argv[3])]:
    h=m=0
    for c in w: h+=1 if c=='+' else -1; m=max(m,h)
    w+='+'*(m-h+12); u,k=charges(w)
    T={u[i] for i in range(len(w)) if k[i]=='d' and w[i+1]=='+'}
    for x in T:
        if all(x+r in T for r in R) and not any(x+r in T for r in F): print(x,w,k)
