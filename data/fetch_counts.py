"""Reproduce data/pubmed_counts.csv from PubMed.

Counts in the shipped CSV were retrieved on 2026-12-29 through a PubMed
connector. This script reproduces them against the same public index using
NCBI E-utilities, which needs outbound access to eutils.ncbi.nlm.nih.gov.

    python fetch_counts.py            # prints counts
    python fetch_counts.py -o out.csv # writes a CSV in the shipped format
"""
import argparse
import csv
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

# Blocks as reported in Supplement S1.1. Earlier releases of this file used
# unfielded terms and a wider indication block, and so did not reproduce the
# counts printed in the paper. They do now.
DELIVERY = ('(delivery[Title/Abstract] OR therapeutic*[Title/Abstract] OR '
            '"gene therapy"[Title/Abstract] OR "gene transfer"[Title/Abstract])')
DELIVERY_BROAD = DELIVERY
HAEM = ('("hemophilia A"[Title/Abstract] OR "haemophilia A"[Title/Abstract] OR '
        '"factor VIII"[Title/Abstract] OR FVIII[Title/Abstract])')

PLATFORMS = [
    ("AAV vectors",
     '("adeno-associated virus"[Title/Abstract] OR AAV[Title/Abstract])', DELIVERY),
    ("Lipid nanoparticles",
     '("lipid nanoparticle"[Title/Abstract] OR "lipid nanoparticles"[Title/Abstract] '
     'OR LNP[Title/Abstract] OR LNPs[Title/Abstract])', DELIVERY),
    ("Lentiviral vectors (in vivo)",
     '("lentiviral vector"[Title/Abstract] OR "lentiviral vectors"[Title/Abstract] '
     'OR lentivirus[Title/Abstract] OR lentiviruses[Title/Abstract])', DELIVERY),
    ("Virus-like particles",
     '("virus-like particle"[Title/Abstract] OR "virus-like particles"[Title/Abstract] '
     'OR VLP[Title/Abstract] OR VLPs[Title/Abstract])', DELIVERY),
    ("Extracellular vesicles",
     '("extracellular vesicle"[Title/Abstract] OR "extracellular vesicles"[Title/Abstract] '
     'OR exosome*[Title/Abstract])', DELIVERY),
    ("Plant virus nanoparticles",
     '("plant virus nanoparticle"[Title/Abstract] OR "plant virus nanoparticles"[Title/Abstract] '
     'OR "plant viral nanoparticle"[Title/Abstract] OR "plant viral nanoparticles"[Title/Abstract])',
     DELIVERY),
    ("Defective interfering particles",
     '("defective interfering particle"[Title/Abstract] OR '
     '"defective interfering particles"[Title/Abstract] OR '
     '"defective viral genome"[Title/Abstract] OR "defective viral genomes"[Title/Abstract])',
     DELIVERY_BROAD),
    ("Insect-specific viruses",
     '("insect-specific virus"[Title/Abstract] OR "insect-specific viruses"[Title/Abstract] '
     'OR "insect-specific flavivirus"[Title/Abstract] OR "insect-specific flaviviruses"[Title/Abstract])',
     DELIVERY_BROAD),
]


def count(term: str) -> int:
    url = f"{ESEARCH}?" + urllib.parse.urlencode(
        {"db": "pubmed", "term": term, "retmax": 0})
    with urllib.request.urlopen(url, timeout=30) as fh:
        return int(ET.parse(fh).getroot().findtext("Count"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", "--out")
    args = ap.parse_args()

    rows = []
    for name, platform, scope in PLATFORMS:
        qg = f"{platform} AND {scope}"
        qh = f"{qg} AND {HAEM}"
        cg, ch = count(qg), count(qh)
        time.sleep(0.4)          # stay inside the unauthenticated rate limit
        rows.append({"platform": name, "query_general": qg, "count_general": cg,
                     "query_haemophilia": qh, "count_haemophilia": ch,
                     "retrieved": time.strftime("%Y-%m-%d")})
        print(f"{name:32}{cg:>8}{ch:>8}")

    if args.out:
        with open(args.out, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
