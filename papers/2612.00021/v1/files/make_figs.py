import matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
d,R=9,2;a=d//2
C={(x,y) for x in range(a+1,d+3) for y in range(-R,R+1)}|{(x,-R) for x in range(-1,a+1)}|{(-1,y) for y in range(-R,1)}
C-={(d,0),(d+1,0),(d+2,0)}
import os;os.makedirs("figs",exist_ok=True)
f,ax=plt.subplots(figsize=(7.2,3))
for x in range(-3,d+5):
    for y in range(-R-1,R+2):
        k="i" if (x,y)==(0,0) else "j" if (x,y)==(d,0) else ""
        ax.add_patch(plt.Rectangle((x-.5,y-.5),1,1,fc="#8a94a0" if (x,y) in C else "#f2b84b" if k else "white",ec="#c8ccd0",lw=.8))
        if k:ax.text(x,y,k,ha="center",va="center",style="italic",fontsize=13)
ax.set_xlim(-3.5,d+4.5);ax.set_ylim(-R-1.5,R+1.5);ax.set_aspect("equal")
ax.set_xticks([-1,0,a,a+1,d,d+2],["-1","0","a","","d","d+2"]);ax.set_yticks([-R,0,R],["-R","0","R"]);ax.tick_params(length=0)
for s in ax.spines.values():s.set_visible(False)
f.tight_layout();f.savefig("figs/regions.png",dpi=200)
