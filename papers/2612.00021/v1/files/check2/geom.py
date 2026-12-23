def comp(S,diag=False):
    S=set(S);n=0
    while S:
        n+=1;st=[S.pop()]
        while st:
            x,y=st.pop()
            for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                if q in S:S.remove(q);st.append(q)
    return n
bad=0;cnt=0
for d in range(3,16):
  for R in range(1,7):
    a=d//2;Q={(x,y) for x in range(a+1,d+3) for y in range(-R,R+1)}
    b={(x,-R) for x in range(-1,a+1)}|{(-1,y) for y in range(-R,1)}
    C=(Q|b)-{(d+1,0),(d+2,0),(d,0)};i=(0,0);j=(d,0)
    assert i not in C
    for D in (C,C|{i},C|{j},C|{i,j}):
        box={(x,y) for x in range(-3,d+5) for y in range(-R-2,R+3)}
        ok=comp(D)==1 and comp(box-D)==1
        for (x,y) in box:
            s=[(x,y) in D,(x+1,y) in D,(x,y+1) in D,(x+1,y+1) in D]
            if s in([1,0,0,1],[0,1,1,0]):ok=False
        cnt+=1;bad+=not ok
print("geom",cnt,"bad",bad)
