# haemophilia-gene-delivery

Analysis code for "Beyond AAV: a scoping review and evidence-gap map of
non-replicating gene-delivery platforms for haemophilia A".

## Layout

    figures.py                  Figures 1 to 4 of the paper
    cargo_architecture.py       Cargo size and domain calculations behind Figures 2 and 3
    structure_assessment.py     AlphaFold and PyMOL protocol for the structural panel
    data/pubmed_counts.csv      Platform literature counts, retrieved 2026-12-29
    data/fetch_counts.py        Reproduces the counts from PubMed E-utilities
    model/cost_threshold.py     Durability-adjusted value model
    model/model_figure.py       Figure 5

## Data

`data/pubmed_counts.csv` holds, for each platform, the number of PubMed records
matching a common query template, once for therapeutic delivery in general and
once for haemophilia A and factor VIII. The counts are an upper bound on
relevant literature: a term match is not a relevance judgement. Where the
haemophilia A count was small enough to read in full, every record was screened
by hand, and the screened counts are reported in the paper.

## Model

`model/cost_threshold.py` answers the question the programme charter puts first,
which is what an alternative platform would have to cost. It takes the annual
cost of standard of care as its input, together with the rate at which GENEr8-1
participants returned to prophylaxis, and returns the maximum price a one-time
therapy can carry as a function of how long its effect lasts, and the maximum
per-dose price a redosable platform can carry at a given dosing frequency.

It does not contain a cost of goods figure for any platform, because none has
been published. It states what that figure would have to be.

Published inputs:

- Ten Ham et al. 2022, HemaSphere 6(2):e679, maximum value-based price for
  valoctocogene roxaparvovec, used as a calibration check
- Leavitt et al. 2026, Res Pract Thromb Haemost 10(3):103416, return to
  prophylaxis in GENEr8-1

## Running

    python figures.py
    python cargo_architecture.py
    python model/cost_threshold.py
    python model/model_figure.py
    python data/fetch_counts.py          # needs network access to NCBI

`structure_assessment.py` needs access to alphafold.ebi.ac.uk and
files.rcsb.org, and writes a PyMOL script for the structural panel.

## Revision, December 2026

This revision follows a critical review of the manuscript. Three things changed.

In vivo lentiviral vectors were added as a platform. They meet the inclusion rule
used throughout, a discrete particulate carrier that can be given systemically in
vivo without ex vivo cell handling, and leaving them out was an error rather than
a boundary. The query returned 113 haemophilia A records. Thirteen met the
eligibility criteria and are listed in `data/lentiviral_included.csv`. They run
from 2003 to 2026 and include correction in mice, large-animal data in dogs and
normal-range factor VIII activity in non-human primates.

The search strings in `data/fetch_counts.py` and `data/pubmed_counts.csv` were
wrong. Earlier releases used unfielded terms and a wider indication block, so the
repository did not reproduce the counts printed in the paper. Both now carry the
Title/Abstract blocks reported in Supplement S1.1, and the haemophilia query is
the general query combined with the indication block rather than the platform
block combined with it.

The claims that rested on absence have been withdrawn or restated. The
sensitivity probe retrieved a record the primary screen missed, which shows the
search produces false negatives at an unquantified rate. Counts of zero records
are the output of this search and are not evidence that no such work exists.

Counts were taken through a PubMed connector on the dates in
`data/pubmed_counts.csv`. `data/fetch_counts.py` reproduces them from NCBI
E-utilities wherever that host is reachable.

### Still outstanding

The search remains single-database, single-reviewer and unregistered. A rebuild
to PRISMA-S standard across at least three databases plus preprints, the trial
registries beyond ClinicalTrials.gov, a dual-screened sample with an agreement
statistic, and an economic and health technology assessment search are all still
to do.
