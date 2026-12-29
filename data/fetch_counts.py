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

DELIVERY = '("drug delivery" OR "gene therapy" OR "gene delivery")'
DELIVERY_BROAD = '("drug delivery" OR "gene therapy" OR "gene delivery" OR "therapeutic")'
HAEM = '("hemophilia" OR "haemophilia" OR "factor VIII")'

PLATFORMS = [
    ("AAV vectors", '("adeno-associated virus" OR "adeno-associated viral")', DELIVERY),
    ("Lipid nanoparticles", '("lipid nanoparticle" OR "lipid nanoparticles")', DELIVERY),
    ("Virus-like particles", '("virus-like particle" OR "virus-like particles")', DELIVERY),
    ("Extracellular vesicles",
     '("extracellular vesicle" OR "extracellular vesicles" OR "exosome" OR "exosomes")',
     DELIVERY),
    ("Plant virus nanoparticles",
     '("plant virus nanoparticle" OR "plant virus nanoparticles" OR '
     '"plant viral nanoparticle" OR "plant viral nanoparticles")', DELIVERY),
    ("Defective interfering particles",
     '("defective interfering particle" OR "defective interfering particles")',
     DELIVERY_BROAD),
    ("Insect-specific viruses",
     '("insect-specific virus" OR "insect-specific viruses")', DELIVERY_BROAD),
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
        qh = f"{platform} AND {HAEM}"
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
