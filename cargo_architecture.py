"""Cargo and architecture calculations behind Figures 2 and 3.

Everything here is derived from the factor VIII sequence and from published
vector capacities. No network access is required.
"""

# Precursor lengths, residues.
FULL_LENGTH_PRECURSOR = 2351          # full-length factor VIII precursor
BDD_PRECURSOR = 1457                  # B-domain-deleted (SQ-type) precursor
MATURE_LENGTH = 2332                  # mature factor VIII

# Regulatory elements added to make an expression cassette, approximate.
CASSETTE_OVERHEAD_BP = 530            # promoter, UTRs, polyadenylation signal

AAV_PACKAGING_LIMIT_KB = 4.7          # bounded by the wild-type genome


def coding_bp(precursor_residues: int) -> int:
    """Coding sequence length including the stop codon."""
    return precursor_residues * 3 + 3


# Mature factor VIII domain boundaries, mature numbering.
DOMAINS = [
    ("A1", 1, 336),
    ("a1", 337, 372),
    ("A2", 373, 719),
    ("a2", 720, 740),
    ("B", 741, 1648),
    ("a3", 1649, 1689),
    ("A3", 1690, 2019),
    ("C1", 2020, 2172),
    ("C2", 2173, 2332),
]


def domain_fraction(name: str) -> float:
    start, end = next((s, e) for n, s, e in DOMAINS if n == name)
    return (end - start + 1) / MATURE_LENGTH


if __name__ == "__main__":
    full_kb = coding_bp(FULL_LENGTH_PRECURSOR) / 1000
    bdd_kb = coding_bp(BDD_PRECURSOR) / 1000
    cassette_kb = (coding_bp(BDD_PRECURSOR) + CASSETTE_OVERHEAD_BP) / 1000

    print(f"full-length coding sequence      {full_kb:.3f} kb")
    print(f"B-domain-deleted coding sequence {bdd_kb:.3f} kb")
    print(f"cassette as packaged (approx.)   {cassette_kb:.3f} kb")
    print(f"AAV packaging limit              {AAV_PACKAGING_LIMIT_KB:.1f} kb")
    print()
    print(f"full-length exceeds the limit by "
          f"{(full_kb / AAV_PACKAGING_LIMIT_KB - 1) * 100:.0f}%")
    print(f"B domain is {domain_fraction('B') * 100:.0f}% of the mature sequence")
    print(f"C1 + C2 are {(domain_fraction('C1') + domain_fraction('C2')) * 100:.0f}%"
          " of the mature sequence and are retained in every construct")
