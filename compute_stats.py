# -*- coding: utf-8 -*-
"""Recompute the paper's headline dataset numbers from datasets_table8.csv.
Reproduces: 42 datasets, 7 structured full-GT, 1 unstructured full-GT (the G5 gap)."""
import csv, os, collections
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(os.path.join(H,"datasets_table8.csv"),encoding="utf-8")))
n=len(rows)
byclass=collections.Counter(r["Class"] for r in rows)
full=[r for r in rows if r["GT"]=="full"]
struct_full=[r for r in full if r["Class"]=="Structured"]
unstruct_full=[r for r in full if r["Class"]=="Unstructured"]
gt=collections.Counter(r["GT"] for r in rows)
print(f"Total datasets:                 {n}   (paper: 42)")
print(f"By class:                       {dict(byclass)}")
print(f"GT breakdown:                   {dict(gt)}")
print(f"Structured with FULL SLAM-GT:   {len(struct_full)}   (paper: 7)")
print(f"  -> {[r['Dataset'] for r in struct_full]}")
print(f"Unstructured with FULL SLAM-GT: {len(unstruct_full)}   (paper: 1 = TiAND-SLAM; the G5 gap)")
print(f"  -> {[r['Dataset'] for r in unstruct_full]}")
assert n==42 and len(struct_full)==7 and len(unstruct_full)==1, "MISMATCH with paper claims"
print("\nOK: data reproduces the paper's headline dataset counts.")
