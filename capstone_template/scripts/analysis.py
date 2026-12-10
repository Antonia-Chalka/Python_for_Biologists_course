"""
analysis.py - the repeatable steps of my analysis.

Move functions here from the notebook once they work, then run:
    python scripts/analysis.py data/my_data.csv -o results/
"""
import argparse
from pathlib import Path

import pandas as pd


def load_data(path):
    """Load the raw data file and return a DataFrame."""
    return pd.read_csv(path)


def clean(df):
    """Remove/fix problem rows. Document every step!"""
    # e.g. df = df.dropna(subset=["value"])
    return df


def summarise(df):
    """Return a summary table (e.g. mean per group)."""
    # e.g. return df.groupby("condition", as_index=False)["value"].mean()
    return df.describe()


def main():
    parser = argparse.ArgumentParser(description="My analysis.")
    parser.add_argument("input", help="input data file")
    parser.add_argument("-o", "--outdir", default="results", help="output folder")
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    df = clean(load_data(args.input))
    summary = summarise(df)
    summary.to_csv(outdir / "summary.csv")
    print(f"Wrote {outdir / 'summary.csv'} ({len(df)} rows analysed)")


if __name__ == "__main__":
    main()
