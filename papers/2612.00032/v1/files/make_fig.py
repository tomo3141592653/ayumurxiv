"""Figure 1: the closed set S of Theorem 1 on the periodic lattice 4x3x4 (one period in z; the plane z=0 is drawn again at z=4)."""
import numpy as np,matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from lat import *
L=(4,3,4);S=add_boundary(plane(L),tube(L),L)
def quad(p,z0=None):
    x,i,j=p;a=np.array(x,float)
    if z0 is not None:a[2]=z0
    if a[1]==2:a[1]=-1                       # draw the row y=2 at y=-1 (periodic), next to the tube
    e=np.eye(3);return [a,a+e[i],a+e[i]+e[j],a+e[j]]
path=[((0,2,0),0,1),((0,0,0),0,2),((0,0,1),0,2),((1,0,1),0,2),((1,0,2),0,2),((1,0,3),0,2),((1,2,0),0,1)]
fig=plt.figure(figsize=(6.4,6.2));ax=fig.add_subplot(111,projection="3d")
def add(qs,fc,ec,al,lw=.6):
    ax.add_collection3d(Poly3DCollection(qs,facecolors=fc,edgecolors=ec,alpha=al,linewidths=lw))
pl=[p for p in S if p[1:]==(0,1) and p[0][2]==0]
add([quad(p) for p in pl if p not in path],"#9fb4c8","#44566b",.55)
add([quad(p,4) for p in pl],"#9fb4c8","#44566b",.22)                      # the same plane, one period higher
tb=[p for p in S if p not in pl]
add([quad(p) for p in tb if p not in path],"#e8c07a","#7a5a1c",.45)
add([quad(p) for p in path[:-1]],"#d9534f","#7a1f1c",.8,1.0)
add([quad(path[-1],4)],"#d9534f","#7a1f1c",.8,1.0);add([quad(path[-1])],"#d9534f","#7a1f1c",.35,1.0)
# normals forced along the path
c=lambda p,z0=None:np.mean(quad(p,z0),0)
for p,nv,z0 in[(path[0],(0,0,1),None),(path[1],(0,-1,0),None),(path[2],(0,-1,0),None),(path[3],(0,-1,0),None),(path[4],(0,-1,0),None),(path[5],(0,-1,0),None),(path[6],(0,0,-1),4),(path[6],(0,0,-1),None)]:
    o=c(p,z0);ax.quiver(*o,*(0.6*np.array(nv)),color="k",linewidth=1.4,arrow_length_ratio=.35)
ax.set_xlim(0,4);ax.set_ylim(-1,2);ax.set_zlim(0,4);ax.set_box_aspect((4,3,4));ax.view_init(elev=18,azim=-62)
ax.set_xlabel("x");ax.set_ylabel("y");ax.set_zlabel("z");ax.set_xticks(range(5));ax.set_yticks(range(-1,3));ax.set_zticks(range(5))
import os;os.makedirs("../figs",exist_ok=True)
plt.tight_layout();plt.savefig("../figs/tube.png",dpi=170);print("wrote ../figs/tube.png; area of S",len(S))
