"""
bin_sequences.py - sort sequences from many .dna files into files by length (100-199, 200-299, ...).

Example:
    python scripts/bin_sequences.py data/dna_files results/binned
"""
import argparse
from pathlib import Path

from seqtools import read_sequences


def bin_name(length, bin_size=100):
    """Return the bin label for a sequence length, e.g. 234 -> '200_299'."""
    low = (length // bin_size) * bin_size
    return f"{low}_{low + bin_size - 1}"


def main():
    parser = argparse.ArgumentParser(description="Bin DNA sequences by length.")
    parser.add_argument("input_folder")
    parser.add_argument("output_folder")
    parser.add_argument("--bin-size", type=int, default=100)
    args = parser.parse_args()

    out_dir = Path(args.output_folder)
    out_dir.mkdir(parents=True, exist_ok=True)

    bins = {}                                   # bin label -> list of sequences
    for path in sorted(Path(args.input_folder).glob("*.dna")):
        for seq in read_sequences(path):
            label = bin_name(len(seq), args.bin_size)
            bins.setdefault(label, []).append(seq)

    for label, seqs in sorted(bins.items()):
        with open(out_dir / f"{label}.dna", "w") as out:
            out.write("\n".join(seqs) + "\n")
        print(f"{label}: {len(seqs)} sequences")


if __name__ == "__main__":
    main()
