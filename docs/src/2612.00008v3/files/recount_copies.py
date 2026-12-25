"""2612.00008 の数を、写しの入れ方を変えて数え直す。入力は v2/files の versions.csv・versions_monkey_ext.csv・clusters.json だけ。
  python3 recount.py <v2/files のフォルダ>
三つの入れ方:
  表のまま  … surface_match の付いた版を写しとする（論文の定義）
  8語       … 連続8語以上が同じ版を写しとする。印の付いた5版を外し（一致4〜7語）、印の無い3版を M2003Gro の写しに入れる（8〜11語）
  8語+G     … さらに M2003Gro を M1999Gar（Gardner 1999）の写しに入れる（"Start with a cage … a banana on a string" 16語）
"""
import csv, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
D=Path(sys.argv[1]); cl=json.loads((D/"clusters.json").read_text())
main=list(csv.DictReader(open(D/"versions.csv",encoding="utf-8"))); ext=list(csv.DictReader(open(D/"versions_monkey_ext.csv",encoding="utf-8")))
rows=main+ext; by={r["vid"]:r for r in rows}; EXT={r["vid"] for r in ext}
NAME={"Scripture1895":"F1895","Scott":"F1903S","Scott1903":"F1903S","Peloubet1897":"F1897P","RockProducts1912":"F1912R","Hygeia1929":"F1929H","Kirkpatrick1909":"F1909K","Cyclopedia1911":"F1911","SST1934":"F1934","PetroleumWeek1959":"F1959PW","PRJ1951":"F1951"}
OUT=["F1932K","M2006Bae","M2011The","M2010Syn","E2002Sa"]; IN=["M2002Wil","M2003Gar","M2008War"]
def codes(r,merge=True):
    c=cl.get(r["story"],{}) if merge else {}; o=defaultdict(set)
    for d in filter(None,r["details"].split(";")):
        k,_,v=d.removesuffix("@own").partition("=")
        if v:o[k].add(c.get(k,{}).get(v,v))
    return o
base={}; byid=set(); unm=[]
for r in rows:
    if not r["surface_match"].strip(): continue
    P=[]
    for i,p in enumerate(r["surface_match"].split(";")):
        k=re.split(r"[:(（]",p.strip())[0].strip()
        if k in by:
            P.append(k)
            if i==0: byid.add(r["vid"])
        elif k in NAME:P.append(NAME[k])
        else: unm.append((r["vid"],k))
    base[r["vid"]]=P
if unm: print("表に無い元:",unm)
A=dict(base); B={v:p for v,p in A.items() if v not in OUT}; B.update({v:["M2003Gro"] for v in IN}); C=dict(B); C["M2003Gro"]=["M1999Gar"]
S={"表のまま":A,"8語":B,"8語+G":C}
def clusters(cp,ids):
    par={r["vid"]:r["vid"] for r in rows}
    def f(x):
        while par[x]!=x:x=par[x]
        return x
    for v,ps in cp.items():
        for p in ps:
            a,b=f(v),f(p)
            if a!=b: par[max(a,b,key=lambda q:(int(by[q]["year"]),q==v))]=min(a,b,key=lambda q:(int(by[q]["year"]),q==v))
    g=defaultdict(list)
    for r in rows:
        if r["vid"] in ids: g[f(r["vid"])].append(r)
    return g
def vote(m,s):
    c=Counter();first={}
    for r in sorted(m,key=lambda r:int(r["year"])):
        for v in codes(r)[s]: c[v]+=1; first.setdefault(v,int(r["year"]))
    return min(c,key=lambda v:(-c[v],first[v])) if c else None
MAIN={r["vid"] for r in main}; ALL=set(by)
print("== A. 4匹・5匹の囲い（値は clusters.json でまとめる。かたまりの値は多数決、同数は早い版）")
r58=[r for r in main if r["story"]=="monkey"]
raw={q:Counter("/".join(codes(r,0)["M_enclosure"]) or "見えない" for r in r58 if q in codes(r)["M_number"]) for q in "45"}; print(" 版",{q:dict(c) for q,c in raw.items()})
for nm,cp in S.items():
    for lab,ids in(("58版",MAIN),("86版",ALL)):
        g=[m for m in clusters(cp,ids).values() if m[0]["story"]=="monkey"]
        t={q:dict(Counter(str(vote(m,"M_enclosure")) for m in g if vote(m,"M_number")==q)) for q in "45"}
        print(" 文",nm,lab,len(g),t, "| 4匹の文:",[m[0]["vid"] for m in g if vote(m,"M_number")=="4"] if lab=="58版" else "", "| 5匹の檻:",[m[0]["vid"] for m in g if vote(m,"M_number")=="5" and vote(m,"M_enclosure")=="cage"] if lab=="58版" else "")
