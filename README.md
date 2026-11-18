# Reproducing data in "Cognition, fear, and falls: psychological predictors of balance impairment in community-dwelling older adults" with a random number generator

**Summary**

- All **840 cells** of the paper's supplementary `Table1.xlsx` (84 participants, 10 columns) equal the output of one seeded NumPy program: `np.random.seed(42)`, then the ten columns in spreadsheet order.
- Eight columns are `np.random.normal(mean, sd, 84)` rounded to 2 decimals; Gender and History of Falls are `np.random.choice(..., 84, p=...)`. The stream has no gaps.
- The paper presents the file as the participant data of 84 recruited older adults and does not say the values were simulated.
- For 7 of the 8 numeric columns the generator's mean and SD are the "Mean ± SD" printed in Table 1; the spreadsheet's own means and SDs equal none of the eight rows. Cognitive Function Score (SLUMS) is the exception.
- The regression, logistic and correlation results the paper reports are not found in the spreadsheet.

## Paper

Alkhamis B. A., Elrefaey B. H., Almohiza M. A., Alahmari K. A., Alshahrani M. S., Alnakhli H. H., Koura G., Mukherjee D., Kardm S. M., Alyazedi F. M., Reddy R. S. "Cognition, fear, and falls: psychological predictors of balance impairment in community-dwelling older adults." *Frontiers in Psychiatry* 2025; 16: 1610894, published 3 June 2025. [doi:10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894) · [Europe PMC](https://europepmc.org/article/PMC/PMC12170642).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The paper's only supplementary file is `Table1.xlsx`: one sheet, 84 rows, 10 columns (named in the table below). The CSV in this repository is a transcription of it with a participant number added.

What the paper says about these data:
- Methods: "Eighty-four older adults (≥65 years) residing independently in the community were recruited during outpatient visits." and "A total of 96 eligible individuals were approached, of whom 84 consented and completed the study assessments, yielding a response rate of approximately 87.5%."
- Table 1 caption: "Demographic and clinical characteristics of the participants (n=84)."
- Data availability statement: "The datasets generated and analyzed during this study are available in the publicly accessible Zenodo repository."

The paper never says the values were simulated.

## Finding

```python
import numpy as np

np.random.seed(42)
age    = np.random.normal(72.54, 6.32, 84)
gender = np.random.choice(["Male", "Female"], 84, p=[0.429, 0.571])
bmi    = np.random.normal(25.74, 3.18, 84)
slums  = np.random.normal(26.54, 2.32, 84)
fesi   = np.random.normal(22.67, 5.31, 84)
bbs    = np.random.normal(46.82, 7.12, 84)
falls  = np.random.choice(["Yes", "No"], 84, p=[0.26, 0.74])
mets   = np.random.normal(2568.34, 721.45, 84)
meds   = np.random.normal(4.25, 1.23, 84)
chron  = np.random.normal(2.35, 0.87, 84)
# every numeric column rounded to 2 decimals; replay.py replays this with RandomState(42)
```

- **Numeric columns: 672 of 672 cells** (8 × 84), to the printed 2 decimals.
- **Categorical columns: 168 of 168 cells.** Each `choice` with probabilities draws 84 uniform numbers; the first label is chosen when the draw is below p. Any p in (0.4271, 0.4895) gives the published Gender column and any p in (0.2579, 0.2692) the History of Falls column (`checks.py`, item 1). The values above are one choice in each range; 0.429 is the percentage of males in Table 1.
- **One stream, no gaps.** Every draw is used, in column order. The paper names SPSS version 24, so no R or MATLAB replay is included.

Run `python replay.py` (NumPy only). It exits non-zero on any mismatch and writes `compare.csv`. The last line it prints is:

    840 of 840 cells reproduced.

### Published vs generated values

Generated values are rounded as printed; `compare.csv` has every cell.

<table>
<tr><th>Participant</th><th></th><th>Age (years)</th><th>Gender</th><th>BMI (kg/m²)</th><th>Cognitive Function Score (slums)</th><th>Fear of Falling Score (FES-I)</th><th>Balance Performance (BBS)</th><th>History of Falls</th><th>Physical Activity Level (METs)</th><th>Medications</th><th>Chronic Conditions</th></tr>
<tr><td rowspan="2">1</td><td>published</td><td>75.68</td><td>Male</td><td>26.57</td><td>24.88</td><td>27.05</td><td>34.62</td><td>Yes</td><td>2836.1</td><td>4.06</td><td>2.45</td></tr>
<tr><td>generated</td><td>75.68</td><td>Male</td><td>26.57</td><td>24.88</td><td>27.05</td><td>34.62</td><td>Yes</td><td>2836.1</td><td>4.06</td><td>2.45</td></tr>
<tr><td rowspan="2">2</td><td>published</td><td>71.67</td><td>Male</td><td>28.23</td><td>28.12</td><td>26.99</td><td>56.46</td><td>No</td><td>2132.59</td><td>3.72</td><td>2.48</td></tr>
<tr><td>generated</td><td>71.67</td><td>Male</td><td>28.23</td><td>28.12</td><td>26.99</td><td>56.46</td><td>No</td><td>2132.59</td><td>3.72</td><td>2.48</td></tr>
<tr><td rowspan="2">84</td><td>published</td><td>69.26</td><td>Female</td><td>22.31</td><td>29.09</td><td>20.18</td><td>54.79</td><td>No</td><td>3671.83</td><td>5.61</td><td>2.38</td></tr>
<tr><td>generated</td><td>69.26</td><td>Female</td><td>22.31</td><td>29.09</td><td>20.18</td><td>54.79</td><td>No</td><td>3671.83</td><td>5.61</td><td>2.38</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 holds the generator's parameters, not the spreadsheet's statistics.**
   - For Age, BMI, FES-I, BBS, METs, Medications and Chronic Conditions, Table 1's "Mean ± SD" equals the `(mean, sd)` used by the generator, e.g. BBS 46.82 ± 7.12.
   - The spreadsheet's own values differ, e.g. BBS 46.80 ± 7.73, Age 71.88 ± 6.02. Its mean and SD equal Table 1's in none of the 8 rows.
2. **Counts differ from Table 1.** Table 1 gives 36 males and 48 females; the spreadsheet has 41 and 43. Table 1 gives 40 with a history of falls and 44 without; the spreadsheet has 26 and 58.
3. **Values outside ranges the paper defines.**
   - Age under 65 (inclusion: "aged 65 years and older"): 12 of 84, minimum 55.98.
   - SLUMS above 30 ("a total score ranging from 0 to 30"): 6 of 84, maximum 31.51.
   - BBS above 56 ("The cumulative BBS score spans from 0 to 56"): 11 of 84, maximum 68.74.
   - FES-I below 16 ("Scores on the FES-I range from 16 to 64"): 4 of 84, minimum 11.39.
   - Medications and Chronic Conditions are described as "mean number" counts, but 83 of 84 values in each column are not whole numbers.
4. **Table 2 is not found in the spreadsheet.** Regressing BBS on SLUMS and FES-I gives B = 0.60 (p = 0.107) and −0.14 (p = 0.433), R² = 0.038. The paper reports B = 0.42 (p = 0.012) and −0.61 (p = 0.002).
5. **Table 3 is not found in the spreadsheet.** The three steps give R² of 0.071, 0.092 and 0.098 (paper: 0.17, 0.29, 0.44). The text describes a version with fall history in Step 1 and final R² = 0.49; the spreadsheet gives 0.046.
6. **The logistic regression is not found.** For History of Falls, the spreadsheet gives odds ratios of 0.93 (FES-I, p = 0.182) and 0.97 (BBS, p = 0.404); the paper reports 1.12 (p = 0.002) and 0.91 (p = 0.008).
7. **Figure 1 (correlation heat map) is not found.** Reading the figure's 15 coefficients, none equals the spreadsheet's at two decimals; the largest |r| in the spreadsheet among them is 0.23, against figure values up to 0.52.
8. **Table 2 is inconsistent with itself.** B/SE reproduces each printed t (3.82, −4.36), but the printed 95% intervals (0.14 to 0.56; −0.67 to −0.27) are not B ± t·SE (0.20 to 0.64; −0.89 to −0.33), and the printed p-values (0.012, 0.002) do not follow from t with 81 degrees of freedom (0.0003; below 0.0001).

## Technical notes

Gender and History of Falls each use 84 uniform draws (draws 108–191 and 634–717 of the double stream). A search over a pure normal stream therefore finds BMI at normal-stream position 144 and METs at 548, after gaps of 60 and 68 normals.

## Not explained

- **SLUMS.** Table 1 and the Results text give 23.82 ± 3.10. The generator parameters that reproduce the column are 26.54 ± 2.32, which match no printed number we found. This is the only numeric column whose parameters differ from Table 1.
- **Exact probabilities of the two `choice` columns.** The data fix only an interval for each, and the intervals do not contain Table 1's History of Falls share (47.6%) for the "Yes" label. Table 1's 42.9% for Gender lies inside its interval.
- **Where the Table 2, Table 3, logistic and Figure 1 results come from.** They do not follow from the spreadsheet (items 4 to 7). Possible sources include other data, a different version of the file, or undescribed analysis steps.

## Open checks

- Compare `Table1.xlsx` with the Zenodo deposit named in the data availability statement (doi:10.5281/zenodo.13907449). It was not downloaded here.
- Look for an earlier version of the work (preprint, thesis or conference paper); none was searched for in this pass.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

The senior author and co-authors appear on other flagged papers (King Khalid University is named in each article's XML). Each was flagged for supplementary data matching seeded NumPy normal draws (seed given). Local reproduction folders exist for most, none on GitHub yet.

- Related flagged paper (no reproduction repo yet): Kandakurti et al. 2025, doi:10.3389/fbioe.2025.1622679; shared authors Reddy, Alnakhli, Alkhamis, Koura, Almohiza, Alyazedi, Mukherjee; seed 42.
- Related flagged paper (no reproduction repo yet): Alkhamis et al. 2025, doi:10.1186/s13018-025-05572-y; shared authors Alkhamis, Elrefaey, Alahmari, Koura, Reddy; seed 0.
- Related flagged paper (no reproduction repo yet): Reddy et al. 2025, doi:10.3389/fneur.2025.1601778; shared authors Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Alqahtani et al. 2025, doi:10.1186/s13018-025-06054-x; shared authors Kardm, Alnakhli, Alyazedi, Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Alahmari et al. 2025, doi:10.3389/fneur.2025.1524324; shared authors Alahmari; seed 42.
- Related flagged paper (no reproduction repo yet): Koura et al. 2026, doi:10.3389/fmed.2026.1760680; shared authors Koura, Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Alkhamis et al. 2024, doi:10.1371/journal.pone.0298625; shared authors Alkhamis, Reddy, Alahmari, Alshahrani, Koura, Mukherjee, Elrefaey; seed 0.
- Related flagged paper (no reproduction repo yet): Kardm et al. 2025, doi:10.3389/fnagi.2025.1615399; shared authors Kardm, Alnakhli, Alkhamis, Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Koura et al. 2025, doi:10.3389/fped.2025.1595125; shared authors Koura, Reddy, Alshahrani; seed 42.
- Related flagged paper (no reproduction repo yet): Anand et al. 2025, doi:10.1371/journal.pone.0323457; shared authors Mukherjee, Koura, Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. 2025, doi:10.3389/fpubh.2025.1497079; shared authors Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): ALMohiza et al. 2025, doi:10.1186/s13018-025-05683-6; shared authors Almohiza, Reddy; seed 0.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. 2025, doi:10.3389/fnagi.2025.1656854; shared authors Alshahrani, Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Reddy et al. 2024, doi:10.3389/fpubh.2024.1415882; shared authors Reddy, Alahmari, Alshahrani, Alkhamis, Almohiza, Elrefaey, Koura, Alnakhli, Mukherjee; seed 0.
- Related flagged paper (no reproduction repo yet): Reddy et al. 2024, doi:10.7717/peerj.17630; shared authors Reddy, Alshahrani, Almohiza, Alkhamis, Koura, Mukherjee, Alnakhli; seed 0.
- Related flagged paper (no reproduction repo yet): Reddy et al. 2025, doi:10.7717/peerj.20372; shared authors Reddy, Alshahrani, Alnakhli, Alkhamis, Koura, Mukherjee, Alyazedi; seed 42.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table1.xlsx [Sheet1], column 'Age (years)' | `np.random.seed(42)`, then `np.random.normal(72.54, 6.32, 84)` | — | 0–83 | 84 of 84 |
| F1B2 | Table1.xlsx [Sheet1], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(25.74, 3.18, 228)` | — | 144–227 | 84 of 84 |
| F1B3 | Table1.xlsx [Sheet1], column 'Cognitive Function Score (slums)' | `np.random.seed(42)`, then `np.random.normal(26.54, 2.32, 312)` | — | 228–311 | 84 of 84 |
| F1B4 | Table1.xlsx [Sheet1], column 'Fear of Falling Score (FES-I)' | `np.random.seed(42)`, then `np.random.normal(22.67, 5.31, 396)` | — | 312–395 | 84 of 84 |
| F1B5 | Table1.xlsx [Sheet1], column 'Balance Performance (BBS)' | `np.random.seed(42)`, then `np.random.normal(46.82, 7.12, 480)` | — | 396–479 | 84 of 84 |
| F1B6 | Table1.xlsx [Sheet1], column 'Physical Activity Level (METs)' | `np.random.seed(42)`, then `np.random.normal(2568.34, 721.45, 632)` | — | 548–631 | 84 of 84 |
| F1B7 | Table1.xlsx [Sheet1], column 'Medications' | `np.random.seed(42)`, then `np.random.normal(4.25, 1.23, 716)` | — | 632–715 | 84 of 84 |
| F1B8 | Table1.xlsx [Sheet1], column 'Chronic Conditions' | `np.random.seed(42)`, then `np.random.normal(2.35, 0.87, 800)` | — | 716–799 | 84 of 84 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PMC12170642-falls-balance-cognition.csv` | the supplementary `Table1.xlsx`, transcribed, with a participant number |
| `replay.py` | regenerates all 840 cells with NumPy only; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | published, generated and difference for every cell |
| `checks.py` | the supporting observations above (needs NumPy and SciPy) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This study was supported by the Deanship of Research and Graduate Studies at King Khalid University through the General Research Project (Grant Number: GRP/74/46)."
