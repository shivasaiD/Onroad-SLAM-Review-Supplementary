# -*- coding: utf-8 -*-
"""Reproduce the corpus meta-analysis numbers (year distribution, benchmark usage, vibration count).
Fill corpus_master.csv (copy from corpus_master_TEMPLATE.csv and complete it with the full C6 corpus),
then run this. With the complete corpus it reproduces: '84% in 2022+', '71% in 2024-2026',
the Figure 8 usage counts, and 'about fifteen works address vibration' (G4)."""
import csv, os, collections
H=os.path.dirname(os.path.abspath(__file__))
path=os.path.join(H,"corpus_master.csv")
if not os.path.exists(path):
    path=os.path.join(H,"corpus_master_TEMPLATE.csv")
    print("[using TEMPLATE - copy to corpus_master.csv and fill with the full corpus for real numbers]\n")
rows=list(csv.DictReader(open(path,encoding="utf-8")))
n=len(rows)
yrs=[int(r["Year"]) for r in rows if r["Year"].strip().isdigit()]
pct2022=100*sum(y>=2022 for y in yrs)/max(1,len(yrs))
pct2426=100*sum(2024<=y<=2026 for y in yrs)/max(1,len(yrs))
vib=sum(1 for r in rows if r["AddressesVibration"].strip().lower()=="yes")
use=collections.Counter()
for r in rows:
    for d in r["EvalDatasets"].split("|"):
        if d.strip(): use[d.strip()]+=1
print(f"corpus size: {n}")
print(f"share 2022+:        {pct2022:.0f}%   (paper: 84%)")
print(f"share 2024-2026:    {pct2426:.0f}%   (paper: 71%)")
print(f"address vibration:  {vib}   (paper: ~15, the fewest of any gap -> G4)")
print("benchmark usage (Fig 8):")
for d,c in use.most_common(12): print(f"   {d:28s} {c}")
