# -*- coding: utf-8 -*-
"""Reproducible source data behind the paper's data-driven tables/figures.
Running this writes the CSVs; compute_stats.py then recomputes the headline numbers."""
import csv, os
H=os.path.dirname(os.path.abspath(__file__))

# ---- Table 8: 42 driving/field datasets. GT: full / partial / labels ----
T8=[
# Dataset, CiteNo, Year, Region, Class, Sensors, Conditions, GT
("KITTI",100,2012,"Germany","Structured","C|L|G|I","clear","full"),
("nuScenes",101,2020,"US/SG","Structured","C|L|R|G|I","day|night|rain","full"),
("Waymo Open",106,2019,"US","Structured","C|L|G|I","varied","full"),
("Argoverse 2",107,2023,"US","Structured","C|L|map","varied","full"),
("ApolloScape",108,2019,"China","Structured","C|L","varied","partial"),
("Cityscapes",109,2016,"Germany","Structured","C(stereo)","clear","labels"),
("BDD100K",110,2020,"US","Structured","C","weather|time-of-day","labels"),
("SemanticKITTI",111,2019,"Germany","Structured","L","clear","labels"),
("Oxford RobotCar",160,2017,"UK","Structured","C|L|G|I","seasons|night|rain|snow","full"),
("4Seasons",161,2020,"Germany","Structured","C|I","seasons|day|night","full"),
("ZUST Campus",162,2024,"China","Structured","L(+C)","campus driving","full"),
("IDD",97,2019,"India","Unstructured","C","varied","labels"),
("IDD-3D",98,2023,"India","Unstructured","C|L","varied","partial"),
("IDD-AW",163,2024,"India","Unstructured","C|N","rain|fog|snow|low-light","labels"),
("DriveIndia",99,2025,"India","Unstructured","C","fog|rain|illumination","labels"),
("TiAND-SLAM",104,2025,"India","Unstructured","C|L|R|G|I","highway|campus","full"),
("R2S100K",92,2023,"Pakistan","Unstructured","C","unpaved|potholes","labels"),
("METEOR",96,2023,"India","Unstructured","C|G","weather|density","partial"),
("Indian Traffic-Lights",114,2022,"India","Unstructured","C","supported+suspended lights","labels"),
("DIDLM",158,2024,"China","Adverse/radar","C|L|4R|T|D|G|I","snow|rain|night|bumps","full"),
("SNAIL-Radar",141,2024,"China","Adverse/radar","L|4R|C|I|G","clear|night|heavy-rain","full"),
("Boreas",102,2023,"Canada","Adverse/radar","L|R|C|G","all-year|snow","full"),
("CADC",155,2020,"Canada","Adverse/radar","C|L|G","winter|snow","partial"),
("RADIATE",156,2021,"UK","Adverse/radar","R|L|C","sun|night|rain|fog|snow","partial"),
("ACDC",123,2021,"Switzerland","Adverse/radar","C","fog|night|rain|snow","labels"),
("Oxford Radar RobotCar",157,2020,"UK","Adverse/radar","R|L|C|G","varied","full"),
("Dual-Radar",142,2025,"China","Adverse/radar","4R|4R|C|L","adverse+normal","partial"),
("Seeing-Through-Fog (DENSE)",154,2020,"N. Europe","Adverse/radar","C|L|R|N","fog|snow","partial"),
("NTU4DRadLM",103,2023,"Singapore","Adverse/radar","4R|T|L|C|I|G","structured|unstructured|adverse","full"),
("M3DGR",149,2025,"China","Adverse/radar","C|L|I|G|wheel","4 degradation types","full"),
("DSEC",146,2021,"Switzerland","Event/thermal","C|E|L|G","night|glare","full"),
("ECMD",147,2023,"Hong Kong","Event/thermal","E|C|T|L","200+ km","full"),
("ViViD++",148,2022,"South Korea","Event/thermal","C|T|E|D|I","varying illumination","partial"),
("RELLIS-3D",119,2020,"US (off-road)","Off-road/sim","L|C","rough terrain","partial"),
("GOOSE",120,2024,"Germany (off-road)","Off-road/sim","C|N|L","all-season","partial"),
("BotanicGarden",116,2024,"China (natural)","Off-road/sim","C|L|I","GNSS-denied|dense vegetation","full"),
("ROVER",117,2024,"natural/outdoor","Off-road/sim","C|I","multi-season|vegetation","full"),
("ORAD-3D",105,2026,"off-road","Off-road/sim","C|L","weather|illumination","partial"),
("ORFD",121,2022,"off-road","Off-road/sim","L|C","sunny|rain|fog|snow","labels"),
("CranfieldTerra",122,2026,"UK (off-road)","Off-road/sim","C","off-road terrain|vegetation","labels"),
("TartanGround",164,2025,"Simulation","Off-road/sim","C|D|L|sem","varied (sim)","full"),
("Verti-Bench",165,2025,"Simulation","Off-road/sim","multi-physics","varied (sim)","full"),
]
with open(os.path.join(H,"datasets_table8.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["Dataset","CiteNo","Year","Region","Class","Sensors","Conditions","GT"]); w.writerows(T8)

# ---- Table 9: capability x condition matrix (filled=3, half=2, open=1) ----
FAM=["LiDAR-I","VIO","Radar","Thermal","Fusion","Feature","Learned","Dynamic","NeRF","3DGS"]
T9=[  # condition, then 10 ratings as symbols
("Feature-scarce/textureless (G2)","filled","half","half","half","filled","open","half","open","half","half"),
("Dense dynamic traffic (G1)","half","open","half","open","half","open","half","filled","open","half"),
("Adverse weather rain/fog/snow (G3)","half","open","filled","half","filled","open","open","open","open","open"),
("Low-light/night (reference)","filled","open","filled","filled","filled","open","open","open","open","open"),
("Vibration/rough surface (G4)","half","half","half","open","half","half","half","open","open","open"),
("Scale drift/large-scale (reference)","filled","half","half","open","filled","half","half","half","open","open"),
("Unknown/open-set actors (G6)","open","open","open","open","open","open","half","filled","open","open"),
]
with open(os.path.join(H,"capability_matrix_table9.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["Condition"]+FAM); w.writerows(T9)

# ---- Table 5: unstructuredness profiles u=(g,s,t,c) ----
T5=[("KITTI",100,0,0,0,0),("nuScenes",101,0,0,1,1),("Boreas",102,0,0,0,2),
    ("NTU4DRadLM",103,1,0,1,2),("TiAND-SLAM",104,1,1,1,1),("IDD",97,1,1,2,1),("ORAD-3D",105,2,2,1,2)]
with open(os.path.join(H,"dataset_profiles_table5.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["Dataset","CiteNo","g","s","t","c"]); w.writerows(T5)

# ---- Fig 8: benchmark usage counts stated in the paper (corpus meta-analysis, full data = C6) ----
F8=[("TUM RGB-D (indoor)",28),("KITTI",17),("Simulation",13),("EuRoC",12),("Replica (indoor)",10),
    ("Indian Driving Dataset (unstructured)",1)]
with open(os.path.join(H,"benchmark_usage_fig8.csv"),"w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow(["Benchmark","MethodsUsing"]); w.writerows(F8)
print("wrote datasets_table8.csv (42), capability_matrix_table9.csv (7x10), dataset_profiles_table5.csv (7), benchmark_usage_fig8.csv")
