# Python for Biologists — cheat sheet

## Basics

```python
x = 5                     # int        # comment
od = 0.42                 # float
name = "WT_1"             # str
ok = True                 # bool
type(x); int("6"); float("0.4"); str(5)
print(f"{name}: OD {od:.2f}, {0.123:.1%}, {3.5e8:.1e}")
```
Maths: `+ - * /` · `**` power · `//` whole division · `%` remainder · `round(x, 2)` · `import math` → `math.log2(x)`

## Strings

| | |
|---|---|
| `s + t` · `len(s)` | join · length |
| `s.upper()` `s.lower()` `s.strip()` | case · trim spaces/newlines |
| `s.count("A")` `s.find("ATG")` | count · position (−1 = absent) |
| `s.replace("U", "T")` | swap |
| `s.startswith("ATG")` · `"N" in s` | True/False |
| `s[0]` `s[-1]` `s[2:5]` `s[::-1]` | first · last · slice (stop excluded) · reverse |
| `s.split(",")` · `",".join(items)` | str → list · list → str |

1-based inclusive *start–end* → Python: `s[start - 1:end]`

## Lists

```python
xs = [3, 1, 2]
xs[0]; xs[-1]; xs[1:]; len(xs); sum(xs); min(xs); max(xs)
xs.append(4); xs.sort(); sorted(xs); 3 in xs
list(range(0, 10, 2))      # [0, 2, 4, 6, 8]
```

## Loops and conditions

```python
for item in items:                  for i, item in enumerate(items):
    ...                             for a, b in zip(list1, list2):

if x > 100 and not flagged:         ==  !=  <  <=  >  >=  in  not in
    ...
elif x > 50 or name == "WT":
    ...
else:
    ...
```
Accumulator: `total = 0` / `result = []` before the loop; add inside it.

## Dictionaries

```python
d = {"EcoRI": "GAATTC", "BamHI": "GGATCC"}
d["EcoRI"]; d.get("PstI", "unknown"); d["NotI"] = "GCGGCCGC"; "NotI" in d
for key, value in d.items(): ...
counts[x] = counts.get(x, 0) + 1          # counting pattern
from collections import Counter; Counter(seq).most_common(3)
```

## Files

```python
with open("../data/dna.txt") as f:           # read all
    text = f.read().strip()
with open("../data/reads.txt") as f:         # line by line
    for line in f:
        line = line.strip()
with open("../results/out.fasta", "w") as out:   # write ("a" = append)
    out.write(f">{name}\n{seq}\n")
from pathlib import Path
for p in Path("../data/dna_files").glob("*.dna"): print(p.name)
```

## Functions

```python
def gc_content(seq, ndigits=2):
    """Return the GC fraction of seq."""
    seq = seq.upper()
    return round((seq.count("G") + seq.count("C")) / len(seq), ndigits)

assert gc_content("GGCC") == 1
```
`return` gives a value back to your code; `print` only shows it to you.

## Scripts

```python
import argparse
parser = argparse.ArgumentParser(description="...")
parser.add_argument("infile")
parser.add_argument("--min-length", type=int, default=0)
args = parser.parse_args()          # args.infile, args.min_length

if __name__ == "__main__":          # runs only when the file is run directly
    main()
```

## numpy

```python
import numpy as np
a = np.array([0.4, 0.5]); a * 2; a - blank; np.log2(a); 2 ** -ddct
a.mean(); a.std(ddof=1); np.nanmean(a); a.shape; a.reshape(8, 12)
m[:, 0]; m[-1, :]; m.mean(axis=0); a[a > 0.5]; (a > 0.2) & (a < 0.5)
```

## pandas

```python
import pandas as pd
df = pd.read_csv("f.csv")        # skiprows=8, na_values=["Undetermined"], sep="\t"
df = pd.read_excel("f.xlsx", sheet_name="Results")
df.head(); df.shape; df.info(); df.describe(); df.dtypes; df["col"].value_counts()
df["col"]; df[["a", "b"]]; df[df["x"] > 1]; df.query("x > 1 and g == 'WT'")
df.loc[rows, cols]; df.iloc[0:5, 0:3]
df["z"] = df["x"] / df["y"]; df["s"].str.replace("_", " ")
pd.to_numeric(df["Ct"], errors="coerce"); df.dropna(subset=["Ct"]); df.isna().sum()
df.sort_values("x", ascending=False); df.nlargest(10, "x")
df.groupby(["g1", "g2"], as_index=False).agg(mean=("x", "mean"), sd=("x", "std"), n=("x", "count"))
df.melt(id_vars=["id"], var_name="well", value_name="od")         # wide → long
df.pivot_table(index="id", columns="gene", values="Ct")           # long → wide
a.merge(b, on="well", how="left")
df.to_csv("../results/out.csv", index=False)
```

## Plotting

```python
import matplotlib.pyplot as plt, seaborn as sns
fig, ax = plt.subplots(figsize=(5, 4))
ax.plot(x, y, label="WT"); ax.scatter(x, y); ax.errorbar(x, m, yerr=sd)
ax.set(xlabel="Time (h)", ylabel="OD$_{600}$", title="..."); ax.legend()
fig.savefig("../results/fig.png", dpi=300); fig.savefig("../results/fig.pdf")

sns.lineplot(data=df, x="hours", y="od", hue="strain", errorbar="sd")
sns.relplot(data=df, x=..., y=..., hue=..., col="treatment", kind="line")
sns.boxplot(...) + sns.stripplot(..., dodge=True)   # show the points!
sns.heatmap(wide, annot=True, cmap="viridis")

from plotnine import ggplot, aes, geom_point, geom_line, facet_wrap, labs, theme_bw
(ggplot(df, aes("hours", "od", color="strain")) + geom_line() + facet_wrap("~treatment") + theme_bw())
```

## Errors — read the last line first

`SyntaxError` missing `: ) "` · `IndentationError` · `NameError` typo / cell not run · `TypeError` str + int · `ValueError` int("abc") · `IndexError` past the end · `KeyError` missing dict key/column · `FileNotFoundError` wrong path · `ModuleNotFoundError` wrong environment
