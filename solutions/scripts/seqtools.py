"""
seqtools.py - my small toolkit of DNA sequence functions.

Use it from another script or notebook with:
    from seqtools import gc_content, reverse_complement, translate
"""

GENCODE = {
    "ATA": "I", "ATC": "I", "ATT": "I", "ATG": "M", "ACA": "T", "ACC": "T", "ACG": "T", "ACT": "T",
    "AAC": "N", "AAT": "N", "AAA": "K", "AAG": "K", "AGC": "S", "AGT": "S", "AGA": "R", "AGG": "R",
    "CTA": "L", "CTC": "L", "CTG": "L", "CTT": "L", "CCA": "P", "CCC": "P", "CCG": "P", "CCT": "P",
    "CAC": "H", "CAT": "H", "CAA": "Q", "CAG": "Q", "CGA": "R", "CGC": "R", "CGG": "R", "CGT": "R",
    "GTA": "V", "GTC": "V", "GTG": "V", "GTT": "V", "GCA": "A", "GCC": "A", "GCG": "A", "GCT": "A",
    "GAC": "D", "GAT": "D", "GAA": "E", "GAG": "E", "GGA": "G", "GGC": "G", "GGG": "G", "GGT": "G",
    "TCA": "S", "TCC": "S", "TCG": "S", "TCT": "S", "TTC": "F", "TTT": "F", "TTA": "L", "TTG": "L",
    "TAC": "Y", "TAT": "Y", "TAA": "*", "TAG": "*", "TGC": "C", "TGT": "C", "TGA": "*", "TGG": "W",
}


def gc_content(seq):
    """Return the fraction of bases in seq that are G or C (0 for an empty sequence)."""
    seq = seq.upper()
    if len(seq) == 0:
        return 0.0
    return (seq.count("G") + seq.count("C")) / len(seq)


def reverse_complement(seq):
    """Return the reverse complement of a DNA sequence."""
    pairs = {"A": "T", "T": "A", "G": "C", "C": "G", "N": "N"}
    return "".join(pairs.get(base, "N") for base in reversed(seq.upper()))


def translate(seq, to_stop=False):
    """Translate a DNA sequence to protein. Unknown codons become X."""
    seq = seq.upper()
    protein = ""
    for i in range(0, len(seq) - 2, 3):
        aa = GENCODE.get(seq[i:i + 3], "X")
        if aa == "*" and to_stop:
            break
        protein += aa
    return protein


def read_sequences(path):
    """Return a list of the sequences in a file with one sequence per line."""
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


if __name__ == "__main__":
    # This block only runs when the file is run directly (python seqtools.py),
    # not when it is imported. A good place for quick tests.
    assert gc_content("GGCC") == 1
    assert gc_content("") == 0
    assert reverse_complement("AACG") == "CGTT"
    assert translate("ATGTAAGGG", to_stop=True) == "M"
    print("seqtools: all tests passed")
