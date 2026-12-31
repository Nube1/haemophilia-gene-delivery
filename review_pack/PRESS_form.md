# PRESS 2015 peer review of the search strategy

**Review:** Non-replicating in vivo gene-delivery platforms for haemophilia A
**Strategy author:** R. Mahomane
**Reviewer:** ______________________  **Date:** ____________
**Reviewer's role:** information specialist not otherwise involved in this review

The strategy below is the one actually run. Please assess it against the six
PRESS 2015 domains. Record every revision you recommend, including those the
authors decline, so the completed form can be published with the review.

---

## The strategy as executed

**Database:** MEDLINE via PubMed. **Field:** Title/Abstract unless stated.
**Structure:** platform block AND delivery block AND indication block.

**Indication block (as run)**
`"hemophilia A"[Title/Abstract] OR "haemophilia A"[Title/Abstract] OR "factor VIII"[Title/Abstract] OR FVIII[Title/Abstract]`

**Delivery block (as run)**
`delivery[Title/Abstract] OR therapeutic*[Title/Abstract] OR "gene therapy"[Title/Abstract] OR "gene transfer"[Title/Abstract]`

**Platform blocks (as run)**
| Platform | Block |
|---|---|
| AAV | `"adeno-associated virus"[Title/Abstract] OR AAV[Title/Abstract]` |
| In vivo LV | `"lentiviral vector"[tiab] OR "lentiviral vectors"[tiab] OR lentivirus[tiab] OR lentiviruses[tiab]` |
| LNP | `"lipid nanoparticle"[tiab] OR "lipid nanoparticles"[tiab] OR LNP[tiab] OR LNPs[tiab]` |
| VLP | see S1.1 |
| EV | see S1.1 |
| PVNP | see S1.1 |
| DIP | see S1.1 |
| ISV | see S1.1 |

Full verbatim strings and execution dates: Supplement S1.1 and `data/pubmed_counts.csv`.

---

## Known defects, declared in advance

These are already documented. Please assess whether the proposed corrections
are sufficient, and add anything they miss.

1. **No controlled vocabulary in the strategy as run.** Free text only. At
   revision the four zero-count platforms were re-tested with subject headings
   and the zeros held, however the main strategy was never rebuilt on them.
2. **Truncation used inconsistently; no proximity operators anywhere.** The
   delivery block truncates (`therapeutic*`, and `exosome*` in one platform
   block), however the platform and indication blocks spell variants out by
   hand (`"lentiviral vector" OR "lentiviral vectors"`) rather than truncating,
   so coverage of word endings is uneven across the three blocks.
3. **Indication block too narrow.** One known-relevant record fails on this
   block alone while passing the platform and delivery blocks. Missing at
   minimum: the disease subject heading, haemophilia without the letter A,
   the adjectival forms, haemophilic arthropathy, and the gene symbol F8.
4. **Delivery block has no synonyms** for transduction, transfection,
   encapsulation or vector-mediated administration.
5. **Seed-set validation retrieved five of six** known-relevant records.

---

## PRESS 2015 domains

For each: **No revision / Revision suggested / Revision required**, then the specific change.

### 1. Translation of the research question
Does the strategy match the question (population, concept, context)? Are
concepts missing or over-represented?

Assessment: ______________________________________________

Revisions: _______________________________________________

### 2. Boolean and proximity operators
Correct use of AND, OR, NOT. Nesting and parentheses. Any operator misuse that
silently narrows the result.

Assessment: ______________________________________________

Revisions: _______________________________________________

### 3. Subject headings
Are the right headings used, exploded where appropriate, and paired with text
words? (The strategy as run uses none.)

Assessment: ______________________________________________

Revisions: _______________________________________________

### 4. Text word searching
Synonyms, acronyms, spelling variants, truncation, proximity, field choice.
Title/Abstract only may be too restrictive.

Assessment: ______________________________________________

Revisions: _______________________________________________

### 5. Spelling, syntax and line numbers
Typographical errors, wrong field tags, broken line references.

Assessment: ______________________________________________

Revisions: _______________________________________________

### 6. Limits and filters
Any date, language, species or publication-type limit, and whether it is
justified. (No limits were applied.)

Assessment: ______________________________________________

Revisions: _______________________________________________

---

## Overall

Is this strategy fit to support conclusions that rest on reported absences?

[ ] Yes  [ ] Yes with the revisions above  [ ] No, rebuild required

Reviewer signature: ______________________  Date: ____________
