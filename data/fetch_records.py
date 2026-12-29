"""Retrieve and deduplicate the haemophilia-scope records for screening.

Runs the three haemophilia A queries that returned hits on 29 December 2026,
records every PMID, deduplicates across queries, and writes a screening
worksheet containing the fields a title/abstract screen needs.

Outputs
    data/records_raw.tsv        one row per unique record
    data/records_abstracts.tsv  pmid and abstract, for ambiguous records

Needs outbound access to eutils.ncbi.nlm.nih.gov.
"""
import csv
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
DELIVERY = ('(delivery[Title/Abstract] OR therapeutic*[Title/Abstract] OR '
            '"gene therapy"[Title/Abstract] OR "gene transfer"[Title/Abstract])')
HAEM = ('("hemophilia A"[Title/Abstract] OR "haemophilia A"[Title/Abstract] OR '
        '"factor VIII"[Title/Abstract] OR FVIII[Title/Abstract])')

QUERIES = {
    "AAV": '("adeno-associated virus"[Title/Abstract] OR AAV[Title/Abstract])',
    "LNP": ('("lipid nanoparticle"[Title/Abstract] OR "lipid nanoparticles"'
            '[Title/Abstract] OR LNP[Title/Abstract] OR LNPs[Title/Abstract])'),
    "VLP": ('("virus-like particle"[Title/Abstract] OR "virus-like particles"'
            '[Title/Abstract] OR VLP[Title/Abstract] OR VLPs[Title/Abstract])'),
    "EV": ('("extracellular vesicle"[Title/Abstract] OR "extracellular vesicles"'
           '[Title/Abstract] OR exosome*[Title/Abstract])'),
    "PVNP": ('("plant virus nanoparticle"[Title/Abstract] OR "plant virus '
             'nanoparticles"[Title/Abstract] OR "plant viral nanoparticle"'
             '[Title/Abstract] OR "plant viral nanoparticles"[Title/Abstract])'),
    "DIP": ('("defective interfering particle"[Title/Abstract] OR "defective '
            'interfering particles"[Title/Abstract] OR "defective viral genome"'
            '[Title/Abstract] OR "defective viral genomes"[Title/Abstract])'),
    "ISV": ('("insect-specific virus"[Title/Abstract] OR "insect-specific '
            'viruses"[Title/Abstract] OR "insect-specific flavivirus"'
            '[Title/Abstract] OR "insect-specific flaviviruses"[Title/Abstract])'),
}


def esearch(term):
    pmids, start = [], 0
    while True:
        url = f"{EUTILS}/esearch.fcgi?" + urllib.parse.urlencode(
            {"db": "pubmed", "term": term, "retmax": 500, "retstart": start})
        with urllib.request.urlopen(url, timeout=60) as fh:
            root = ET.parse(fh).getroot()
        total = int(root.findtext("Count"))
        got = [e.text for e in root.findall(".//IdList/Id")]
        pmids += got
        start += len(got)
        time.sleep(0.4)
        if start >= total or not got:
            return pmids, total


def efetch(pmids):
    out = {}
    for i in range(0, len(pmids), 50):
        url = f"{EUTILS}/efetch.fcgi"
        data = urllib.parse.urlencode(
            {"db": "pubmed", "id": ",".join(pmids[i:i + 50]),
             "retmode": "xml", "tool": "beyond-aav-scoping-review",
             "email": "0716438x@students.wits.ac.za"}).encode()
        req = urllib.request.Request(
            url, data=data,
            headers={"User-Agent": "beyond-aav-scoping-review/1.0"})
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=120) as fh:
                    root = ET.parse(fh).getroot()
                break
            except Exception as exc:
                if attempt == 4:
                    raise
                print(f"  retry {attempt + 1} after {exc}")
                time.sleep(3 * (attempt + 1))
        for art in root.findall(".//PubmedArticle"):
            pmid = art.findtext(".//PMID")
            title = "".join(art.find(".//ArticleTitle").itertext()) \
                if art.find(".//ArticleTitle") is not None else ""
            abstract = " ".join(
                "".join(t.itertext()) for t in art.findall(".//AbstractText"))
            year = art.findtext(".//PubDate/Year") or \
                art.findtext(".//PubDate/MedlineDate") or ""
            types = ";".join(t.text for t in art.findall(".//PublicationType"))
            out[pmid] = {"pmid": pmid, "year": year[:4], "types": types,
                         "title": " ".join(title.split()),
                         "abstract": " ".join(abstract.split())}
        time.sleep(0.4)
    return out


if __name__ == "__main__":
    hits, totals = {}, {}
    for name, block in QUERIES.items():
        term = f"{block} AND {DELIVERY} AND {HAEM}"
        pmids, total = esearch(term)
        hits[name] = pmids
        totals[name] = total
        print(f"{name:6}{total:>6} hits")

    instances = sum(len(v) for v in hits.values())
    owners = {}
    for name, pmids in hits.items():
        for p in pmids:
            owners.setdefault(p, []).append(name)
    print(f"\nraw hit instances {instances}; unique records {len(owners)}; "
          f"duplicates removed {instances - len(owners)}")

    meta = efetch(sorted(owners))
    with open("data/records_raw.tsv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["pmid", "queries", "year", "types", "title"])
        for p in sorted(owners, key=lambda x: int(x)):
            m = meta.get(p, {})
            w.writerow([p, "|".join(owners[p]), m.get("year", ""),
                        m.get("types", ""), m.get("title", "")])
    with open("data/records_abstracts.tsv", "w", newline="",
              encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["pmid", "abstract"])
        for p in sorted(owners, key=lambda x: int(x)):
            w.writerow([p, meta.get(p, {}).get("abstract", "")])
    print("wrote data/records_raw.tsv and data/records_abstracts.tsv")
