# Supplementary Data

**Paper:** *On-Road SLAM from Structured to Unstructured Roads: A Capability-Oriented Review*
Devarakonda Shiva Sai, Prasenjit Sarkhel — *Robotics* (MDPI).

Backend data and code behind the review's data-driven tables and figures. Upload this folder to a public
GitHub repo (archive on Zenodo for a DOI), then paste the link into the paper's Data Availability Statement.
Reference sources are given in full in the manuscript's reference list and are **not** reproduced here.

## Contents

| File | What it is |
|------|------------|
| `datasets_table8.csv` | The 42 driving/field datasets (Table 8): region, class, sensors, conditions, ground-truth level |
| `capability_matrix_table9.csv` | Capability x condition matrix (Table 9): 10 method families x 7 conditions |
| `dataset_profiles_table5.csv` | Unstructuredness profiles u=(g,s,t,c) for representative datasets (Table 5) |
| `benchmark_usage_fig8.csv` | Benchmark-usage counts behind Figure 8 |
| `build_corpus_csvs.py` | Writes the four CSVs above |
| `compute_stats.py` | Recomputes the headline dataset numbers: 42 datasets, 7 structured full-GT, 1 unstructured full-GT |
| `make_fig7.py` / `make_fig8.py` | Regenerate Figures 7 and 8 from the CSVs |
| `make_fig_capability_heatmap.py` / `fig_capability_heatmap.png` | Table 9 capability × condition matrix rendered as a heatmap figure |
| `fig7_dataset_landscape.png` / `fig8_benchmark_usage.png` | Rendered figures |
| `corpus_master_TEMPLATE.csv` | Template for the full reviewed corpus (one row per paper) |
| `compute_corpus_stats.py` | Reproduces the corpus statistics (share post-2022, 2024-2026, vibration count, Fig 8 usage) once `corpus_master.csv` is filled |

## Reproduce

```
python build_corpus_csvs.py     # writes the CSVs
python compute_stats.py         # -> 42 / 7 / 1 (matches the paper)
python make_fig7.py             # -> fig7_dataset_landscape.png
python make_fig8.py             # -> fig8_benchmark_usage.png
```

For the corpus-level numbers, copy `corpus_master_TEMPLATE.csv` to `corpus_master.csv`, fill it with the full
reviewed corpus, then run `python compute_corpus_stats.py`.

**Figure provenance.** Figures 1-6 and 9 are conceptual diagrams drawn by the authors (no underlying data).
Figures 7 and 8 are data-driven and are regenerated here from the CSVs. Tables 1, 5, 8, 9 are shipped as CSVs.

## Data Availability wording for the paper (after upload)

> The classification and comparison tables (Tables 1, 5, 8, 9), the meta-analysis data behind Figures 7 and 8,
> and the scripts that reproduce the reported dataset statistics are provided as Supplementary Material and are
> openly available at `https://github.com/<user>/<repo>` (archived at `https://doi.org/<zenodo-doi>`).
