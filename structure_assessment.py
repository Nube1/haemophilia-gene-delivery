"""Structure-level assessment of the factor VIII cargo.

Retrieves the predicted model for the F8 gene product from the AlphaFold
Protein Structure Database and an experimental B-domain-deleted factor VIII
structure from the PDB, records per-residue confidence across the domains that
every therapeutic construct must retain, and compares predicted confidence
with experimental coverage.

Confidence scores describe model reliability. They are not measures of
immunogenicity, folding kinetics or delivery feasibility, and no claim about
any carrier is inferred from them.

Needs outbound access to alphafold.ebi.ac.uk and files.rcsb.org.

    python structure_assessment.py
"""
import csv
import json
import os
import urllib.request

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from cargo_architecture import DOMAINS, MATURE_LENGTH

UNIPROT = "P00451"          # human coagulation factor VIII
PDB_ID = "2R7E"             # B-domain-deleted factor VIII
API = f"https://alphafold.ebi.ac.uk/api/prediction/{UNIPROT}"
PDB_URL = f"https://files.rcsb.org/download/{PDB_ID}.pdb"
OUT = "structures"
SIGNAL_PEPTIDE = 19         # precursor numbering is mature numbering + 19

plt.rcParams.update({"font.family": "serif", "font.serif": ["DejaVu Serif"],
                     "font.size": 10, "savefig.dpi": 300,
                     "savefig.bbox": "tight"})


def fetch(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
    return path


def resolve_model():
    """Ask the API for the current model version rather than assuming one."""
    with urllib.request.urlopen(API, timeout=60) as fh:
        entry = json.load(fh)[0]
    return entry["pdbUrl"], entry.get("latestVersion"), entry.get("uniprotEnd")


def ca_bfactors(pdb_path):
    """AlphaFold writes per-residue confidence into the B-factor column."""
    out = {}
    with open(pdb_path) as fh:
        for line in fh:
            if line.startswith("ATOM") and line[12:16].strip() == "CA":
                out[int(line[22:26])] = float(line[60:66])
    return out


def resolved_residues(pdb_path):
    """Residue numbers with coordinates in the experimental structure."""
    seen = set()
    with open(pdb_path) as fh:
        for line in fh:
            if line.startswith("ATOM") and line[12:16].strip() == "CA":
                seen.add(int(line[22:26]))
    return seen


def summarise(plddt, experimental):
    rows = []
    for name, start, end in DOMAINS:
        vals = [plddt[r + SIGNAL_PEPTIDE] for r in range(start, end + 1)
                if r + SIGNAL_PEPTIDE in plddt]
        if not vals:
            continue
        n = len(vals)
        cov = sum(1 for r in range(start, end + 1) if r in experimental)
        rows.append({
            "domain": name, "mature_start": start, "mature_end": end,
            "residues": n,
            "mean_plddt": round(sum(vals) / n, 1),
            "pct_very_high_90": round(100 * sum(v >= 90 for v in vals) / n, 1),
            "pct_low_below_70": round(100 * sum(v < 70 for v in vals) / n, 1),
            "pct_very_low_below_50": round(100 * sum(v < 50 for v in vals) / n, 1),
            "pct_experimental_coverage": round(100 * cov / (end - start + 1), 1),
        })
    return rows


def write_csv(rows, path):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def figure(plddt, experimental, path):
    xs = sorted(r - SIGNAL_PEPTIDE for r in plddt
                if 1 <= r - SIGNAL_PEPTIDE <= MATURE_LENGTH)
    ys = [plddt[x + SIGNAL_PEPTIDE] for x in xs]

    fig, (a, b) = plt.subplots(2, 1, figsize=(10, 4.6), sharex=True,
                               gridspec_kw={"height_ratios": [4, 1]})
    a.plot(xs, ys, color="black", linewidth=0.7)
    a.axhline(70, color="0.35", linestyle=(0, (4, 2)), linewidth=1.1)
    a.axhline(50, color="0.35", linestyle=(0, (1, 2)), linewidth=1.1)
    a.text(MATURE_LENGTH, 71.5, "70", ha="right", fontsize=8)
    a.text(MATURE_LENGTH, 51.5, "50", ha="right", fontsize=8)
    shades = ("0.88", "0.95")
    k = 0
    for name, start, end in DOMAINS:
        if end - start > 90:
            a.axvspan(start, end, color=shades[k % 2], zorder=0)
            a.text((start + end) / 2, 103, name, ha="center", fontsize=9)
            k += 1
        a.axvline(start, color="white", linewidth=0.8, zorder=1)
    a.set_ylabel("Predicted confidence (pLDDT)")
    a.set_ylim(0, 110)
    a.set_yticks([0, 25, 50, 75, 100])
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)

    b.plot([x for x in xs if x in experimental],
           [1] * sum(1 for x in xs if x in experimental),
           linestyle="none", marker="|", color="black", markersize=7)
    b.set_ylim(0.6, 1.4)
    b.set_yticks([])
    b.set_xlabel("Residue, mature factor VIII numbering")
    b.set_ylabel("PDB\n" + PDB_ID, rotation=0, ha="right", va="center",
                 fontsize=9)
    for sp in ("top", "right", "left"):
        b.spines[sp].set_visible(False)
    fig.subplots_adjust(hspace=0.08)
    fig.savefig(path)
    plt.close(fig)


if __name__ == "__main__":
    url, version, length = resolve_model()
    print(f"AlphaFold DB model version {version}, {length} residues")
    af = fetch(url, f"{OUT}/AF-{UNIPROT}-F1-v{version}.pdb")
    exp = fetch(PDB_URL, f"{OUT}/{PDB_ID}.pdb")

    plddt = ca_bfactors(af)
    experimental = {r for r in resolved_residues(exp) if r <= MATURE_LENGTH}
    rows = summarise(plddt, experimental)

    hdr = f"{'domain':7}{'residues':>10}{'mean':>8}{'%>=90':>8}{'%<70':>8}{'%<50':>8}{'%exp':>8}"
    print(hdr)
    for r in rows:
        print(f"{r['domain']:7}{r['residues']:>10}{r['mean_plddt']:>8}"
              f"{r['pct_very_high_90']:>8}{r['pct_low_below_70']:>8}"
              f"{r['pct_very_low_below_50']:>8}{r['pct_experimental_coverage']:>8}")

    write_csv(rows, "data/fviii_domain_confidence.csv")
    figure(plddt, experimental, "fig6_fviii_confidence.png")
    print("\nwrote data/fviii_domain_confidence.csv and fig6_fviii_confidence.png")
