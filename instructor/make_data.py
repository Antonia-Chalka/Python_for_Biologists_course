"""
Generate the simulated datasets used on Days 2, 4 and 5 of the course.

Run from the course root folder:
    python instructor/make_data.py

All data are SIMULATED (with a fixed random seed) so they are free to share,
always identical, and contain deliberate "real-life" messiness for teaching:
  - growth_curves_plate.xlsx / .csv : plate-reader export with metadata rows on
    top, 96 wells, one failed well (B7) that never grows
  - plate_layout.csv               : which strain / treatment is in each well
  - qpcr_ct.csv                    : Ct values incl. 'Undetermined'
  - de_results.csv                 : differential expression results table
  - reads.txt                      : sequencing reads with adapters and Ns
  - counts_matrix.csv              : small RNA-seq style counts table
  - cell_measurements.csv          : microscopy-style per-cell measurements
"""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(exist_ok=True)

# ---------------------------------------------------------------- reads.txt
ADAPTER = "ATTCGATTATAAGC"  # same 14 bp adapter as the original input.txt exercise
lines = []
for i in range(200):
    length = int(rng.integers(20, 140))
    seq = "".join(rng.choice(list("ACGT"), size=length))
    if rng.random() < 0.12:  # ~12% of reads contain an undetermined base
        pos = int(rng.integers(0, length))
        seq = seq[:pos] + "N" + seq[pos + 1:]
    lines.append(ADAPTER + seq)
(DATA / "reads.txt").write_text("\n".join(lines) + "\n")

# ------------------------------------------------------- plate layout (96 well)
rows = list("ABCDEFGH")
cols = list(range(1, 13))
strain_by_row = {"A": "WT", "B": "WT", "C": "dRpoS", "D": "dRpoS",
                 "E": "dOxyR", "F": "dOxyR", "G": "blank", "H": "blank"}
