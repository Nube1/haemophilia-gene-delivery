"""Cohen's kappa for the dual-screened sample, with a 95% confidence interval.

Run after the second reviewer has completed data/dual_screen_sample.csv:

    python data/cohen_kappa.py
"""
import csv, math

s = {r['pmid']: r['reviewer2_decision'].strip().lower()
     for r in csv.DictReader(open('data/dual_screen_sample.csv', encoding='utf-8'))}
k = {r['pmid']: r['reviewer1_decision'].strip().lower()
     for r in csv.DictReader(open('data/dual_screen_key.csv', encoding='utf-8'))}

pairs = [(k[p], s[p]) for p in k if s.get(p)]
if not pairs:
    raise SystemExit('No second-reviewer decisions recorded yet.')

n = len(pairs)
labels = sorted({x for pr in pairs for x in pr})
obs = sum(1 for a, b in pairs if a == b) / n
exp = sum((sum(1 for a, _ in pairs if a == L) / n) *
          (sum(1 for _, b in pairs if b == L) / n) for L in labels)
kappa = (obs - exp) / (1 - exp) if exp < 1 else float('nan')
se = math.sqrt(obs * (1 - obs) / (n * (1 - exp) ** 2)) if exp < 1 else float('nan')

print(f'records compared      {n}')
print(f'observed agreement    {obs:.3f}')
print(f'expected agreement    {exp:.3f}')
print(f"Cohen's kappa         {kappa:.3f}  (95% CI {kappa-1.96*se:.3f} to {kappa+1.96*se:.3f})")
print('\nDisagreements:')
for p in k:
    if s.get(p) and k[p].strip().lower() != s[p]:
        print(f'  {p}: reviewer 1 {k[p]}, reviewer 2 {s[p]}')
