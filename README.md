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