treat_by_col = {}
for c in cols:
    treat_by_col[c] = [0.0, 0.5, 1.0, 2.0][(c - 1) // 3]
layout = []
for r in rows:
    for c in cols:
        strain = strain_by_row[r]
        layout.append({"well": f"{r}{c}", "row": r, "column": c,
                       "strain": strain,
                       "h2o2_mM": treat_by_col[c],
                       "treatment": "control" if treat_by_col[c] == 0 else f"H2O2_{treat_by_col[c]}mM"})
layout = pd.DataFrame(layout)
layout.to_csv(DATA / "plate_layout.csv", index=False)

# ------------------------------------------------------------ growth curves
# Logistic growth with a lag phase; parameters depend on strain and H2O2 concentration.
times = np.arange(0, 16 * 60 + 1, 15)  # minutes, every 15 min for 16 h
hours = times / 60
base = {"WT": dict(K=1.20, r=1.45, lag=1.0),        # K = max OD, r = growth rate per hour, lag in h
        "dRpoS": dict(K=1.10, r=1.35, lag=1.2),
        "dOxyR": dict(K=1.15, r=1.40, lag=1.1)}
sensitivity = {"WT": 0.10, "dRpoS": 0.25, "dOxyR": 0.45}  # fraction lost per mM
blank_od = 0.045
N0 = 0.004  # starting OD above blank

def logistic(t, K, r, lag):
    t_eff = np.clip(t - lag, 0, None)
    return K / (1 + (K - N0) / N0 * np.exp(-r * t_eff))

od = {}
for _, w in layout.iterrows():
    if w.strain == "blank":
        y = blank_od + rng.normal(0, 0.002, len(times))
    else:
        p = base[w.strain]
        s = sensitivity[w.strain] * w.h2o2_mM
        K = p["K"] * max(0.08, 1 - s) * rng.normal(1, 0.03)
        r = p["r"] * max(0.3, 1 - 0.6 * s) * rng.normal(1, 0.04)
        lag = p["lag"] * (1 + 1.5 * s) * rng.normal(1, 0.05)
        y = blank_od + logistic(hours, K, r, lag) + rng.normal(0, 0.003, len(times))
    od[w.well] = np.round(np.clip(y, 0.03, None), 3)
od["B7"] = np.round(blank_od + rng.normal(0, 0.002, len(times)), 3)  # failed well (forgot to inoculate)

def hhmmss(m):
    return f"{m // 60:02d}:{m % 60:02d}:00"

wide = pd.DataFrame({"Time": [hhmmss(int(t)) for t in times],
                     "Temp [°C]": np.round(37 + rng.normal(0, 0.1, len(times)), 1)})
for r in rows:
    for c in cols:
        wide[f"{r}{c}"] = od[f"{r}{c}"]
wide.to_csv(DATA / "growth_curves_plate_tidy_header.csv", index=False)

# Instrument-style export: 8 metadata lines above the data table.
meta = [
    ["Software Version", "3.11.19"],
    ["Experiment", "H2O2 sensitivity of E. coli knockouts"],
    ["Date", "2026-10-14"],
    ["Reader", "Plate reader 2 (Room 3.12)"],
    ["Read", "Absorbance 600 nm; every 15 min; 37 °C; shaking"],
    ["Plate", "96 well flat bottom"],
    [],
    ["OD600"],
]
with pd.ExcelWriter(DATA / "growth_curves_plate.xlsx") as xl:
    pd.DataFrame(meta).to_excel(xl, sheet_name="Results", header=False, index=False)
    wide.to_excel(xl, sheet_name="Results", startrow=len(meta), index=False)
    pd.DataFrame({"Note": ["Exported automatically. Do not edit."]}).to_excel(
        xl, sheet_name="Info", index=False)
# CSV copy of the same export (for anyone who cannot read .xlsx)
with open(DATA / "growth_curves_plate.csv", "w", encoding="utf-8") as f:
    for m in meta:
        f.write(",".join(m) + "\n")
    wide.to_csv(f, index=False)
(DATA / "growth_curves_plate_tidy_header.csv").unlink()

# ------------------------------------------------------------------- qPCR
genes = {"GAPDH": 18.0, "HSP70": 26.0, "HSP27": 24.5, "MYC": 23.0}
effect = {"GAPDH": 0.0, "HSP70": -3.2, "HSP27": -1.6, "MYC": 0.4}  # Ct shift in heat shock
recs = []
for cond in ["control", "heat_shock"]:
    for bio in [1, 2, 3]:
        sample_offset = rng.normal(0, 0.4)  # differences in RNA input
        for g, ct0 in genes.items():
            true_ct = ct0 + sample_offset + (effect[g] if cond == "heat_shock" else 0) + rng.normal(0, 0.25)
            for tech in [1, 2, 3]:
                recs.append({"sample": f"{ {'control': 'CTRL', 'heat_shock': 'HS'}[cond] }{bio}", "condition": cond,
                             "bio_rep": bio, "tech_rep": tech, "gene": g,
                             "Ct": f"{true_ct + rng.normal(0, 0.12):.2f}"})
qpcr = pd.DataFrame(recs)
qpcr.loc[[17, 58], "Ct"] = "Undetermined"   # two failed wells
# no-template controls
for g in genes:
    qpcr = pd.concat([qpcr, pd.DataFrame([{"sample": "NTC", "condition": "NTC", "bio_rep": 0,
                                           "tech_rep": 1, "gene": g, "Ct": "Undetermined"}])])
qpcr.to_csv(DATA / "qpcr_ct.csv", index=False)

# ---------------------------------------------------------- DE results table
real = ["HSPA1A", "HSPA1B", "DNAJB1", "HSPH1", "HSPA6", "BAG3", "HSPB1", "CRYAB", "HSP90AA1",
        "DNAJA1", "FOS", "JUN", "EGR1", "ATF3", "IER2", "MYC", "CDKN1A", "GADD45B", "PPP1R15A",
        "DDIT3", "SERPINH1", "HSPD1", "HSPE1", "CHORDC1", "STIP1", "UBB", "UBC", "SQSTM1",
        "HMOX1", "TXNRD1", "ACTB", "GAPDH", "TUBB", "RPLP0", "EEF1A1", "CCND1", "E2F1",
        "MKI67", "TOP2A", "HIST1H4C", "KLF4", "KLF2", "NR4A1", "DUSP1", "ZFP36", "BTG2",
        "TXNIP", "ARRDC4", "SESN2", "VEGFA"]
n = 6000
gene_names = real + [f"GENE{i:05d}" for i in range(n - len(real))]
base_mean = np.round(10 ** rng.normal(2.5, 0.8, n), 1)
lfc = rng.normal(0, 0.35, n)
up = {"HSPA1A": 6.1, "HSPA1B": 5.8, "DNAJB1": 4.2, "HSPH1": 3.6, "HSPA6": 7.4, "BAG3": 3.1,
      "HSPB1": 2.7, "CRYAB": 2.2, "HSP90AA1": 2.0, "DNAJA1": 1.9, "FOS": 2.4, "JUN": 1.8,
      "EGR1": 2.1, "ATF3": 2.9, "IER2": 1.5, "CDKN1A": 1.4, "GADD45B": 1.7, "PPP1R15A": 2.3,
      "DDIT3": 1.6, "SERPINH1": 1.9, "HSPD1": 1.3, "HSPE1": 1.2, "CHORDC1": 2.0, "STIP1": 1.1,
      "UBB": 0.9, "SQSTM1": 1.0, "HMOX1": 1.8, "MYC": -1.6, "CCND1": -1.2, "E2F1": -1.5,
      "MKI67": -1.3, "TOP2A": -1.4, "HIST1H4C": -2.2, "KLF2": -1.7, "TXNIP": -2.6, "ARRDC4": -2.4}
for g, v in up.items():
    lfc[gene_names.index(g)] = v + rng.normal(0, 0.15)
extra = rng.choice(np.arange(len(real), n), 250, replace=False)
base_mean[extra] = np.round(10 ** rng.normal(1.8, 0.5, 250), 1)  # noisy genes tend to be low-count
lfc[extra] = rng.normal(0, 0.8, 250)
se = 0.15 + 2.0 / np.sqrt(base_mean)
z = lfc / se
from math import erfc, sqrt
pvals = np.array([erfc(abs(v) / sqrt(2)) for v in z])
pvals = np.clip(pvals, 1e-300, 1)
order = np.argsort(pvals)
ranks = np.empty(n, int); ranks[order] = np.arange(1, n + 1)
padj = np.minimum(1, pvals * n / ranks)
padj_sorted = np.minimum.accumulate(padj[order][::-1])[::-1]
padj[order] = padj_sorted
de = pd.DataFrame({"gene": gene_names, "baseMean": base_mean,
                   "log2FoldChange": np.round(lfc, 3), "lfcSE": np.round(se, 3),
                   "pvalue": [f"{p:.3g}" for p in pvals], "padj": [f"{p:.3g}" for p in padj]})
de.loc[base_mean < 5, ["pvalue", "padj"]] = "NA"  # low-count genes filtered, as DESeq2 does
de = de.sample(frac=1, random_state=1).reset_index(drop=True)
de.to_csv(DATA / "de_results.csv", index=False)

# ---------------------------------------------------------------- counts matrix
samples = [f"ctrl_{i}" for i in (1, 2, 3)] + [f"heat_{i}" for i in (1, 2, 3)]
cm_genes = real[:40]
lib = rng.uniform(0.7, 1.4, 6)
rows_ = []
for g in cm_genes:
    mu = 10 ** rng.uniform(1.5, 4)
    fc = 2 ** up.get(g, 0)
    counts = [rng.poisson(mu * lib[j] * (fc if j >= 3 else 1)) for j in range(6)]
    rows_.append([g] + counts)
pd.DataFrame(rows_, columns=["gene"] + samples).to_csv(DATA / "counts_matrix.csv", index=False)

# --------------------------------------------------------- cell measurements
recs = []
for cond, (area_mu, int_mu) in {"DMSO": (310, 1200), "drugA_1uM": (360, 1500),
                                "drugA_10uM": (450, 2100)}.items():
    for img in range(1, 5):
        for cell in range(int(rng.integers(35, 60))):
            area = rng.lognormal(np.log(area_mu), 0.25)
            recs.append({"condition": cond, "image": f"{cond}_img{img}", "cell_id": cell + 1,
                         "area_um2": round(area, 1),
                         "mean_intensity": round(rng.normal(int_mu, int_mu * 0.18), 1),
                         "nucleus_area_um2": round(area * rng.uniform(0.18, 0.3), 1),
                         "circularity": round(np.clip(rng.normal(0.78, 0.08), 0.3, 1.0), 3)})
pd.DataFrame(recs).to_csv(DATA / "cell_measurements.csv", index=False)

print("Datasets written to", DATA)
for f in sorted(DATA.glob("*")):
    if f.is_file():
        print(f"  {f.name:40s} {f.stat().st_size:>10,d} bytes")
