"""Regenerate Table1.xlsx of PMC12170642 with NumPy's legacy generator and compare every cell.

One program: np.random.seed(42), then the ten columns in spreadsheet order. Numeric columns are
np.random.normal(mean, sd, 84) (published to 2 decimals), Gender and History of Falls are
np.random.choice(..., 84, p=...). Writes compare.csv; exits non-zero on any mismatch.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 84
TOL = 0.005 + 1e-9          # half the printed rounding step (2 decimals)

# (column, mean, sd) for the numeric columns; "Gender" and "History of Falls" are categorical.
# The means and SDs of the first five numeric columns and the last three are the "Mean +- SD"
# printed in the paper's Table 1; Cognitive Function Score (slums) is the exception (see README).
RECIPE = [
    ("Age (years)", 72.54, 6.32),
    ("Gender", ("Male", "Female"), 0.429),                  # p(Male); any value in (0.4271, 0.4895) works
    ("BMI (kg/m²)", 25.74, 3.18),
    ("Cognitive Function Score (slums)", 26.54, 2.32),
    ("Fear of Falling Score (FES-I)", 22.67, 5.31),
    ("Balance Performance (BBS)", 46.82, 7.12),
    ("History of Falls", ("Yes", "No"), 0.26),              # p(Yes); any value in (0.2579, 0.2692) works
    ("Physical Activity Level (METs)", 2568.34, 721.45),
    ("Medications", 4.25, 1.23),
    ("Chronic Conditions", 2.35, 0.87),
]

rs = np.random.RandomState(42)
generated = {}
for col, a, b in RECIPE:
    if isinstance(a, tuple):                                # np.random.choice(labels, 84, p=[p, 1 - p])
        generated[col] = rs.choice(list(a), N, p=[b, 1 - b])
    else:                                                   # np.random.normal(mean, sd, 84)
        generated[col] = rs.normal(a, b, N)

with open(HERE / "PMC12170642-falls-balance-cognition.csv", newline="", encoding="utf-8") as f:
    pub = list(csv.DictReader(f))
assert len(pub) == N

header = ["Participant"]
for col, *_ in RECIPE:
    header += [f"{col}_published", f"{col}_generated", f"{col}_diff"]
out = []
tally = {}
for i, r in enumerate(pub):
    row = {"Participant": r["Participant"]}
    for col, a, _ in RECIPE:
        g = generated[col][i]
        if isinstance(a, tuple):
            p = r[col]
            ok = p == g
            row[f"{col}_published"], row[f"{col}_generated"], row[f"{col}_diff"] = p, g, ""
        else:
            p = float(r[col])
            g = float(g)
            d = p - g
            ok = abs(d) <= TOL
            row[f"{col}_published"], row[f"{col}_generated"] = r[col], repr(g)
            row[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        tally.setdefault(col, [0, 0])
        tally[col][0] += bool(ok)
        tally[col][1] += 1
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, header)
    w.writeheader()
    w.writerows(out)

ok = sum(v[0] for v in tally.values())
n = sum(v[1] for v in tally.values())
for col, (k, m) in tally.items():
    print(f"{col}: {k} of {m} cells reproduced")
print(f"\n{ok} of {n} cells reproduced.")
sys.exit(0 if ok == n else 1)
