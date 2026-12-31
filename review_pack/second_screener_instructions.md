# Instructions for the second screener

**Review:** Non-replicating in vivo gene-delivery platforms for haemophilia A
**Screener:** ______________________  **Date started:** ____________

You are the independent second screener. Your decisions are compared with the
first screener's to produce an agreement statistic. Those decisions are held in
a sealed file you must not open until you have finished.

## What to do

1. Open `data/dual_screen_sample.csv`. It holds 112 records, a 24.9 per cent
   random sample of the 450 screened, drawn with a fixed seed so the selection
   is reproducible.
2. For each record, read the title and whatever abstract you can obtain, and
   fill in `reviewer2_decision` as `included` or `excluded`.
3. For every exclusion, put one reason code in `reviewer2_reason_code`.
4. Use `reviewer2_notes` for anything you were unsure about.
5. Do not open `data/dual_screen_key.csv` until every row is filled in.

## The inclusion rule

Include a record where **a factor VIII expression cassette or factor VIII
protein is deliberately delivered** to a recipient cell or tissue **by a
non-replicating carrier capable of systemic or local in vivo administration
without ex vivo cell handling**, with a **reported cellular, animal or human
outcome** in haemophilia A or a haemophilia A model.

Apply that sentence as written, not a remembered summary of it. Three traps,
each of which caught the first screen:

- **Borderline goes to full text, not to exclusion.** If the abstract does not
  settle it, mark it included and note why; it will be resolved at full text.
- **An unfamiliar carrier is not automatically out of scope.** If a record
  names a delivery route you do not recognise, record the route in the notes
  rather than excluding it under E4. The platform list is revisable; a wrongly
  excluded record is not.
- **Read the whole title.** The record that did most damage to the first draft
  names lentiviral gene therapy, haemophilia A mice and non-human primates in
  its title, and was excluded anyway.

## Reason codes

| Code | Meaning |
|---|---|
| E1 | Publication type carries no primary data: review, editorial, comment, guideline |
| E1b | Narrative review or commentary |
| E2 | No factor VIII expression cassette or factor VIII protein as the delivered cargo |
| E3 | Ex vivo cell handling required, including haematopoietic stem cell gene therapy |
| E4 | Carrier is not a discrete non-replicating particulate or vector route |
| E5 | No reported cellular, animal or human outcome |
| E6 | Ex vivo cell therapy or in vitro production work |

Records excluded under E2 or E3 in a haemophilia A context are adjacent
evidence and are reported separately, not discarded. Mark them E2 or E3 and
note that they are adjacent.

## When you are done

Run, from the repository root:

```
python data/cohen_kappa.py
```

It prints observed agreement, Cohen's kappa with a 95 per cent confidence
interval, and lists every disagreement.

## Then

Work through the disagreements with the first screener, with the written
inclusion rule in front of you rather than either reading of it. Anything you
cannot settle goes to a third reviewer. The review reports the number of
disagreements, how many went to the third reviewer, and the kappa with its
interval, whatever it turns out to be.

A low kappa is a finding, not a failure. It is reported as it falls.
