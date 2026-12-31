"""Expand the economic search beyond the original PubMed-only query.

Runs a corrected economic query in PubMed and the same concept in Europe PMC,
which indexes PubMed plus preprints and other sources, and reports what each
adds. Records whether any manufacturing cost-of-goods study exists.
"""
import json, time, urllib.parse, urllib.request, csv

EU = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
PM = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

def pubmed(term, retmax=1000):
    u = PM + "?" + urllib.parse.urlencode({"db":"pubmed","term":term,"retmode":"json","retmax":retmax})
    with urllib.request.urlopen(u, timeout=60) as r:
        d = json.load(r)["esearchresult"]
    time.sleep(0.45)
    return int(d["count"]), d.get("idlist", [])

def epmc(q, pagesize=25):
    u = EU + "?" + urllib.parse.urlencode({"query":q,"format":"json","pageSize":pagesize})
    with urllib.request.urlopen(u, timeout=60) as r:
        d = json.load(r)
    time.sleep(0.4)
    return d.get("hitCount",0), d.get("resultList",{}).get("result",[])

IND = ('("Hemophilia A"[MeSH Terms] OR hemophilia[tiab] OR haemophilia[tiab] OR hemophilic[tiab] '
       'OR haemophilic[tiab] OR "factor VIII"[tiab] OR FVIII[tiab] OR F8[tiab])')
ECON_OLD = '(cost[tiab] OR "cost-effectiveness"[tiab] OR economic[tiab])'
ECON_NEW = ('("Costs and Cost Analysis"[MeSH Terms] OR "Economics, Pharmaceutical"[MeSH Terms] '
            'OR cost*[tiab] OR econom*[tiab] OR "cost-effectiveness"[tiab] OR "cost effectiveness"[tiab] '
            'OR "budget impact"[tiab] OR QALY[tiab] OR "willingness to pay"[tiab] OR price[tiab] '
            'OR pricing[tiab] OR reimburse*[tiab] OR affordab*[tiab] OR "value-based"[tiab] '
            'OR "health technology assessment"[tiab] OR microcost*[tiab])')
GT = '("gene therapy"[tiab] OR "gene transfer"[tiab] OR "gene delivery"[tiab] OR vector*[tiab])'
COGS = '("cost of goods"[tiab] OR "cost-of-goods"[tiab] OR COGS[tiab] OR "manufacturing cost*"[tiab] OR "production cost*"[tiab])'

rows = []
for label, term in [
  ("PubMed, original economic query", f"{IND} AND {GT} AND {ECON_OLD}"),
  ("PubMed, corrected economic query", f"{IND} AND {GT} AND {ECON_NEW}"),
  ("PubMed, cost of goods, haemophilia", f"{IND} AND {COGS}"),
  ("PubMed, cost of goods, gene therapy any indication", f"{GT} AND {COGS}"),
]:
    c, ids = pubmed(term)
    rows.append({"source":"PubMed","query":label,"count":c,"ids":" ".join(ids[:300])})
    print(f"{label:52s} {c:6d}")

for label, q in [
  ("Europe PMC, economics of haemophilia gene therapy",
   '(hemophilia OR haemophilia) AND ("gene therapy" OR "gene transfer") AND (cost OR economic OR "cost-effectiveness" OR price OR reimbursement)'),
  ("Europe PMC, cost of goods, haemophilia",
   '(hemophilia OR haemophilia) AND ("cost of goods" OR "manufacturing cost" OR "production cost")'),
  ("Europe PMC, cost of goods, gene therapy any indication",
   '("gene therapy" OR "gene transfer") AND ("cost of goods" OR "manufacturing cost" OR "production cost")'),
  ("Europe PMC, preprints only, haemophilia gene therapy economics",
   'SRC:PPR AND (hemophilia OR haemophilia) AND ("gene therapy" OR "gene transfer") AND (cost OR economic)'),
]:
    c, res = epmc(q)
    rows.append({"source":"Europe PMC","query":label,"count":c,
                 "ids":" ".join(f"{r.get('source')}:{r.get('id')}" for r in res[:25])})
    print(f"{label:52s} {c:6d}")
    for r in res[:6]:
        print(f"      {r.get('pubYear')} {r.get('source')}:{r.get('id')} {(r.get('title') or '')[:95]}")

with open("data/economic_expanded.csv","w",newline="",encoding="utf-8") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("\nwrote data/economic_expanded.csv")
