# -*- coding: utf-8 -*-
"""Regenerate Figure 8 (benchmark-usage bar chart) from benchmark_usage_fig8.csv."""
import csv, os
import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(H,"benchmark_usage_fig8.csv"),encoding="utf-8")))
labels=[r["Benchmark"] for r in rows]; vals=[int(r["MethodsUsing"]) for r in rows]
colors=["#d9534f" if "unstructured" in l.lower() else ("#5bc0de" if "indoor" in l.lower() else "#5b8db8") for l in labels]
fig,ax=plt.subplots(figsize=(7,3.6))
ax.barh(range(len(labels)),vals,color=colors); ax.set_yticks(range(len(labels))); ax.set_yticklabels(labels)
ax.invert_yaxis(); ax.set_xlabel("Number of surveyed methods evaluating on this benchmark")
for i,v in enumerate(vals): ax.text(v+0.3,i,str(v),va="center")
ax.set_title("What the field actually evaluates on (corpus meta-analysis)")
plt.tight_layout(); plt.savefig(os.path.join(H,"fig8_benchmark_usage.png"),dpi=300)
print("wrote fig8_benchmark_usage.png")
