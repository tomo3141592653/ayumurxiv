"""ファイルの語から指定の順序（M・O・R）の組を持つものを書き出す。python ordseeds.py R 出力 ファイル…"""
from common import *
o=sys.argv[1]; ws=set()
for f in sys.argv[3:]: ws|={l.split()[-1] for l in open(f) if l.strip()}
r=[w for w in sorted(ws) if set(w)<=set("+-") and any(p[2]==o for p in pairs(w))]
open(sys.argv[2],"w").write("\n".join(r)+"\n"); print(o,len(r),"/",len(ws))
