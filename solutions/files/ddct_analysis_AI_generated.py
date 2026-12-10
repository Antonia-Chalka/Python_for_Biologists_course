"""
ddct_analysis.py - relative expression (2^-ddCt) of target genes vs GAPDH.

This script was written by an AI assistant from the prompt:
  "Write a Python script that reads qpcr_ct.csv and calculates the fold change
   of each gene in heat shock vs control using the delta delta Ct method,
   with GAPDH as the reference gene."

It runs without errors and the output looks plausible. Is it right?
"""
import pandas as pd

df = pd.read_csv("../data/qpcr_ct.csv")

# Remove failed wells and no-template controls
df = df[df["Ct"] != "Undetermined"]
df = df[df["sample"] != "NTC"]
df["Ct"] = df["Ct"].astype(float)

# Average technical replicates
mean_ct = df.groupby(["sample", "condition", "gene"], as_index=False)["Ct"].mean()

# Delta Ct = target - reference, per sample
wide = mean_ct.pivot_table(index=["sample", "condition"], columns="gene", values="Ct").reset_index()
results = []
for gene in ["HSP70", "HSP27", "MYC"]:
    wide["dCt"] = wide[gene] - wide["GAPDH"]

    # Calibrator: the average delta Ct
    calibrator = wide["dCt"].mean()

    wide["ddCt"] = wide["dCt"] - calibrator
    wide["fold_change"] = 2 ** wide["ddCt"]

    for condition, group in wide.groupby("condition"):
        results.append({"gene": gene, "condition": condition,
                        "fold_change": round(group["fold_change"].mean(), 2)})

print(pd.DataFrame(results))
