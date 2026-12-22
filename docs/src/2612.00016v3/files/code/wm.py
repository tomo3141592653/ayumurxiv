"""agy の語の族 w_m（高さ ≥2 の上りはすべて証人あり、最後に初めて高さ m）を作る。python3 wm.py m"""
import sys
def walk(w):
    u=[0]
    for c in w: u.append(u[-1]+(1 if c=='+' else -1))
    return u
w="+-++"
for m in range(2,int(sys.argv[1])):
    u=walk(w); P=0; best=0
    for j in range(len(w)):
        if u[j]==1 and w[j]=='+': best=max(best,P)
        P+=u[j]
    w="+"+"-+"*(1+best)+w
print(w)
