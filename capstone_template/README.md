# <Project title>

**Author:** <name> · **Date started:** <date>

## Question

<One sentence: what do you want to find out?>

## Data

| File | What it is | Where it came from | One row = |
|---|---|---|---|
| `data/<file>.csv` | | | |

Raw data in `data/` is **never edited by hand**. All cleaning happens in code.

## How to run

```
conda env create -f environment.yml      # first time only
conda activate my_project
jupyter lab                              # exploration: notebooks/01_explore.ipynb
python scripts/analysis.py data/<file>.csv -o results/   # the repeatable analysis
```

## Results

- `results/<table>.csv` — 
- `results/<figure>.png` — 

## Notes / next steps

- 
