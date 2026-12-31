"""Quantify how much the original indication and delivery blocks missed.

Runs each platform block twice against PubMed: once with the blocks as
originally executed, once with the corrected blocks the protocol specifies.
Reports the records the original strategy could not have retrieved.
"""
import json, time, urllib.parse, urllib.request, csv, sys

E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def esearch(term, retmax=2000):
    url = E + "esearch.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "term": term, "retmode": "json", "retmax": retmax})
    with urllib.request.urlopen(url, timeout=60) as r:
        d = json.load(r)["esearchresult"]
    time.sleep(0.45)
    return int(d["count"]), d.get("idlist", [])

IND_OLD = '("hemophilia A"[tiab] OR "haemophilia A"[tiab] OR "factor VIII"[tiab] OR FVIII[tiab])'
IND_NEW = ('("Hemophilia A"[MeSH Terms] OR "hemophilia A"[tiab] OR "haemophilia A"[tiab] '
           'OR hemophilia[tiab] OR haemophilia[tiab] OR hemophilic[tiab] OR haemophilic[tiab] '
           'OR "haemophilic arthropathy"[tiab] OR "hemophilic arthropathy"[tiab] '
           'OR "factor VIII"[tiab] OR FVIII[tiab] OR F8[tiab])')

DEL_OLD = '(delivery[tiab] OR therapeutic*[tiab] OR "gene therapy"[tiab] OR "gene transfer"[tiab])'
DEL_NEW = ('(delivery[tiab] OR deliver*[tiab] OR therapeutic*[tiab] OR "gene therapy"[tiab] '
           'OR "gene transfer"[tiab] OR "gene delivery"[tiab] OR transduc*[tiab] OR transfect*[tiab] '
           'OR encapsulat*[tiab] OR vector*[tiab] OR nanocarrier*[tiab] OR "gene editing"[tiab])')

PLAT = {
 "AAV": '("adeno-associated virus"[tiab] OR AAV[tiab])',
 "In vivo LV": '("lentiviral vector"[tiab] OR "lentiviral vectors"[tiab] OR lentivirus[tiab] OR lentiviruses[tiab] OR lentivir*[tiab])',
 "LNP": '("lipid nanoparticle"[tiab] OR "lipid nanoparticles"[tiab] OR LNP[tiab] OR LNPs[tiab])',
 "VLP": '("virus-like particle"[tiab] OR "virus-like particles"[tiab] OR VLP[tiab] OR VLPs[tiab])',
 "EV": '("extracellular vesicle"[tiab] OR "extracellular vesicles"[tiab] OR exosome*[tiab] OR microvesicle*[tiab])',
 "PVNP": '("plant virus nanoparticle"[tiab] OR "plant viral nanoparticle"[tiab] OR "cowpea mosaic virus"[tiab] OR "tobacco mosaic virus"[tiab])',
 "DIP": '("defective interfering particle"[tiab] OR "defective interfering particles"[tiab] OR "defective interfering"[tiab])',
 "ISV": '("insect-specific virus"[tiab] OR "insect specific virus"[tiab] OR "insect-specific viruses"[tiab])',
}

rows = []
print(f"{'platform':12s} {'old':>6s} {'new':>6s} {'added':>6s}")
for name, blk in PLAT.items():
    c_old, ids_old = esearch(f"{blk} AND {DEL_OLD} AND {IND_OLD}")
    c_new, ids_new = esearch(f"{blk} AND {DEL_NEW} AND {IND_NEW}")
    added = sorted(set(ids_new) - set(ids_old), key=int, reverse=True)
    rows.append({"platform": name, "count_original_blocks": c_old,
                 "count_corrected_blocks": c_new, "added": len(added),
                 "added_pmids": " ".join(added[:400])})
    print(f"{name:12s} {c_old:6d} {c_new:6d} {len(added):6d}")

with open("data/block_sensitivity.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)
print("\nwrote data/block_sensitivity.csv")