print("== B. 写しは元の値を保つか（両方に見える枠）")
def pair(v,p):
    a,b=codes(by[p]),codes(by[v]); sh=sorted(set(a)&set(b)); return len(sh),[f"{k}:{'/'.join(a[k])}→{'/'.join(b[k])}" for k in sh if a[k]!=b[k]]
def fid(cp,vids,quiet=False):
    n=k=0;D=[]
    for v in vids:
        s,d=pair(v,cp[v][0])
        if v=="E2003Co": s-=1; d=[]   # 子象と大人の重さ。論文と同じく外す
        n+=s;k+=s-len(d);D+=[(v,x) for x in d]
    return k,n,round(100*k/n,1),D
ids=[v for v in A if v in byid and v in MAIN]
print(" 論文の数（元が番号で書かれた写し）",fid(A,ids))
for v in OUT: print("   外す版",v,"番号の元" if v in byid else "名前の元（138/143 に入っていない）",pair(v,A[v][0]))
for v in IN: print("   入れる版",v,"← M2003Gro",pair(v,"M2003Gro"),"← M1999Gar",pair(v,"M1999Gar"),"← M2003Uns",pair(v,"M2003Uns"))
print("   入れる版 M2003Gro ← M1999Gar",pair("M2003Gro","M1999Gar"))
idsB=[v for v in ids if v not in OUT]
print(" 5版を外す",fid(A,idsB)); print(" 3版を入れる",fid({**A,**B},ids+IN)); print(" 両方",fid(B,idsB+IN)); print(" 両方+Gro",fid(C,idsB+IN+["M2003Gro"]))
nm_=[v for v in A if v not in byid and v in MAIN]
print(" 元が名前で書かれたカエルの写し",len(nm_),fid(A,nm_)); print(" 番号+名前",fid(A,ids+nm_)); e=[v for v in A if v in EXT]; print(" 追加28版の写し",len(e),fid(A,e)); print(" 全部の写し",len(A),fid(A,list(A)))
c=Counter();
for v in ids: c[A[v][0]]+=pair(v,A[v][0])[0]
print(" 143（+子象1）の内訳、元の版ごと",c.most_common())
for x in("M2003Gro",): i2=[v for v in ids if A[v][0]!=x]; print("  M2003Gro の写しを除く",fid(A,i2),"M2003Gro の写し",len(ids)-len(i2),fid(A,[v for v in ids if A[v][0]==x]))
# 同じ元の写しを1つに（枠ごとに、写しの多数決の値が元と同じか）
def coll(cp,vids):
    g=defaultdict(list)
    for v in vids:g[cp[v][0]].append(by[v])
    n=k=0
    for p,m in g.items():
        for s,a in codes(by[p]).items():
            if p=="E1988Co" and s=="E_weight": continue
            x=vote(m,s)
            if a and x: n+=1;k+=x in a
    return k,n,round(100*k/n,1),len(g)
print(" 元が同じ写しを1つにまとめる",coll(A,ids))
print("== C. 表1のサルの値（言い直しの版数 / その枠を埋めた言い直し）")
def recur(cp,ids,fnd=("M1994Ham","M1999Gar")):
    kn=defaultdict(set); [kn[k].update(v) for f in fnd for k,v in codes(by[f]).items()]
    rt=[by[v] for v in ids if by[v]["story"]=="monkey" and v not in fnd and v not in cp]
    o={}
    for s,v in(("M_reaction","attack"),("M_experimenter","researchers"),("M_apparatus","ladder"),("M_punish","hose"),("M_punish_target","others")):
        f=[r for r in rt if codes(r)[s]]; h=[r["vid"] for r in f if v in codes(r)[s]]; o[v]=(len(h),len(f),h if len(h)<5 else "")
    return len(rt),o
