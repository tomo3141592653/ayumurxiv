import matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
P=[(0,0),(1,0),(1,1),(0,1),(0,2),(1,2)]                       # snake order, (row, column)
R=[("$A\\cap B$",(1,0,1,1,0,0)),("$A$",(1,1,1,1,0,0)),("$B$",(1,0,1,1,0,1)),("$A\\cup B$",(1,1,1,1,0,1))]
f,ax=plt.subplots(1,4,figsize=(9.6,2.75))
for a,(name,X) in zip(ax,R):
    for (r,c),x in zip(P,X):a.add_patch(plt.Rectangle((c-.5,-r-.5),1,1,fc="#f2c879" if x else "white",ec="#9aa3ad",lw=1))
    pts=[(-1,0)]+[(c,-r) for r,c in P]+[(3,-1)];q=(0,)+X+(0,);n=0
    for k in range(7):
        ch=q[k]!=q[k+1];n+=ch;a.plot(*zip(pts[k],pts[k+1]),color="#b3261e" if ch else "#3b4a5a",lw=3.2 if ch else 1.5,ls="-" if ch else (0,(2,1.5)),zorder=2)
    for k,(x,y) in enumerate(pts[1:-1]):a.plot(x,y,"o",ms=5,color="#1f2933",zorder=3);a.text(x+.13,y+.17,f"$v_{k+1}$",fontsize=9)
    a.set_xlim(-1.15,3.15);a.set_ylim(-1.65,.65);a.set_aspect("equal");a.axis("off");a.set_title(f"{name}: {n} changes",fontsize=11)
f.tight_layout();f.savefig("../figs/snake.png",dpi=200)
