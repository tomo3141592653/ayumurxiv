"""第5版 §5.4 の数。python3 variants.py（witness9.py と同じフォルダで）"""
from witness9 import *
weak=[f if f[0]!="B3" else ("B3",(0,3),(-1,1,2),-5,2,6) for f in F9]
a9=("a9",(-2,0,1),(-1,),-5,0,9); b9=("b9",(-3,0,1),(-1,-2),-5,0,9)
show("(B_3) を x−1 ∉ S のときだけ使う9本",weak)
show("それに (a9) を足す",weak+[a9])
show("(b10) の代わりに (B_1^{-3}) ≥ 9",[f for f in F9 if f[0]!="b10"]+[b9])
show("(q11) の代わりに (a9)",[f for f in F9 if f[0]!="q11"]+[a9])
