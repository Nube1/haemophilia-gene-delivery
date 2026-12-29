"""Trial-registry probe for the haemophilia A delivery platforms.

The review's claim that no non-AAV in vivo platform has produced human FVIII
rests on published literature. A registered but unpublished trial would not
appear in PubMed, so this queries ClinicalTrials.gov for each platform and
writes the result alongside the PubMed counts.
"""
import csv
import json
import time
import urllib.parse
import urllib.request

API = "https://clinicaltrials.gov/api/v2/studies"
UA = {"User-Agent": "beyond-aav-scoping-review (0716438x@students.wits.ac.za)"}

# platform label -> intervention search terms
PLATFORMS = {
    "AAV (benchmark)": ["adeno-associated", "AAV"],
    "LNP": ["lipid nanoparticle", "LNP", "mRNA"],
    "VLP": ["virus-like particle", "VLP"],
    "EV": ["extracellular vesicle", "exosome"],
    "PVNP": ["plant virus", "plant-derived"],
    "DIP": ["defective interfering"],
    "ISV": ["insect-specific virus"],
    "Ex vivo lentiviral": ["lentiviral", "lentivirus"],
}
CONDITION = "Hemophilia A"


def query(condition, intervention):
    """Return the studies matching one condition and intervention term."""
    params = {
        "query.cond": condition,
        "query.intr": intervention,
        "pageSize": 200,
        "format": "json",
        "fields": "NCTId,BriefTitle,OverallStatus,Phase,StartDate,"
                  "InterventionName,LeadSponsorName",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as fh:
                return json.load(fh).get("studies", [])
        except Exception as exc:          # transient API errors
            if attempt == 3:
                raise
            print(f"  retry {attempt + 1} after {exc}")
            time.sleep(3 * (attempt + 1))
    return []


def main():
    rows, summary = [], []
    for platform, terms in PLATFORMS.items():
        seen = {}
        for term in terms:
            print(f"{platform}: {term}")
            for study in query(CONDITION, term):
                p = study.get("protocolSection", {})
                nct = p.get("identificationModule", {}).get("nctId", "")
                if not nct or nct in seen:
                    continue
                status = p.get("statusModule", {})
                design = p.get("designModule", {})
                arms = p.get("armsInterventionsModule", {})
                seen[nct] = {
                    "platform": platform,
                    "matched_term": term,
                    "nct_id": nct,
                    "title": p.get("identificationModule", {})
                              .get("briefTitle", ""),
                    "status": status.get("overallStatus", ""),
                    "phase": ";".join(design.get("phases", []) or []),
                    "start": status.get("startDateStruct", {}).get("date", ""),
                    "sponsor": p.get("sponsorCollaboratorsModule", {})
                                .get("leadSponsor", {}).get("name", ""),
                    "interventions": ";".join(
                        i.get("name", "")
                        for i in arms.get("interventions", []) or []),
                }
            time.sleep(1)
        rows.extend(seen.values())
        summary.append((platform, len(seen)))
        print(f"  -> {len(seen)} unique registered studies")

    cols = ["platform", "matched_term", "nct_id", "title", "status", "phase",
            "start", "sponsor", "interventions"]
    with open("registry_records.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    with open("registry_counts.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["platform", "registered_studies"])
        w.writerows(summary)
    print("\nSummary")
    for platform, n in summary:
        print(f"  {platform:22s} {n}")
    print(f"\n{len(rows)} records written to registry_records.csv")


if __name__ == "__main__":
    main()
