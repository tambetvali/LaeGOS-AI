"""Sheep Counter generator (Python port of SheepCounter1/sheepcounter.js).

All numbers produced here are *Ordinary* ("Ord") Laegna numbers: integers on the
R=1..4 rings only. Every public result carries ``"access": "Ord"``.
"""
from itertools import product

ACCESS = "Ord"
COMPLEX_TABLE = {
    "I": {"I": "K", "O": "J", "A": "I", "E": "L"},
    "O": {"I": "Q", "O": "P", "A": "O", "E": "R"},
    "A": {"I": "C", "O": "B", "A": "A", "E": "D"},
    "E": {"I": "G", "O": "F", "A": "E", "E": "H"},
}
SPECIAL = {"W": "-inf", "V": "-0", "U": "+0", "∩": "+inf"}


def enumerate_digits(R, digits):
    return ["".join(p) for p in product(digits, repeat=R)]


def sequence(R, system="frequential"):
    """Ordered ring: W.., negatives, V.., U.., positives, ∩.. (as in the JS)."""
    digits = "IOAE" if system == "frequential" else "OA"
    reals = enumerate_digits(R, digits)
    half = len(reals) // 2
    seq = [("W" * R, "minusInfinity", -1)]
    seq += [(reals[i], "real", i) for i in range(half)]
    seq += [("V" * R, "zeroNeg", -1), ("U" * R, "zeroPos", -1)]
    seq += [(reals[i], "real", i) for i in range(half, len(reals))]
    seq.append(("∩" * R, "plusInfinity", -1))
    return seq


def complex_digits(word):
    """Pair digits (hi, lo) -> one complex letter; only for even length."""
    if len(word) % 2:
        return ""
    out = ""
    for i in range(0, len(word), 2):
        hi, lo = word[i], word[i + 1]
        if hi == lo and hi in SPECIAL:
            out += hi
        elif hi in COMPLEX_TABLE and lo in COMPLEX_TABLE[hi]:
            out += COMPLEX_TABLE[hi][lo]
        else:
            return ""
    return out


def generate(R, system="frequential"):
    """Return list of number records for ring R (1..4)."""
    if R not in (1, 2, 3, 4):
        raise ValueError("Ord counters support R=1..4 only")
    seq = sequence(R, system)
    half = (len(seq) - 4) // 2
    out = []
    for idx, (word, kind, ri) in enumerate(seq):
        rec = {"index": idx, "laegna": word, "kind": kind, "R": R,
               "system": system, "access": ACCESS}
        if kind == "real":
            signed = -(half - ri) if ri < half else ri - half + 1
            rec["signed"], rec["unsigned"] = signed, ri + 1
            rec["signed_text"] = f"{signed:+d}"
        else:
            rec["signed"] = rec["signed_text"] = SPECIAL[word[0]]
            rec["unsigned"] = {"W": 0, "V": "log", "U": "exp", "∩": "+2inf"}[word[0]]
        if system == "frequential":
            rec["complex"] = complex_digits(word)
        out.append(rec)
    return out


def convert(value, R=1, system="frequential"):
    """Convert between Laegna word, signed and unsigned integer on ring R."""
    for rec in generate(R, system):
        if str(value) in (rec["laegna"], str(rec["signed"]), rec["signed_text"], f"u{rec['unsigned']}"):
            return rec
    raise KeyError(f"{value!r} not found on ring R={R} ({system}); "
                   "use 'u<n>' for unsigned values, e.g. u3")


def subset(values, R=1, system="frequential"):
    return [convert(v, R, system) for v in values]
