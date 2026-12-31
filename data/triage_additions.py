"""Triage the records the corrected blocks add, to see whether any is eligible.

This is a one-reviewer triage to size the screening burden and to detect
eligible records hiding in the additions. It is not the duplicate screening
the protocol requires and is not reported as such.
"""
import csv, json, time, urllib.parse, urllib.request
E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

rows = list(csv.DictReader(open("data/block_sensitivity.csv", encoding="utf-8")))
pmids, origin = [], {}
for r in rows:
    for p in r["added_pmids"].split():
        if p not in origin:
            pmids.append(p); origin[p] = r["platform"]
print("unique added records:", len(pmids))

def summ(batch):
    u = E + "esummary.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "id": ",".join(batch), "retmode": "json"})
    with urllib.request.urlopen(u, timeout=90) as r:
        d = json.load(r)["result"]
    time.sleep(0.45)
    return d

NONPRIMARY = ("Review","Editorial","Comment","Letter","News","Biography",
              "Historical Article","Published Erratum","Guideline","Congress",
              "Practice Guideline","Retracted Publication","Preprint")

out = []
for i in range(0, len(pmids), 180):
    d = summ(pmids[i:i+180])
    for p in pmids[i:i+180]:
        rec = d.get(p)
        if not rec: continue
        types = [t for t in rec.get("pubtype", [])]
        title = rec.get("title", "")
        out.append({"pmid": p, "platform": origin[p], "year": (rec.get("pubdate") or "")[:4],
                    "types": ";".join(types), "title": title,
                    "nonprimary": any(t in NONPRIMARY for t in types)})
    print(f"  fetched {min(i+180,len(pmids))}/{len(pmids)}")

with open("data/added_records.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

prim = [r for r in out if not r["nonprimary"]]
print(f"\nnon-primary by publication type: {len(out)-len(prim)}")
print(f"remaining for title screen     : {len(prim)}")

import re
IND = re.compile(r"h[ae]moph|factor viii|fviii|\bf8\b", re.I)
DEL = re.compile(r"deliver|transduc|transfect|vector|nanoparticle|vesicle|exosome|encapsul|carrier|gene therapy|gene transfer|editing", re.I)
cand = [r for r in prim if IND.search(r["title"]) and DEL.search(r["title"])]
print(f"title mentions indication and delivery: {len(cand)}")
with open("data/added_candidates.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(cand)
for r in cand[:40]:
    print(f"   {r['platform']:10s} {r['year']} {r['pmid']} {r['title'][:95]}")
