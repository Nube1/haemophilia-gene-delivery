"""Structure-level assessment of the factor VIII cargo.

Retrieves the predicted model for the F8 gene product from the AlphaFold
Protein Structure Database and an experimental factor VIII structure from the
PDB, records per-residue confidence across the domains that every therapeutic
construct must retain, and writes a PyMOL script that renders the domain and
epitope surfaces.

Needs outbound access to alphafold.ebi.ac.uk and files.rcsb.org.

    python structure_assessment.py            # download and summarise
    pymol -cq fviii_domains.pml               # render the panels
"""
import os
import urllib.request

from cargo_architecture import DOMAINS, MATURE_LENGTH

UNIPROT = "P00451"                   # human coagulation factor VIII
PDB_ID = "2R7E"                      # B-domain-deleted factor VIII
AFDB_URL = f"https://alphafold.ebi.ac.uk/files/AF-{UNIPROT}-F1-model_v4.pdb"
PDB_URL = f"https://files.rcsb.org/download/{PDB_ID}.cif"

OUT = "structures"
SIGNAL_PEPTIDE = 19                  # precursor numbering is mature + 19


def fetch(url: str, path: str) -> str:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        urllib.request.urlretrieve(url, path)
    return path


def plddt_by_residue(pdb_path: str) -> dict:
    """AlphaFold writes per-residue confidence into the B-factor column."""
    scores = {}
    with open(pdb_path) as fh:
        for line in fh:
            if line.startswith("ATOM") and line[12:16].strip() == "CA":
                scores[int(line[22:26])] = float(line[60:66])
    return scores


def summarise(scores: dict) -> None:
    print(f"{'domain':8} {'residues':>12} {'mean pLDDT':>11} {'% below 70':>11}")
    for name, start, end in DOMAINS:
        vals = [scores[r + SIGNAL_PEPTIDE] for r in range(start, end + 1)
                if r + SIGNAL_PEPTIDE in scores]
        if not vals:
            continue
        low = sum(1 for v in vals if v < 70) / len(vals) * 100
        print(f"{name:8} {f'{start}-{end}':>12} {sum(vals) / len(vals):>11.1f}"
              f" {low:>11.1f}")


PML = """
# Domain and epitope surfaces of factor VIII.
load {af}, fviii_pred
load {exp}, fviii_exp
hide everything
bg_color white
set ray_opaque_background, 1
set surface_quality, 1

# Mature numbering is precursor numbering minus {sp}.
{selections}

show surface, fviii_pred
color grey80, fviii_pred
color grey40, sel_C1
color grey60, sel_C2
color grey90, sel_B

set_view (1,0,0, 0,1,0, 0,0,1, 0,0,-400, 0,0,0, 200,600,0)
orient fviii_pred
png fviii_domains_predicted.png, width=2400, height=1800, dpi=300, ray=1

hide everything
show cartoon, fviii_exp
color grey50, fviii_exp
orient fviii_exp
png fviii_experimental.png, width=2400, height=1800, dpi=300, ray=1
"""


def write_pml(af_path: str, exp_path: str) -> None:
    sels = "\n".join(
        f"select sel_{name}, fviii_pred and resi "
        f"{start + SIGNAL_PEPTIDE}-{end + SIGNAL_PEPTIDE}"
        for name, start, end in DOMAINS)
    with open("fviii_domains.pml", "w") as fh:
        fh.write(PML.format(af=af_path, exp=exp_path, sp=SIGNAL_PEPTIDE,
                            selections=sels))


if __name__ == "__main__":
    af = fetch(AFDB_URL, f"{OUT}/AF-{UNIPROT}-F1.pdb")
    exp = fetch(PDB_URL, f"{OUT}/{PDB_ID}.cif")
    print(f"mature factor VIII, {MATURE_LENGTH} residues\n")
    summarise(plddt_by_residue(af))
    write_pml(af, exp)
    print("\nwrote fviii_domains.pml; render with: pymol -cq fviii_domains.pml")
