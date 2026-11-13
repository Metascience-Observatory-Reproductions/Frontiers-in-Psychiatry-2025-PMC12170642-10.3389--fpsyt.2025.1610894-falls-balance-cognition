"""Consistency checks on the published dataset (Table1.xlsx of PMC12170642) that need no generator,
except check 1 (stream bookkeeping for the two categorical columns).

Run: python checks.py
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
with open(HERE / "PMC12170642-falls-balance-cognition.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
n = len(rows)
col = lambda c: np.array([float(r[c]) for r in rows])
txt = lambda c: np.array([r[c] for r in rows])
AGE, BMI = col("Age (years)"), col("BMI (kg/m²)")
SLUMS, FES = col("Cognitive Function Score (slums)"), col("Fear of Falling Score (FES-I)")
BBS, METS = col("Balance Performance (BBS)"), col("Physical Activity Level (METs)")
MEDS, CHRON = col("Medications"), col("Chronic Conditions")
MALE = (txt("Gender") == "Male").astype(float)
FALL = (txt("History of Falls") == "Yes").astype(float)

print("1. Threshold range of the two categorical columns (uniform draws, same seed-42 stream)")
rs = np.random.RandomState(42)
rs.normal(0, 1, 84)                                    # Age
u_gender = rs.random_sample(84)                        # Gender, 84 doubles (choice with p)
rs.normal(0, 1, 84 * 4)                                # BMI, SLUMS, FES-I, BBS
u_falls = rs.random_sample(84)                         # History of Falls
for name, u, y in (("Gender (Male)", u_gender, MALE), ("History of Falls (Yes)", u_falls, FALL)):
    lo, hi = u[y == 1].max(), u[y == 0].min()
    print(f"   {name}: published label is the first category exactly when the draw is below p, "
          f"for any p in ({lo:.4f}, {hi:.4f}); {int(y.sum())} of {n} are in the first category")

print("\n2. Table 1 'Mean +- SD' against the generator parameters and against the spreadsheet itself")
TABLE1 = [("Age (years)", AGE, 72.54, 6.32), ("BMI (kg/m²)", BMI, 25.74, 3.18),
          ("Cognitive Function Score (SLUMS)", SLUMS, 23.82, 3.10), ("Fear of Falling Score (FES-I)", FES, 22.67, 5.31),
          ("Balance Performance (BBS)", BBS, 46.82, 7.12), ("Physical Activity Level (METs)", METS, 2568.34, 721.45),
          ("Medications", MEDS, 4.25, 1.23), ("Chronic Conditions", CHRON, 2.35, 0.87)]
PARAM = {"Cognitive Function Score (SLUMS)": (26.54, 2.32)}
n_param = n_data = 0
for name, x, m, s in TABLE1:
    pm, ps = PARAM.get(name, (m, s))
    dm, ds = round(x.mean(), 2), round(x.std(ddof=1), 2)
    same_param = (pm, ps) == (m, s)
    same_data = (dm, ds) == (m, s)
    n_param += same_param
    n_data += same_data
    print(f"   {name}: Table 1 {m} +- {s}; generator parameters {pm} +- {ps}; spreadsheet {dm} +- {ds}"
          f"{'  [Table 1 = parameters]' if same_param else '  [Table 1 differs from parameters]'}")
print(f"   Table 1 equals the generator parameters in {n_param} of 8 rows and the spreadsheet's own "
      f"mean and SD in {n_data} of 8 rows")
print(f"   Gender: Table 1 36 Male / 48 Female; spreadsheet {int(MALE.sum())} / {int((1 - MALE).sum())}; "
      f"Table 1 male share 42.9% is inside the threshold range above")
print(f"   History of Falls: Table 1 40 Yes / 44 No; spreadsheet {int(FALL.sum())} / {int((1 - FALL).sum())}")

print("\n3. Values outside the ranges the paper itself defines")
print(f"   Age < 65 (inclusion: aged 65 years and older): {int((AGE < 65).sum())} of {n}, minimum {AGE.min():.2f}")
print(f"   SLUMS > 30 (scale 0-30): {int((SLUMS > 30).sum())} of {n}, maximum {SLUMS.max():.2f}")
print(f"   BBS > 56 (scale 0-56): {int((BBS > 56).sum())} of {n}, maximum {BBS.max():.2f}")
print(f"   FES-I < 16 (scale 16-64): {int((FES < 16).sum())} of {n}, minimum {FES.min():.2f}")
print(f"   Medications not a whole number (a count): {int((MEDS != np.round(MEDS)).sum())} of {n}; "
      f"Chronic Conditions not a whole number: {int((CHRON != np.round(CHRON)).sum())} of {n}")
print(f"   Chronic Conditions below 0: {int((CHRON < 0).sum())}; minimum {CHRON.min():.2f}; Medications minimum {MEDS.min():.2f}")


def ols(y, cols, names):
    X = np.column_stack([np.ones(len(y))] + cols)
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ b
    df = len(y) - X.shape[1]
    se = np.sqrt(np.diag(res @ res / df * np.linalg.inv(X.T @ X)))
    t = b / se
    p = 2 * stats.t.sf(abs(t), df)
    r2 = 1 - res @ res / ((y - y.mean()) @ (y - y.mean()))
    beta = [b[i + 1] * np.std(c, ddof=1) / np.std(y, ddof=1) for i, c in enumerate(cols)]
    return dict(b=b[1:], se=se[1:], t=t[1:], p=p[1:], r2=r2, beta=beta, df=df)


print("\n4. Table 2 (BBS on SLUMS and FES-I), recomputed from the spreadsheet")
m = ols(BBS, [SLUMS, FES], ["SLUMS", "FES-I"])
for i, (nm, pb, pbeta, pse, pt, pp) in enumerate([("Cognitive Function", 0.42, 0.35, 0.11, 3.82, 0.012),
                                                  ("Fear of Falling", -0.61, -0.47, 0.14, -4.36, 0.002)]):
    print(f"   {nm}: paper B {pb}, beta {pbeta}, SE {pse}, t {pt}, p {pp}; "
          f"spreadsheet B {m['b'][i]:.2f}, beta {m['beta'][i]:.2f}, SE {m['se'][i]:.2f}, t {m['t'][i]:.2f}, p {m['p'][i]:.3f}")
print(f"   spreadsheet R2 {m['r2']:.3f}")

print("\n5. Table 3 (hierarchical regression of BBS), recomputed from the spreadsheet (Gender: Male 0, Female 1)")
FEM = 1 - MALE
s1 = ols(BBS, [AGE, FEM, METS], None)
s2 = ols(BBS, [AGE, FEM, METS, SLUMS], None)
s3 = ols(BBS, [AGE, FEM, METS, SLUMS, FES], None)
print("   paper: Step 1 R2 0.17, Step 2 R2 0.29, Step 3 R2 0.44; "
      "Age beta -0.18 (p 0.032), Gender -0.09 (p 0.141), Physical Activity 0.21 (p 0.017), "
      "SLUMS 0.32 (p 0.002), FES-I -0.44 (p < 0.001)")
print(f"   spreadsheet: Step 1 R2 {s1['r2']:.3f}, Step 2 R2 {s2['r2']:.3f}, Step 3 R2 {s3['r2']:.3f}")
for nm, i in (("Age", 0), ("Gender", 1), ("Physical Activity", 2), ("SLUMS", 3), ("FES-I", 4)):
    src = s1 if i < 3 else (s2 if i == 3 else s3)
    print(f"   {nm}: spreadsheet beta {src['beta'][i]:.2f}, p {src['p'][i]:.3f} (in the step where it enters)")
f1 = ols(BBS, [FALL], None)
f2 = ols(BBS, [FALL, SLUMS], None)
f3 = ols(BBS, [FALL, SLUMS, FES], None)
print("   text version (fall history in Step 1): paper beta -0.28 (p 0.011), final R2 0.49; "
      f"spreadsheet beta {f1['beta'][0]:.2f} (p {f1['p'][0]:.3f}), R2 {f1['r2']:.3f} -> {f2['r2']:.3f} -> {f3['r2']:.3f}")

print("\n6. Logistic regression of History of Falls (paper: FES-I OR 1.12 p 0.002; BBS OR 0.91 p 0.008; SLUMS p 0.097)")
X = np.column_stack([np.ones(n), FES, BBS, SLUMS])
b = np.zeros(4)
for _ in range(50):
    mu = 1 / (1 + np.exp(-X @ b))
    W = mu * (1 - mu)
    step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (FALL - mu))
    b += step
    if abs(step).max() < 1e-10:
        break
se = np.sqrt(np.diag(np.linalg.inv(X.T @ (X * (mu * (1 - mu))[:, None]))))
for nm, i in (("FES-I", 1), ("BBS", 2), ("SLUMS", 3)):
    print(f"   {nm}: spreadsheet OR {np.exp(b[i]):.2f}, p {2 * stats.norm.sf(abs(b[i] / se[i])):.3f}")

print("\n7. Figure 1 (heat map of correlations, values read from the figure) against the spreadsheet")
V = {"SLUMS": SLUMS, "FES-I": FES, "BBS": BBS, "Fall": FALL, "METs": METS, "Age": AGE}
FIG = {("SLUMS", "FES-I"): -0.38, ("SLUMS", "BBS"): 0.45, ("SLUMS", "Fall"): -0.28, ("SLUMS", "METs"): 0.26,
       ("SLUMS", "Age"): 0.10, ("FES-I", "BBS"): -0.52, ("FES-I", "Fall"): 0.34, ("FES-I", "METs"): -0.25,
       ("FES-I", "Age"): -0.08, ("BBS", "Fall"): -0.41, ("BBS", "METs"): 0.31, ("BBS", "Age"): 0.18,
       ("Fall", "METs"): -0.22, ("Fall", "Age"): -0.09, ("METs", "Age"): 0.14}
match = 0
for (a, c), r_fig in FIG.items():
    r = np.corrcoef(V[a], V[c])[0, 1]
    match += round(r, 2) == r_fig
    print(f"   {a} - {c}: figure {r_fig:+.2f}, spreadsheet {r:+.2f}")
print(f"   {match} of {len(FIG)} coefficients equal at two decimals; the largest |r| in the spreadsheet among these "
      f"pairs is {max(abs(np.corrcoef(V[a], V[c])[0, 1]) for a, c in FIG):.2f}")

print("\n8. Table 2 internal consistency (paper's own numbers; t has 81 df)")
for nm, B, se_, t_, lo, hi, p in (("Cognitive Function", 0.42, 0.11, 3.82, 0.14, 0.56, 0.012),
                                  ("Fear of Falling", -0.61, 0.14, -4.36, -0.67, -0.27, 0.002)):
    tcrit = stats.t.ppf(0.975, 81)
    print(f"   {nm}: B/SE = {B / se_:.2f} (printed t {t_}); B +- t*SE = ({B - tcrit * se_:.2f}, {B + tcrit * se_:.2f}) "
          f"(printed {lo} to {hi}); p for printed t = {2 * stats.t.sf(abs(t_), 81):.4f} (printed {p})")