for nm,cp in S.items():
    for lab,i in(("58版",MAIN),("86版",ALL)): print(" ",nm,lab,recur(cp,sorted(i)))
print("== D. §3.3 の写しと言い直しの比べ（58版、首位の値の割合。元の2版は言い直しに入る/入らない）")
for nm,cp in S.items():
    for s in("M_punish","M_apparatus","M_punish_target","M_reaction","M_number","M_experimenter","M_enclosure"):
        q=[]
        for rs in([r for r in r58 if r["vid"] in cp],[r for r in r58 if r["vid"] not in cp and r["vid"] not in("M1994Ham","M1999Gar")]):
            t=Counter(v for r in rs for v in codes(r)[s]); n=sum(t.values()); v,k=t.most_common(1)[0]; q.append(f"{v} {k}/{n}={100*k/n:.0f}%")
        print("  ",nm,s,"写し",q[0],"言い直し",q[1])
print("== E. 出典の書き方×写し（58版）")
for nm,cp in S.items(): print("  ",nm,{a:(sum(r["vid"] in cp for r in r58 if r["attribution"]==a),sum(r["attribution"]==a for r in r58)) for a in("named","same_author","generic","first_person","none","unseen")})
print("== F. ゾウの重さ・場所・杭、写しをまとめて")
for s in("E_weight","E_place","E_stake_size"):
    print("  ",s,[(r["vid"],"/".join(codes(r)[s]),"写し←"+A[r["vid"]][0] if r["vid"] in A else "") for r in main if r["story"]=="elephant" and codes(r)[s]])
print("  ゾウの枠名",sorted({k for r in main if r["story"]=="elephant" for k in codes(r)}))
print("== G. カエル: 写しで数えている数")
for s in("F_rate","F_time"): print("  ",s,"写し",[r["vid"] for r in main if codes(r)[s] and r["vid"] in A],"他",[r["vid"] for r in main if codes(r)[s] and r["vid"] not in A])
print("== H. 文の数",{nm:{s:sum(m[0]["story"]==s for m in clusters(cp,ALL).values()) for s in("frog","monkey","elephant")} for nm,cp in S.items()})
print("== I. 足し（表のまま+Gro、印の元を Gardner にした場合、8語以上を決まり文句も含めて全部つなぐ場合）")
AG=dict(A); AG["M2003Gro"]=["M1999Gar"]
def enc(cp):
    g=[m for m in clusters(cp,MAIN).values() if m[0]["story"]=="monkey"]
    return {q:dict(Counter(str(vote(m,"M_enclosure")) for m in g if vote(m,"M_number")==q)) for q in "45"}
print("  表のまま+Gro",enc(AG),recur(AG,sorted(MAIN))[1]["others"],recur(AG,sorted(ALL))[1]["others"],fid(AG,ids+["M2003Gro"])[:3])
G3={v:["M1999Gar"] for v in IN}; X={**A,**B,**G3}
print("  Gardner を元に: 3版を入れる",fid(X,ids+IN)[:3],"両方",fid(X,idsB+IN)[:3],"両方+Gro",fid({**X,"M2003Gro":["M1999Gar"]},idsB+IN+["M2003Gro"])[:3])
M=dict(C)
for a,b in(("M2005Bur","M2002Wil"),("M2009Cha","M2005Bur"),("M2011Lev","M2007The"),("M2011Lev","M2010Val"),("M2010Par","MX2005Mic"),("M2010Kee","MX2004Ben"),("M2002Hol","M2001Ann")): M[a]=M.get(a,[])+[b]
print("  機械で全部つなぐ",enc(M))
for nm,cp in S.items(): print("  言い直しの階段",nm,[r["vid"] for r in r58 if r["vid"] not in cp and r["vid"] not in("M1994Ham","M1999Gar") and "stairs" in codes(r)["M_apparatus"]])
print("  4匹の文の装置",[(m[0]["vid"],vote(m,"M_apparatus")) for m in clusters(A,MAIN).values() if vote(m,"M_number")=="4"])
print("  外す5版の本文の状態",[(v,by[v]["text"]) for v in OUT])
