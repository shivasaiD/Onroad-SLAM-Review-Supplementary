# -*- coding: utf-8 -*-
"""Regenerate Figure 7 (dataset landscape: environment type vs ground-truth quality) from datasets_table8.csv.
Shows the near-empty 'unstructured + full-GT' quadrant = benchmark gap G5."""
import csv, os
import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(H,"datasets_table8.csv"),encoding="utf-8")))
# x: structuredness (Structured=0, Adverse/Event/Off-road-sim=1, Unstructured=2); y: GT quality (labels=0, partial=1, full=2)
xmap={"Structured":0,"Adverse/radar":1,"Event/thermal":1,"Off-road/sim":1,"Unstructured":2}
ymap={"labels":0,"partial":1,"full":2}
fig,ax=plt.subplots(figsize=(7.2,4.2))
import collections; seen=collections.Counter()
for r in rows:
    x=xmap[r["Class"]]+(seen[(xmap[r["Class"]],ymap[r["GT"]])]%5)*0.06
    y=ymap[r["GT"]]+((seen[(xmap[r["Class"]],ymap[r["GT"]])]//5)%5)*0.06
    seen[(xmap[r["Class"]],ymap[r["GT"]])]+=1
    c="#d9534f" if r["Class"]=="Unstructured" else ("#5b8db8" if r["Class"]=="Structured" else "#8a8a8a")
    ax.scatter(x,y,c=c,s=40)
    if r["Class"]=="Unstructured" and r["GT"]=="full": ax.annotate(r["Dataset"],(x,y),fontsize=8,xytext=(5,5),textcoords="offset points")
ax.set_xticks([0,1,2]); ax.set_xticklabels(["Structured","Adverse/Off-road","Unstructured on-road"])
ax.set_yticks([0,1,2]); ax.set_yticklabels(["Labels only","Partial GT","Full SLAM-GT"])
ax.axvspan(1.5,2.5,ymin=0.66,alpha=0.08,color="red")
ax.set_title("Dataset landscape: the empty 'unstructured + full SLAM-GT' quadrant (gap G5)")
plt.tight_layout(); plt.savefig(os.path.join(H,"fig7_dataset_landscape.png"),dpi=300)
print("wrote fig7_dataset_landscape.png")
