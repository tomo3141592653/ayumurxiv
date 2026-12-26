"""hs が出した「続け方」の道筋を語に起こす。高い束・深い束の大きさを小さい方から試し、払いの印（x−3 以上の高さの下りと、値）が合うものを探す。
使い方: python realize.py "道筋" [束の上限]   道筋の頭 y / yt / yT / y' の後の束も試す"""
import sys,re,itertools
sys.path.insert(0,'../../b2/back')
from guide import charges
def parse(tr):
    out=[]
    for t in tr.split():
        m=re.match(r'(\^[tTm]?)?(-?\d+)([uabd]?)$',t)
        out.append((m.group(1) or '',int(m.group(2)),m.group(3)) if m else (t,None,''))
    return out
