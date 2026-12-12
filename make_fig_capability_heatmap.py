# -*- coding: utf-8 -*-
"""Capability x condition matrix (Table 9) as a heatmap figure. Clean symbols/colors, no in-cell refs."""
import csv, os
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.reader(open(os.path.join(H,"capability_matrix_table9.csv"),encoding="utf-8")))
header=rows[0]; fams=header[1:]
conds=[r[0] for r in rows[1:]]
val={"filled":3,"half":2,"open":1}; sym={"filled":"●","half":"◐","open":"○"}
M=[[val[c] for c in r[1:]] for r in rows[1:]]
S=[[sym[c] for c in r[1:]] for r in rows[1:]]
cmap=ListedColormap(["#e76f51","#e9c46a","#2a9d8f"])  # weak / partial / strong
norm=BoundaryNorm([0.5,1.5,2.5,3.5],cmap.N)
fig,ax=plt.subplots(figsize=(8.2,5.2))
ax.imshow(M,cmap=cmap,norm=norm,aspect="auto")
ax.set_xticks(range(len(fams))); ax.set_xticklabels(fams,rotation=35,ha="right",fontsize=9)
ax.set_yticks(range(len(conds))); ax.set_yticklabels(conds,fontsize=9)
for i in range(len(conds)):
    for j in range(len(fams)):
        ax.text(j,i,S[i][j],ha="center",va="center",fontsize=13,color="black")
ax.set_title("Capability × condition matrix for on-road SLAM method families",fontsize=11,pad=12)
# legend
from matplotlib.patches import Patch
leg=[Patch(facecolor="#2a9d8f",label="●  handles by design"),
     Patch(facecolor="#e9c46a",label="◐  partial / with caveats"),
     Patch(facecolor="#e76f51",label="○  weak or absent")]
ax.legend(handles=leg,bbox_to_anchor=(1.01,1),loc="upper left",fontsize=8,frameon=False)
ax.set_xticks([x-0.5 for x in range(1,len(fams))],minor=True)
ax.set_yticks([y-0.5 for y in range(1,len(conds))],minor=True)
ax.grid(which="minor",color="white",linewidth=2); ax.tick_params(which="minor",length=0)
plt.tight_layout(); out=os.path.join(H,"fig_capability_heatmap.png")
plt.savefig(out,dpi=300,bbox_inches="tight"); print("wrote",out)
