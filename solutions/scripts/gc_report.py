"""
gc_report.py - length and GC content of every sequence in a folder of .dna files.

Example (from the course folder):
    python scripts/gc_report.py data/dna_files --min-length 100 -o results/gc_report.csv
"""
import argparse
from pathlib import Path

from seqtools import gc_content, read_sequences


def main():
    parser = argparse.ArgumentParser(description="Report length and GC content of sequences.")
    parser.add_argument("folder", help="folder containing .dna files (one sequence per line)")
    parser.add_argument("--min-length", type=int, default=0,
                        help="ignore sequences shorter than this (default: 0)")
    parser.add_argument("-o", "--output", default="gc_report.csv",
                        help="output CSV file (default: gc_report.csv)")
    args = parser.parse_args()

    files = sorted(Path(args.folder).glob("*.dna"))
    if not files:
        parser.error(f"no .dna files found in {args.folder}")

    n_written = 0
    with open(args.output, "w") as out:
        out.write("file,seq_number,length,gc\n")
        for path in files:
            for i, seq in enumerate(read_sequences(path), start=1):
                if len(seq) < args.min_length:
                    continue
                out.write(f"{path.name},{i},{len(seq)},{gc_content(seq):.4f}\n")
                n_written += 1

    print(f"Read {len(files)} files; wrote {n_written} sequences to {args.output}")


if __name__ == "__main__":
    main()
