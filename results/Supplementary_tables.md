# Supplementary results

Browse the study results by table number. These tables are generated from the [aggregate CSV files](./) with [one Python script](../analysis/supplement_tables.py). See the [README](../README.md) for definitions, model names and replication steps.

**Reading the estimates.** Brier scores and Brier differences in S3–S8 and S11 A–C are multiplied by 1000. A negative paired difference favors the first model for Brier. Parentheses around interval limits denote 95% bootstrap intervals. Development results average two out-of-fold repetitions. Hospital results are exploratory given 12 deaths.

[S1](#s1) | [S2](#s2) | [S3](#s3) | [S4](#s4) | [S5](#s5) | [S6](#s6) | [S7](#s7) | [S8](#s8) | [S9](#s9) | [S10](#s10) | [S11](#s11) | [S12](#s12)

## S1

### S1. Cohort selection

| Selection stage | MIMIC-IV | Hospital |
| --- | ---: | ---: |
| Adult AMI admissions / exported admissions | 9780 | 436 |
| First admissions / unique patients | 8388 | 399 |
| After renal exclusions | 7973 | 398 |
| Initial laboratory eligibility | 7761 (6208 / 1553) | 361 |
| Final landmark eligibility | 6033 (4805 / 1228) | 322 |
| Final deaths | 481 (392 / 89) | 12 |

## S2

### S2a. Calibration and Brier skill in development

**A. Natural inputs**

| Model | CITL | Intercept | Slope (95% CI) | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 0.011 | −0.013 | 0.99 (0.88, 1.11) | 1.009 | 0.072 |
| Summary LR | −0.015 | −0.003 | 1.00 (0.76, 1.22) | 0.987 | 0.064 |
| Summary XGB | 0.002 | 0.006 | 1.00 (0.91, 1.10) | 1.002 | 0.114 |
| Plain GRU-D | 0.008 | 0.092 | 1.04 (0.95, 1.14) | 1.007 | 0.122 |
| Aug. GRU-D | 0.008 | 0.049 | 1.02 (0.93, 1.12) | 1.007 | 0.126 |
| Fixed fusion | 0.009 | 0.304 | 1.14 (1.03, 1.26) | 1.008 | 0.113 |
| Availability fusion | 0.016 | 0.093 | 1.04 (0.94, 1.14) | 1.014 | 0.117 |
| Aug. summary LR | −0.018 | −0.004 | 1.00 (0.76, 1.23) | 0.985 | 0.064 |
| Aug. summary XGB | 0.010 | −0.022 | 0.98 (0.89, 1.08) | 1.008 | 0.114 |

**B. Fixed 75% panel-day deletion, mask 0 (Figure 3 protocol)**

| Model | CITL | Intercept | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 0.154 | −0.482 | 0.733 | 1.140 | 0.035 |
| Summary XGB | 0.003 | −0.210 | 0.894 | 1.003 | 0.081 |
| Plain GRU-D | −0.659 | −0.923 | 0.797 | 0.614 | −0.018 |
| Aug. GRU-D | −0.188 | −0.449 | 0.851 | 0.866 | 0.079 |
| Fixed fusion | −0.088 | −0.114 | 0.985 | 0.932 | 0.090 |
| Availability fusion | −0.017 | 0.005 | 1.010 | 0.987 | 0.085 |
| Aug. summary LR | 0.038 | −0.228 | 0.883 | 1.033 | 0.045 |
| Aug. summary XGB | 0.037 | −0.145 | 0.911 | 1.031 | 0.085 |

**C. Mean over 60 structured deletion masks at 75%**

| Model | CITL | Intercept | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 0.163 | −0.537 | 0.709 | 1.148 | 0.031 |
| Summary XGB | −0.005 | −0.230 | 0.888 | 0.996 | 0.081 |
| Plain GRU-D | −0.679 | −0.937 | 0.796 | 0.607 | −0.024 |
| Aug. GRU-D | −0.197 | −0.452 | 0.853 | 0.860 | 0.077 |
| Fixed fusion | −0.092 | −0.112 | 0.988 | 0.929 | 0.090 |
| Availability fusion | −0.008 | 0.017 | 1.012 | 0.993 | 0.084 |
| Aug. summary LR | 0.041 | −0.277 | 0.860 | 1.036 | 0.042 |
| Aug. summary XGB | 0.026 | −0.178 | 0.899 | 1.022 | 0.084 |

### S2b. Calibration and Brier skill in MIMIC-IV testing

**A. Natural inputs**

| Model | CITL | Intercept | Slope (95% CI) | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | −0.118 | −0.613 | 0.77 (0.59, 0.97) | 0.907 | 0.023 |
| Summary LR | −0.147 | −0.428 | 0.87 (0.67, 1.08) | 0.882 | 0.028 |
| Summary XGB | −0.141 | −0.443 | 0.85 (0.68, 1.05) | 0.892 | 0.061 |
| Plain GRU-D | −0.085 | −0.563 | 0.77 (0.61, 0.95) | 0.933 | 0.051 |
| Aug. GRU-D | −0.086 | −0.506 | 0.80 (0.62, 0.99) | 0.933 | 0.059 |
| Fixed fusion | −0.101 | −0.338 | 0.89 (0.70, 1.10) | 0.919 | 0.056 |
| Availability fusion | −0.083 | −0.453 | 0.82 (0.65, 1.03) | 0.934 | 0.058 |
| Aug. summary LR | −0.143 | −0.366 | 0.90 (0.69, 1.12) | 0.884 | 0.029 |
| Aug. summary XGB | −0.161 | −0.512 | 0.82 (0.66, 1.01) | 0.878 | 0.053 |

**B. Fixed 75% panel-day deletion, mask 0 (Figure 3 protocol)**

| Model | CITL | Intercept | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 0.070 | −0.977 | 0.573 | 1.063 | −0.014 |
| Summary XGB | −0.240 | −0.760 | 0.732 | 0.823 | 0.018 |
| Plain GRU-D | −0.666 | −1.441 | 0.492 | 0.609 | −0.160 |
| Aug. GRU-D | −0.244 | −0.976 | 0.618 | 0.826 | −0.014 |
| Fixed fusion | −0.179 | −0.716 | 0.734 | 0.865 | 0.018 |
| Availability fusion | −0.133 | −0.616 | 0.770 | 0.897 | 0.025 |
| Aug. summary LR | −0.097 | −0.998 | 0.608 | 0.919 | −0.020 |
| Aug. summary XGB | −0.146 | −0.652 | 0.751 | 0.887 | 0.028 |

**C. Mean over 60 structured deletion masks at 75%**

| Model | CITL | Intercept | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 0.069 | −0.857 | 0.620 | 1.061 | −0.010 |
| Summary XGB | −0.257 | −0.776 | 0.729 | 0.812 | 0.014 |
| Plain GRU-D | −0.664 | −1.382 | 0.524 | 0.611 | −0.139 |
| Aug. GRU-D | −0.238 | −0.914 | 0.646 | 0.830 | 0.001 |
| Fixed fusion | −0.176 | −0.669 | 0.756 | 0.867 | 0.025 |
| Availability fusion | −0.125 | −0.573 | 0.787 | 0.902 | 0.031 |
| Aug. summary LR | −0.093 | −0.830 | 0.677 | 0.923 | −0.010 |
| Aug. summary XGB | −0.160 | −0.631 | 0.765 | 0.878 | 0.031 |

### S2c. Calibration and Brier skill in the hospital cohort

**A. Natural inputs**

| Model | CITL | Intercept | Slope (95% CI) | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | −0.321 | −1.033 | 0.73 (0.25, 1.25) | 0.748 | 0.028 |
| Summary LR | −0.338 | −1.158 | 0.68 (−0.04, 1.47) | 0.740 | 0.084 |
| Summary XGB | −0.459 | −1.528 | 0.57 (0.15, 0.95) | 0.675 | −0.040 |
| Plain GRU-D | −0.497 | −1.720 | 0.50 (0.12, 0.91) | 0.654 | −0.062 |
| Aug. GRU-D | −0.342 | −1.925 | 0.40 (−0.03, 0.79) | 0.745 | −0.046 |
| Fixed fusion | −0.328 | −1.389 | 0.60 (0.18, 1.07) | 0.747 | 0.002 |
| Availability fusion | −0.370 | −1.205 | 0.67 (0.27, 1.14) | 0.718 | 0.010 |
| Aug. summary LR | −0.375 | −0.629 | 0.90 (−0.09, 2.02) | 0.710 | 0.113 |
| Aug. summary XGB | −0.380 | −1.464 | 0.57 (0.14, 1.00) | 0.720 | −0.018 |

**B. Fixed 75% panel-day deletion, mask 0 (Figure 3 protocol)**

| Model | CITL | Intercept | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | −0.242 | −1.019 | 0.708 | 0.808 | 0.081 |
| Summary XGB | −0.470 | −1.687 | 0.512 | 0.665 | −0.050 |
| Plain GRU-D | −0.788 | −1.962 | 0.437 | 0.533 | −0.172 |
| Aug. GRU-D | −0.440 | −1.969 | 0.391 | 0.696 | −0.082 |
| Fixed fusion | −0.374 | −1.425 | 0.589 | 0.721 | −0.009 |
| Availability fusion | −0.324 | −1.143 | 0.690 | 0.746 | 0.022 |
| Aug. summary LR | −0.417 | −0.884 | 0.814 | 0.689 | 0.098 |
| Aug. summary XGB | −0.366 | −1.710 | 0.487 | 0.726 | −0.037 |

**C. Mean over 60 structured deletion masks at 75%**

| Model | CITL | Intercept | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | −0.189 | −0.908 | 0.737 | 0.846 | 0.105 |
| Summary XGB | −0.425 | −1.493 | 0.578 | 0.689 | −0.020 |
| Plain GRU-D | −0.742 | −1.879 | 0.466 | 0.548 | −0.151 |
| Aug. GRU-D | −0.396 | −1.938 | 0.399 | 0.718 | −0.068 |
| Fixed fusion | −0.354 | −1.412 | 0.591 | 0.732 | −0.005 |
| Availability fusion | −0.333 | −1.037 | 0.731 | 0.740 | 0.026 |
| Aug. summary LR | −0.377 | −0.770 | 0.847 | 0.712 | 0.109 |
| Aug. summary XGB | −0.316 | −1.455 | 0.570 | 0.756 | −0.004 |

## S3

### S3a. Coverage and predictive performance in MIMIC-IV development

K counts distinct laboratory variables available at prediction. Both gates retained everyone without added delay. Intervals are conditional on patients scored under that gate. A gate can change the case mix.

**A. One-day reporting delay**

| Gate | Model | Scored n / deaths | Kept (%) | Unscored / all deaths | Brier × 1000 (95% CI) | AUROC (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | First-value spline | 4805 / 392 | 100.0 | 0 / 392 | 69.58 (63.79, 75.27) | 0.768 (0.744, 0.792) |
| None | Aug. summary LR | 4805 / 392 | 100.0 | 0 / 392 | 71.35 (65.04, 77.21) | 0.732 (0.706, 0.759) |
| None | Aug. GRU-D | 4805 / 392 | 100.0 | 0 / 392 | 67.54 (62.22, 72.78) | 0.778 (0.753, 0.803) |
| None | Availability fusion | 4805 / 392 | 100.0 | 0 / 392 | 68.31 (62.63, 73.89) | 0.775 (0.750, 0.800) |
| K ≥ 4 | First-value spline | 4773 / 390 | 99.3 | 2 / 392 | 69.64 (63.89, 75.41) | 0.770 (0.746, 0.793) |
| K ≥ 4 | Aug. summary LR | 4773 / 390 | 99.3 | 2 / 392 | 71.41 (65.43, 77.48) | 0.734 (0.709, 0.758) |
| K ≥ 4 | Aug. GRU-D | 4773 / 390 | 99.3 | 2 / 392 | 67.59 (62.29, 72.81) | 0.778 (0.755, 0.802) |
| K ≥ 4 | Availability fusion | 4773 / 390 | 99.3 | 2 / 392 | 68.37 (62.78, 73.98) | 0.777 (0.753, 0.799) |
| K ≥ 6 | First-value spline | 4749 / 387 | 98.8 | 5 / 392 | 69.46 (63.90, 75.51) | 0.770 (0.746, 0.793) |
| K ≥ 6 | Aug. summary LR | 4749 / 387 | 98.8 | 5 / 392 | 71.14 (65.19, 77.42) | 0.738 (0.713, 0.762) |
| K ≥ 6 | Aug. GRU-D | 4749 / 387 | 98.8 | 5 / 392 | 67.46 (62.14, 73.08) | 0.778 (0.752, 0.802) |
| K ≥ 6 | Availability fusion | 4749 / 387 | 98.8 | 5 / 392 | 68.21 (62.78, 74.21) | 0.776 (0.751, 0.800) |

**B. Two-day reporting delay**

| Gate | Model | Scored n / deaths | Kept (%) | Unscored / all deaths | Brier × 1000 (95% CI) | AUROC (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | First-value spline | 4805 / 392 | 100.0 | 0 / 392 | 71.79 (65.33, 77.90) | 0.692 (0.664, 0.719) |
| None | Aug. summary LR | 4805 / 392 | 100.0 | 0 / 392 | 76.37 (69.16, 82.99) | 0.589 (0.557, 0.621) |
| None | Aug. GRU-D | 4805 / 392 | 100.0 | 0 / 392 | 73.84 (68.53, 79.01) | 0.692 (0.666, 0.717) |
| None | Availability fusion | 4805 / 392 | 100.0 | 0 / 392 | 71.79 (65.33, 77.90) | 0.692 (0.664, 0.719) |
| K ≥ 4 | First-value spline | 2352 / 219 | 48.9 | 173 / 392 | 78.06 (69.80, 86.55) | 0.770 (0.740, 0.801) |
| K ≥ 4 | Aug. summary LR | 2352 / 219 | 48.9 | 173 / 392 | 82.67 (73.39, 92.35) | 0.681 (0.643, 0.719) |
| K ≥ 4 | Aug. GRU-D | 2352 / 219 | 48.9 | 173 / 392 | 77.91 (70.30, 85.90) | 0.764 (0.734, 0.793) |
| K ≥ 4 | Availability fusion | 2352 / 219 | 48.9 | 173 / 392 | 78.06 (69.80, 86.55) | 0.770 (0.740, 0.801) |
| K ≥ 6 | First-value spline | 2103 / 199 | 43.8 | 193 / 392 | 78.98 (70.22, 88.42) | 0.771 (0.740, 0.802) |
| K ≥ 6 | Aug. summary LR | 2103 / 199 | 43.8 | 193 / 392 | 83.18 (73.00, 93.54) | 0.706 (0.670, 0.740) |
| K ≥ 6 | Aug. GRU-D | 2103 / 199 | 43.8 | 193 / 392 | 78.69 (70.25, 87.80) | 0.766 (0.734, 0.797) |
| K ≥ 6 | Availability fusion | 2103 / 199 | 43.8 | 193 / 392 | 78.98 (70.22, 88.42) | 0.771 (0.740, 0.802) |

### S3b. Coverage and predictive performance in MIMIC-IV test

K counts distinct laboratory variables available at prediction. Both gates retained everyone without added delay. Intervals are conditional on patients scored under that gate. A gate can change the case mix.

**A. One-day reporting delay**

| Gate | Model | Scored n / deaths | Kept (%) | Unscored / all deaths | Brier × 1000 (95% CI) | AUROC (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | First-value spline | 1228 / 89 | 100.0 | 0 / 89 | 65.71 (54.96, 76.98) | 0.730 (0.679, 0.781) |
| None | Aug. summary LR | 1228 / 89 | 100.0 | 0 / 89 | 66.18 (54.71, 78.16) | 0.702 (0.655, 0.748) |
| None | Aug. GRU-D | 1228 / 89 | 100.0 | 0 / 89 | 65.00 (54.78, 76.03) | 0.726 (0.675, 0.778) |
| None | Availability fusion | 1228 / 89 | 100.0 | 0 / 89 | 64.83 (54.15, 76.08) | 0.737 (0.688, 0.788) |
| K ≥ 4 | First-value spline | 1222 / 89 | 99.5 | 0 / 89 | 66.03 (54.85, 77.40) | 0.729 (0.678, 0.777) |
| K ≥ 4 | Aug. summary LR | 1222 / 89 | 99.5 | 0 / 89 | 66.50 (54.83, 78.42) | 0.701 (0.653, 0.746) |
| K ≥ 4 | Aug. GRU-D | 1222 / 89 | 99.5 | 0 / 89 | 65.28 (54.74, 76.37) | 0.726 (0.677, 0.776) |
| K ≥ 4 | Availability fusion | 1222 / 89 | 99.5 | 0 / 89 | 65.14 (54.13, 76.58) | 0.736 (0.688, 0.783) |
| K ≥ 6 | First-value spline | 1217 / 89 | 99.1 | 0 / 89 | 66.29 (55.63, 77.87) | 0.728 (0.679, 0.778) |
| K ≥ 6 | Aug. summary LR | 1217 / 89 | 99.1 | 0 / 89 | 66.77 (55.68, 79.22) | 0.700 (0.653, 0.747) |
| K ≥ 6 | Aug. GRU-D | 1217 / 89 | 99.1 | 0 / 89 | 65.52 (55.41, 76.73) | 0.726 (0.677, 0.775) |
| K ≥ 6 | Availability fusion | 1217 / 89 | 99.1 | 0 / 89 | 65.40 (54.97, 76.83) | 0.736 (0.687, 0.783) |

**B. Two-day reporting delay**

| Gate | Model | Scored n / deaths | Kept (%) | Unscored / all deaths | Brier × 1000 (95% CI) | AUROC (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | First-value spline | 1228 / 89 | 100.0 | 0 / 89 | 67.56 (55.83, 79.90) | 0.661 (0.600, 0.720) |
| None | Aug. summary LR | 1228 / 89 | 100.0 | 0 / 89 | 69.81 (57.12, 83.46) | 0.600 (0.535, 0.663) |
| None | Aug. GRU-D | 1228 / 89 | 100.0 | 0 / 89 | 67.33 (56.76, 78.36) | 0.661 (0.601, 0.722) |
| None | Availability fusion | 1228 / 89 | 100.0 | 0 / 89 | 67.56 (55.83, 79.90) | 0.661 (0.600, 0.720) |
| K ≥ 4 | First-value spline | 635 / 52 | 51.7 | 37 / 89 | 76.33 (60.07, 92.68) | 0.704 (0.631, 0.771) |
| K ≥ 4 | Aug. summary LR | 635 / 52 | 51.7 | 37 / 89 | 76.86 (59.43, 95.13) | 0.647 (0.568, 0.720) |
| K ≥ 4 | Aug. GRU-D | 635 / 52 | 51.7 | 37 / 89 | 75.94 (60.86, 91.30) | 0.689 (0.614, 0.760) |
| K ≥ 4 | Availability fusion | 635 / 52 | 51.7 | 37 / 89 | 76.33 (60.07, 92.68) | 0.704 (0.631, 0.771) |
| K ≥ 6 | First-value spline | 569 / 48 | 46.3 | 41 / 89 | 78.03 (61.44, 96.51) | 0.723 (0.651, 0.791) |
| K ≥ 6 | Aug. summary LR | 569 / 48 | 46.3 | 41 / 89 | 78.76 (60.28, 98.33) | 0.662 (0.588, 0.728) |
| K ≥ 6 | Aug. GRU-D | 569 / 48 | 46.3 | 41 / 89 | 77.01 (61.72, 93.95) | 0.704 (0.630, 0.772) |
| K ≥ 6 | Availability fusion | 569 / 48 | 46.3 | 41 / 89 | 78.03 (61.44, 96.51) | 0.723 (0.651, 0.791) |

### S3c. Coverage and predictive performance in Anhui Chest Hospital

K counts distinct laboratory variables available at prediction. Both gates retained everyone without added delay. Intervals are conditional on patients scored under that gate. A gate can change the case mix.

**A. One-day reporting delay**

| Gate | Model | Scored n / deaths | Kept (%) | Unscored / all deaths | Brier × 1000 (95% CI) | AUROC (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | First-value spline | 322 / 12 | 100.0 | 0 / 12 | 36.95 (21.10, 56.81) | 0.726 (0.601, 0.831) |
| None | Aug. summary LR | 322 / 12 | 100.0 | 0 / 12 | 33.39 (18.21, 52.21) | 0.648 (0.445, 0.837) |
| None | Aug. GRU-D | 322 / 12 | 100.0 | 0 / 12 | 39.54 (24.11, 58.72) | 0.676 (0.558, 0.795) |
| None | Availability fusion | 322 / 12 | 100.0 | 0 / 12 | 37.26 (21.57, 56.98) | 0.734 (0.615, 0.832) |
| K ≥ 4 | First-value spline | 319 / 12 | 99.1 | 0 / 12 | 37.29 (20.97, 56.79) | 0.724 (0.603, 0.832) |
| K ≥ 4 | Aug. summary LR | 319 / 12 | 99.1 | 0 / 12 | 33.71 (18.52, 51.73) | 0.645 (0.445, 0.836) |
| K ≥ 4 | Aug. GRU-D | 319 / 12 | 99.1 | 0 / 12 | 39.87 (23.93, 58.65) | 0.676 (0.560, 0.789) |
| K ≥ 4 | Availability fusion | 319 / 12 | 99.1 | 0 / 12 | 37.60 (21.32, 57.04) | 0.732 (0.614, 0.829) |
| K ≥ 6 | First-value spline | 314 / 11 | 97.5 | 1 / 12 | 35.25 (19.46, 54.00) | 0.709 (0.578, 0.817) |
| K ≥ 6 | Aug. summary LR | 314 / 11 | 97.5 | 1 / 12 | 31.07 (16.28, 48.12) | 0.695 (0.495, 0.871) |
| K ≥ 6 | Aug. GRU-D | 314 / 11 | 97.5 | 1 / 12 | 37.84 (21.90, 56.02) | 0.663 (0.543, 0.785) |
| K ≥ 6 | Availability fusion | 314 / 11 | 97.5 | 1 / 12 | 35.56 (19.64, 54.14) | 0.719 (0.596, 0.819) |

**B. Two-day reporting delay**

| Gate | Model | Scored n / deaths | Kept (%) | Unscored / all deaths | Brier × 1000 (95% CI) | AUROC (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | First-value spline | 322 / 12 | 100.0 | 0 / 12 | 36.17 (19.63, 56.37) | 0.774 (0.667, 0.867) |
| None | Aug. summary LR | 322 / 12 | 100.0 | 0 / 12 | 34.94 (18.31, 55.77) | 0.603 (0.426, 0.776) |
| None | Aug. GRU-D | 322 / 12 | 100.0 | 0 / 12 | 38.10 (23.81, 55.80) | 0.697 (0.559, 0.827) |
| None | Availability fusion | 322 / 12 | 100.0 | 0 / 12 | 36.17 (19.63, 56.37) | 0.774 (0.667, 0.867) |
| K ≥ 4 | First-value spline | 161 / 6 | 50.0 | 6 / 12 | 38.68 (15.71, 67.40) | 0.698 (0.574, 0.816) |
| K ≥ 4 | Aug. summary LR | 161 / 6 | 50.0 | 6 / 12 | 32.62 (12.20, 59.62) | 0.757 (0.443, 0.949) |
| K ≥ 4 | Aug. GRU-D | 161 / 6 | 50.0 | 6 / 12 | 40.62 (19.00, 67.88) | 0.727 (0.613, 0.844) |
| K ≥ 4 | Availability fusion | 161 / 6 | 50.0 | 6 / 12 | 38.68 (15.71, 67.40) | 0.698 (0.574, 0.816) |
| K ≥ 6 | First-value spline | 155 / 6 | 48.1 | 6 / 12 | 39.83 (16.11, 68.32) | 0.702 (0.572, 0.823) |
| K ≥ 6 | Aug. summary LR | 155 / 6 | 48.1 | 6 / 12 | 33.88 (11.13, 60.32) | 0.751 (0.407, 0.946) |
| K ≥ 6 | Aug. GRU-D | 155 / 6 | 48.1 | 6 / 12 | 41.38 (19.03, 68.03) | 0.737 (0.622, 0.849) |
| K ≥ 6 | Availability fusion | 155 / 6 | 48.1 | 6 / 12 | 39.83 (16.11, 68.32) | 0.702 (0.572, 0.823) |

At two days, AUROC used 1995 valid draws at K ≥ 4 and 1996 at K ≥ 6. Both gates retained six deaths. All Brier intervals used 2000 draws.

## S4

### S4. Independently refitted sensitivity analyses

| Analysis and cohort | n / deaths | Aug. − plain (95% CI) | Aug. − spline (95% CI) |
| --- | ---: | ---: | ---: |
| Exact 72 hours, test | 1097 / 81 | −9.40 (−12.24, −6.54) | 3.73 (0.44, 7.04) |
| At least 4 tests, test | 1230 / 89 | −7.50 (−9.74, −5.23) | −1.73 (−4.03, 0.34) |
| At least 4 tests, hospital | 337 / 12 | −1.97 (−4.65, 0.94) | 2.95 (0.16, 5.98) |

The sample counts in this panel are the refit cohort denominators. The separate exclusion analysis is in [discordant_record_refit.csv](discordant_record_refit.csv).

## S5

### S5. Five GRU-D training conditions

**A. MIMIC-IV development, out of fold (4805 patients, 392 deaths).**

| Training | Natural Brier | Natural AUROC | Natural AUPRC | Stress Brier | Stress AUROC | Stress AUPRC | Brier change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plain | 65.77 | 0.791 | 0.299 | 76.72 | 0.771 | 0.232 | 10.95 |
| Dual-clean | 65.77 | 0.791 | 0.299 | 76.88 | 0.771 | 0.232 | 11.11 |
| Sparse-only | 65.34 | 0.800 | 0.303 | 70.27 | 0.783 | 0.248 | 4.92 |
| Random aug. | 65.45 | 0.799 | 0.300 | 69.17 | 0.783 | 0.250 | 3.71 |
| Structured aug. | 65.66 | 0.795 | 0.297 | 69.38 | 0.778 | 0.248 | 3.72 |

**B. MIMIC-IV test (1228 patients, 89 deaths).**

| Training | Natural Brier | Natural AUROC | Natural AUPRC | Stress Brier | Stress AUROC | Stress AUPRC | Brier change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plain | 63.87 | 0.747 | 0.212 | 76.70 | 0.708 | 0.157 | 12.83 |
| Dual-clean | 63.83 | 0.747 | 0.214 | 76.49 | 0.709 | 0.158 | 12.65 |
| Sparse-only | 63.31 | 0.753 | 0.223 | 68.24 | 0.739 | 0.179 | 4.94 |
| Random aug. | 63.36 | 0.754 | 0.224 | 67.24 | 0.735 | 0.179 | 3.88 |
| Structured aug. | 63.33 | 0.758 | 0.223 | 65.31 | 0.742 | 0.185 | 1.98 |

**C. Anhui Chest Hospital (322 patients, 12 deaths).**

| Training | Natural Brier | Natural AUROC | Natural AUPRC | Stress Brier | Stress AUROC | Stress AUPRC | Brier change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plain | 40.19 | 0.709 | 0.073 | 43.57 | 0.713 | 0.121 | 3.38 |
| Dual-clean | 40.19 | 0.708 | 0.073 | 43.51 | 0.712 | 0.121 | 3.31 |
| Sparse-only | 39.38 | 0.707 | 0.077 | 41.32 | 0.706 | 0.092 | 1.93 |
| Random aug. | 39.61 | 0.684 | 0.072 | 40.41 | 0.683 | 0.081 | 0.81 |
| Structured aug. | 39.05 | 0.695 | 0.074 | 39.42 | 0.696 | 0.081 | 0.37 |

**D. Paired Brier differences under structured stress, × 1000 (95% CI)**

| Contrast | Dev. OOF | MIMIC test | Hospital |
| --- | ---: | ---: | ---: |
| Dual-clean − plain | 0.16 (0.11, 0.22) | −0.21 (−0.33, −0.09) | −0.07 (−0.24, 0.08) |
| Sparse-only − random aug. | 1.10 (0.58, 1.63) | 1.00 (0.01, 2.05) | 0.90 (−0.24, 1.98) |
| Random aug. − plain | −7.56 (−8.94, −6.11) | −9.46 (−11.64, −7.08) | −3.16 (−6.06, −0.21) |
| Structured − random aug. | 0.22 (−0.23, 0.67) | −1.93 (−3.01, −0.84) | −0.99 (−2.08, −0.01) |
| Random aug. − 50% shrinkage | −0.31 (−1.44, 0.89) | 0.97 (−1.02, 3.01) | 2.47 (0.02, 5.11) |

## S6

### S6. Paired comparisons of augmentation and fusion

**A. Augmented GRU-D minus plain GRU-D**

| Metric and input | Dev. OOF | MIMIC test | Hospital |
| --- | ---: | ---: | ---: |
| Natural Brier | −0.32 (−0.88, 0.21) | −0.50 (−1.24, 0.26) | −0.58 (−2.13, 1.05) |
| Natural AUROC | 0.009 (0.003, 0.014) | 0.007 (−0.003, 0.016) | −0.025 (−0.074, 0.023) |
| Natural AUPRC | 0.001 (−0.010, 0.013) | 0.012 (−0.013, 0.028) | −0.001 (−0.016, 0.037) |
| 75% stress Brier | −7.56 (−8.94, −6.11) | −9.46 (−11.64, −7.08) | −3.16 (−6.06, −0.21) |
| 75% stress AUROC | 0.012 (0.006, 0.018) | 0.027 (0.014, 0.041) | −0.029 (−0.074, 0.019) |
| 75% stress AUPRC | 0.018 (0.006, 0.031) | 0.022 (0.006, 0.041) | −0.040 (−0.088, 0.001) |
| Brier degradation | −7.24 (−8.51, −5.89) | −8.95 (−11.14, −6.65) | −2.58 (−4.65, −0.51) |
| Day 1 delay Brier | −0.75 (−1.20, −0.30) | −1.18 (−1.80, −0.54) | 0.08 (−1.29, 1.61) |
| Day 2 delay Brier | −12.74 (−13.94, −11.59) | −8.12 (−9.81, −6.27) | −7.60 (−10.11, −4.85) |

**B. Availability fusion minus fixed fusion**

| Metric and input | Dev. OOF | MIMIC test | Hospital |
| --- | ---: | ---: | ---: |
| Natural Brier | −0.30 (−0.90, 0.29) | −0.09 (−1.17, 0.96) | −0.28 (−0.95, 0.37) |
| Natural AUROC | −0.007 (−0.013, −0.001) | −0.005 (−0.022, 0.010) | 0.019 (−0.016, 0.054) |
| Natural AUPRC | 0.008 (−0.005, 0.021) | 0.011 (−0.012, 0.037) | 0.001 (−0.043, 0.017) |
| 75% stress Brier | 0.41 (−0.05, 0.89) | −0.42 (−1.08, 0.31) | −1.18 (−2.33, −0.03) |
| 75% stress AUROC | −0.007 (−0.011, −0.003) | −0.005 (−0.015, 0.004) | 0.014 (−0.034, 0.058) |
| 75% stress AUPRC | −0.006 (−0.012, 0.000) | 0.002 (−0.007, 0.010) | 0.004 (−0.026, 0.026) |
| Brier degradation | 0.71 (−0.17, 1.61) | −0.33 (−1.71, 1.15) | −0.90 (−2.20, 0.42) |
| Day 1 delay Brier | 0.55 (0.18, 0.92) | 0.34 (−0.41, 1.29) | −0.53 (−1.30, 0.29) |
| Day 2 delay Brier | 0.77 (0.05, 1.45) | 1.14 (0.06, 2.27) | −0.11 (−1.72, 1.77) |

Brier degradation compares changes from natural inputs. The 75% stress condition averages 30 day and 30 panel-day masks.

## S7

### S7a. Sampling timestamp deletion in development

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 71.89 | 1.77 | 0.722 | 0.192 | −0.064 | −0.577 | 0.760 | 0.948 | 0.041 |
| Summary XGB | 66.62 | 0.27 | 0.789 | 0.275 | −0.010 | −0.032 | 0.988 | 0.992 | 0.111 |
| Plain GRU-D | 67.11 | 1.33 | 0.783 | 0.277 | −0.133 | −0.170 | 0.980 | 0.900 | 0.104 |
| Aug. GRU-D | 66.09 | 0.64 | 0.795 | 0.288 | −0.037 | −0.063 | 0.985 | 0.971 | 0.118 |
| Fixed fusion | 66.77 | 0.32 | 0.798 | 0.273 | −0.013 | 0.217 | 1.113 | 0.990 | 0.109 |
| Availability fusion | 66.52 | 0.37 | 0.792 | 0.279 | −0.022 | 0.071 | 1.045 | 0.983 | 0.112 |
| Aug. summary LR | 70.34 | 0.21 | 0.748 | 0.222 | −0.022 | −0.086 | 0.969 | 0.982 | 0.061 |
| Aug. summary XGB | 66.59 | 0.23 | 0.788 | 0.275 | 0.001 | −0.048 | 0.974 | 1.001 | 0.111 |
| Dual-clean | 67.12 | 1.35 | 0.783 | 0.277 | −0.135 | −0.179 | 0.976 | 0.898 | 0.104 |
| Sparse-only | 66.04 | 0.70 | 0.795 | 0.288 | −0.065 | −0.048 | 1.007 | 0.949 | 0.119 |
| Structured aug. | 66.28 | 0.62 | 0.790 | 0.286 | −0.033 | −0.022 | 1.004 | 0.975 | 0.115 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 73.58 | 3.46 | 0.699 | 0.173 | −0.079 | −0.891 | 0.617 | 0.938 | 0.018 |
| Summary XGB | 67.23 | 0.88 | 0.784 | 0.265 | −0.022 | −0.095 | 0.963 | 0.983 | 0.103 |
| Plain GRU-D | 69.52 | 3.75 | 0.775 | 0.253 | −0.324 | −0.477 | 0.907 | 0.777 | 0.072 |
| Aug. GRU-D | 67.07 | 1.61 | 0.790 | 0.272 | −0.096 | −0.206 | 0.939 | 0.928 | 0.105 |
| Fixed fusion | 67.24 | 0.79 | 0.793 | 0.263 | −0.042 | 0.100 | 1.070 | 0.967 | 0.103 |
| Availability fusion | 67.07 | 0.92 | 0.788 | 0.269 | −0.050 | 0.039 | 1.044 | 0.961 | 0.105 |
| Aug. summary LR | 70.64 | 0.51 | 0.742 | 0.215 | −0.014 | −0.148 | 0.938 | 0.989 | 0.057 |
| Aug. summary XGB | 67.10 | 0.74 | 0.784 | 0.267 | −0.005 | −0.089 | 0.957 | 0.996 | 0.104 |
| Dual-clean | 69.57 | 3.80 | 0.775 | 0.253 | −0.328 | −0.488 | 0.903 | 0.775 | 0.071 |
| Sparse-only | 67.24 | 1.90 | 0.789 | 0.270 | −0.154 | −0.253 | 0.945 | 0.886 | 0.103 |
| Structured aug. | 67.23 | 1.57 | 0.785 | 0.270 | −0.093 | −0.167 | 0.959 | 0.930 | 0.103 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 74.36 | 4.23 | 0.686 | 0.165 | −0.015 | −1.006 | 0.548 | 0.988 | 0.008 |
| Summary XGB | 68.16 | 1.81 | 0.776 | 0.248 | −0.025 | −0.177 | 0.922 | 0.980 | 0.090 |
| Plain GRU-D | 74.03 | 8.26 | 0.770 | 0.234 | −0.575 | −0.806 | 0.834 | 0.648 | 0.012 |
| Aug. GRU-D | 68.52 | 3.06 | 0.784 | 0.255 | −0.175 | −0.389 | 0.878 | 0.874 | 0.086 |
| Fixed fusion | 67.91 | 1.45 | 0.788 | 0.252 | −0.081 | −0.053 | 1.013 | 0.937 | 0.094 |
| Availability fusion | 67.90 | 1.75 | 0.784 | 0.254 | −0.050 | 0.016 | 1.032 | 0.960 | 0.094 |
| Aug. summary LR | 71.22 | 1.09 | 0.735 | 0.204 | 0.014 | −0.231 | 0.890 | 1.012 | 0.049 |
| Aug. summary XGB | 67.87 | 1.51 | 0.777 | 0.252 | 0.002 | −0.138 | 0.929 | 1.002 | 0.094 |
| Dual-clean | 74.15 | 8.38 | 0.769 | 0.234 | −0.581 | −0.817 | 0.830 | 0.645 | 0.010 |
| Sparse-only | 69.24 | 3.90 | 0.783 | 0.252 | −0.278 | −0.506 | 0.866 | 0.807 | 0.076 |
| Structured aug. | 68.66 | 3.00 | 0.780 | 0.253 | −0.172 | −0.349 | 0.900 | 0.877 | 0.084 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7b. Sampling timestamp deletion in MIMIC-IV testing

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 66.85 | 1.41 | 0.693 | 0.158 | −0.201 | −0.821 | 0.705 | 0.844 | 0.007 |
| Summary XGB | 63.89 | 0.70 | 0.759 | 0.208 | −0.164 | −0.524 | 0.818 | 0.876 | 0.051 |
| Plain GRU-D | 65.34 | 1.48 | 0.736 | 0.204 | −0.203 | −0.762 | 0.716 | 0.850 | 0.029 |
| Aug. GRU-D | 63.84 | 0.48 | 0.749 | 0.215 | −0.114 | −0.588 | 0.766 | 0.911 | 0.051 |
| Fixed fusion | 63.79 | 0.28 | 0.753 | 0.205 | −0.115 | −0.400 | 0.863 | 0.909 | 0.052 |
| Availability fusion | 63.85 | 0.42 | 0.745 | 0.212 | −0.118 | −0.503 | 0.814 | 0.907 | 0.051 |
| Aug. summary LR | 65.59 | 0.22 | 0.711 | 0.161 | −0.150 | −0.437 | 0.869 | 0.879 | 0.025 |
| Aug. summary XGB | 64.09 | 0.35 | 0.763 | 0.206 | −0.162 | −0.540 | 0.809 | 0.877 | 0.048 |
| Dual-clean | 65.29 | 1.46 | 0.736 | 0.204 | −0.204 | −0.759 | 0.718 | 0.849 | 0.030 |
| Sparse-only | 63.88 | 0.58 | 0.749 | 0.213 | −0.131 | −0.584 | 0.775 | 0.899 | 0.051 |
| Structured aug. | 63.63 | 0.30 | 0.755 | 0.217 | −0.092 | −0.528 | 0.787 | 0.928 | 0.055 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 68.03 | 2.60 | 0.678 | 0.148 | −0.211 | −1.035 | 0.606 | 0.840 | −0.011 |
| Summary XGB | 64.65 | 1.46 | 0.748 | 0.204 | −0.199 | −0.628 | 0.782 | 0.851 | 0.039 |
| Plain GRU-D | 68.10 | 4.23 | 0.724 | 0.188 | −0.367 | −1.007 | 0.645 | 0.750 | −0.012 |
| Aug. GRU-D | 64.61 | 1.25 | 0.744 | 0.207 | −0.158 | −0.699 | 0.727 | 0.881 | 0.040 |
| Fixed fusion | 64.23 | 0.71 | 0.749 | 0.198 | −0.136 | −0.486 | 0.830 | 0.894 | 0.046 |
| Availability fusion | 64.38 | 0.95 | 0.741 | 0.202 | −0.148 | −0.550 | 0.804 | 0.886 | 0.044 |
| Aug. summary LR | 65.84 | 0.47 | 0.704 | 0.156 | −0.144 | −0.501 | 0.837 | 0.883 | 0.022 |
| Aug. summary XGB | 64.47 | 0.72 | 0.757 | 0.205 | −0.171 | −0.585 | 0.791 | 0.871 | 0.042 |
| Dual-clean | 68.02 | 4.18 | 0.724 | 0.189 | −0.368 | −1.003 | 0.648 | 0.749 | −0.011 |
| Sparse-only | 64.92 | 1.61 | 0.743 | 0.204 | −0.209 | −0.724 | 0.734 | 0.846 | 0.035 |
| Structured aug. | 64.03 | 0.70 | 0.751 | 0.210 | −0.111 | −0.592 | 0.764 | 0.914 | 0.049 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 68.79 | 3.36 | 0.668 | 0.134 | −0.127 | −1.123 | 0.546 | 0.901 | −0.022 |
| Summary XGB | 65.92 | 2.73 | 0.737 | 0.189 | −0.245 | −0.759 | 0.735 | 0.820 | 0.021 |
| Plain GRU-D | 73.53 | 9.67 | 0.710 | 0.169 | −0.589 | −1.288 | 0.559 | 0.639 | −0.092 |
| Aug. GRU-D | 66.15 | 2.78 | 0.736 | 0.192 | −0.221 | −0.855 | 0.671 | 0.840 | 0.017 |
| Fixed fusion | 65.04 | 1.53 | 0.744 | 0.191 | −0.168 | −0.610 | 0.781 | 0.872 | 0.034 |
| Availability fusion | 65.12 | 1.70 | 0.738 | 0.191 | −0.160 | −0.597 | 0.787 | 0.877 | 0.032 |
| Aug. summary LR | 66.64 | 1.26 | 0.696 | 0.140 | −0.116 | −0.620 | 0.774 | 0.905 | 0.010 |
| Aug. summary XGB | 65.01 | 1.27 | 0.750 | 0.196 | −0.175 | −0.639 | 0.767 | 0.868 | 0.034 |
| Dual-clean | 73.38 | 9.55 | 0.710 | 0.170 | −0.588 | −1.282 | 0.563 | 0.639 | −0.090 |
| Sparse-only | 66.91 | 3.61 | 0.737 | 0.190 | −0.322 | −0.908 | 0.679 | 0.776 | 0.006 |
| Structured aug. | 64.75 | 1.42 | 0.744 | 0.197 | −0.127 | −0.676 | 0.729 | 0.903 | 0.038 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7c. Sampling timestamp deletion in the hospital cohort

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 34.98 | 0.31 | 0.715 | 0.178 | −0.387 | −1.228 | 0.663 | 0.714 | 0.076 |
| Summary XGB | 39.01 | −0.36 | 0.721 | 0.090 | −0.450 | −1.516 | 0.570 | 0.678 | −0.031 |
| Plain GRU-D | 41.12 | 0.93 | 0.712 | 0.075 | −0.551 | −1.782 | 0.481 | 0.627 | −0.086 |
| Aug. GRU-D | 40.15 | 0.54 | 0.686 | 0.072 | −0.365 | −1.958 | 0.391 | 0.733 | −0.061 |
| Fixed fusion | 37.98 | 0.23 | 0.721 | 0.081 | −0.339 | −1.426 | 0.585 | 0.740 | −0.003 |
| Availability fusion | 37.39 | −0.09 | 0.742 | 0.087 | −0.371 | −1.164 | 0.691 | 0.718 | 0.012 |
| Aug. summary LR | 33.49 | −0.06 | 0.721 | 0.233 | −0.391 | −0.683 | 0.886 | 0.701 | 0.115 |
| Aug. summary XGB | 38.33 | −0.21 | 0.719 | 0.104 | −0.367 | −1.450 | 0.577 | 0.728 | −0.013 |
| Dual-clean | 41.10 | 0.91 | 0.711 | 0.074 | −0.551 | −1.788 | 0.479 | 0.627 | −0.086 |
| Sparse-only | 40.17 | 0.79 | 0.707 | 0.075 | −0.433 | −1.763 | 0.468 | 0.692 | −0.061 |
| Structured aug. | 39.38 | 0.34 | 0.697 | 0.074 | −0.314 | −1.820 | 0.434 | 0.763 | −0.040 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 34.52 | −0.15 | 0.718 | 0.216 | −0.430 | −1.186 | 0.685 | 0.695 | 0.088 |
| Summary XGB | 38.54 | −0.83 | 0.716 | 0.096 | −0.445 | −1.473 | 0.588 | 0.679 | −0.018 |
| Plain GRU-D | 42.16 | 1.97 | 0.714 | 0.076 | −0.617 | −1.839 | 0.468 | 0.597 | −0.114 |
| Aug. GRU-D | 40.72 | 1.11 | 0.687 | 0.071 | −0.388 | −1.988 | 0.383 | 0.721 | −0.076 |
| Fixed fusion | 38.21 | 0.46 | 0.723 | 0.080 | −0.350 | −1.453 | 0.577 | 0.734 | −0.010 |
| Availability fusion | 37.13 | −0.35 | 0.745 | 0.091 | −0.362 | −1.087 | 0.718 | 0.723 | 0.019 |
| Aug. summary LR | 33.37 | −0.19 | 0.719 | 0.227 | −0.409 | −0.742 | 0.868 | 0.692 | 0.118 |
| Aug. summary XGB | 38.08 | −0.47 | 0.711 | 0.105 | −0.349 | −1.454 | 0.575 | 0.737 | −0.006 |
| Dual-clean | 42.12 | 1.93 | 0.713 | 0.075 | −0.616 | −1.843 | 0.467 | 0.597 | −0.113 |
| Sparse-only | 41.02 | 1.64 | 0.707 | 0.074 | −0.475 | −1.826 | 0.450 | 0.671 | −0.084 |
| Structured aug. | 39.67 | 0.63 | 0.699 | 0.073 | −0.326 | −1.832 | 0.431 | 0.757 | −0.048 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 33.89 | −0.78 | 0.723 | 0.238 | −0.415 | −1.109 | 0.712 | 0.706 | 0.105 |
| Summary XGB | 38.69 | −0.68 | 0.717 | 0.094 | −0.445 | −1.499 | 0.579 | 0.677 | −0.022 |
| Plain GRU-D | 43.64 | 3.45 | 0.717 | 0.076 | −0.697 | −1.901 | 0.453 | 0.564 | −0.153 |
| Aug. GRU-D | 41.09 | 1.48 | 0.690 | 0.072 | −0.405 | −1.991 | 0.383 | 0.712 | −0.086 |
| Fixed fusion | 38.39 | 0.63 | 0.727 | 0.080 | −0.358 | −1.464 | 0.574 | 0.730 | −0.014 |
| Availability fusion | 36.86 | −0.62 | 0.748 | 0.092 | −0.349 | −0.996 | 0.749 | 0.730 | 0.026 |
| Aug. summary LR | 33.51 | −0.05 | 0.720 | 0.229 | −0.410 | −0.777 | 0.854 | 0.692 | 0.115 |
| Aug. summary XGB | 38.19 | −0.36 | 0.707 | 0.098 | −0.331 | −1.502 | 0.556 | 0.747 | −0.009 |
| Dual-clean | 43.57 | 3.38 | 0.716 | 0.076 | −0.697 | −1.903 | 0.453 | 0.563 | −0.151 |
| Sparse-only | 41.81 | 2.43 | 0.708 | 0.074 | −0.518 | −1.880 | 0.436 | 0.649 | −0.105 |
| Structured aug. | 39.78 | 0.74 | 0.703 | 0.074 | −0.329 | −1.820 | 0.436 | 0.755 | −0.051 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7d. Sampling day deletion in development

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 70.61 | 0.48 | 0.741 | 0.218 | 0.026 | −0.130 | 0.929 | 1.023 | 0.058 |
| Summary XGB | 66.91 | 0.56 | 0.787 | 0.269 | −0.003 | −0.056 | 0.973 | 0.998 | 0.107 |
| Plain GRU-D | 68.62 | 2.85 | 0.781 | 0.263 | −0.230 | −0.401 | 0.902 | 0.838 | 0.084 |
| Aug. GRU-D | 66.38 | 0.92 | 0.795 | 0.284 | −0.054 | −0.119 | 0.964 | 0.959 | 0.114 |
| Fixed fusion | 66.89 | 0.44 | 0.797 | 0.270 | −0.021 | 0.172 | 1.095 | 0.983 | 0.107 |
| Availability fusion | 66.92 | 0.77 | 0.790 | 0.272 | 0.000 | 0.070 | 1.034 | 1.000 | 0.107 |
| Aug. summary LR | 70.47 | 0.34 | 0.748 | 0.221 | −0.002 | −0.054 | 0.975 | 0.998 | 0.059 |
| Aug. summary XGB | 66.85 | 0.48 | 0.787 | 0.269 | 0.010 | −0.063 | 0.963 | 1.008 | 0.108 |
| Dual-clean | 68.67 | 2.90 | 0.781 | 0.263 | −0.233 | −0.412 | 0.897 | 0.835 | 0.084 |
| Sparse-only | 66.51 | 1.17 | 0.794 | 0.281 | −0.100 | −0.157 | 0.968 | 0.924 | 0.112 |
| Structured aug. | 66.59 | 0.93 | 0.790 | 0.281 | −0.049 | −0.076 | 0.984 | 0.963 | 0.111 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 71.34 | 1.22 | 0.723 | 0.203 | 0.084 | −0.308 | 0.829 | 1.074 | 0.048 |
| Summary XGB | 67.74 | 1.39 | 0.778 | 0.254 | −0.006 | −0.140 | 0.933 | 0.995 | 0.096 |
| Plain GRU-D | 72.36 | 6.58 | 0.774 | 0.243 | −0.463 | −0.722 | 0.827 | 0.707 | 0.034 |
| Aug. GRU-D | 67.56 | 2.11 | 0.789 | 0.267 | −0.123 | −0.289 | 0.908 | 0.909 | 0.098 |
| Fixed fusion | 67.45 | 0.99 | 0.792 | 0.260 | −0.055 | 0.033 | 1.043 | 0.957 | 0.100 |
| Availability fusion | 67.70 | 1.55 | 0.785 | 0.258 | −0.006 | 0.051 | 1.027 | 0.995 | 0.096 |
| Aug. summary LR | 70.95 | 0.82 | 0.741 | 0.211 | 0.017 | −0.136 | 0.931 | 1.015 | 0.053 |
| Aug. summary XGB | 67.58 | 1.22 | 0.779 | 0.256 | 0.013 | −0.121 | 0.932 | 1.011 | 0.098 |
| Dual-clean | 72.46 | 6.69 | 0.774 | 0.242 | −0.468 | −0.734 | 0.822 | 0.704 | 0.033 |
| Sparse-only | 68.13 | 2.78 | 0.788 | 0.263 | −0.208 | −0.396 | 0.894 | 0.851 | 0.091 |
| Structured aug. | 67.78 | 2.12 | 0.784 | 0.266 | −0.118 | −0.246 | 0.930 | 0.914 | 0.095 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 72.50 | 2.37 | 0.705 | 0.182 | 0.165 | −0.520 | 0.715 | 1.151 | 0.032 |
| Summary XGB | 68.94 | 2.59 | 0.768 | 0.233 | −0.007 | −0.244 | 0.882 | 0.994 | 0.080 |
| Plain GRU-D | 77.33 | 11.56 | 0.769 | 0.228 | −0.690 | −0.964 | 0.783 | 0.603 | −0.032 |
| Aug. GRU-D | 69.29 | 3.84 | 0.782 | 0.248 | −0.200 | −0.462 | 0.849 | 0.858 | 0.075 |
| Fixed fusion | 68.26 | 1.80 | 0.786 | 0.248 | −0.093 | −0.117 | 0.986 | 0.928 | 0.089 |
| Availability fusion | 68.59 | 2.44 | 0.779 | 0.244 | −0.002 | 0.023 | 1.012 | 0.998 | 0.085 |
| Aug. summary LR | 71.76 | 1.63 | 0.733 | 0.195 | 0.041 | −0.276 | 0.861 | 1.036 | 0.042 |
| Aug. summary XGB | 68.70 | 2.34 | 0.771 | 0.236 | 0.021 | −0.194 | 0.893 | 1.018 | 0.083 |
| Dual-clean | 77.51 | 11.74 | 0.769 | 0.228 | −0.697 | −0.975 | 0.778 | 0.600 | −0.034 |
| Sparse-only | 70.45 | 5.11 | 0.782 | 0.246 | −0.326 | −0.613 | 0.827 | 0.781 | 0.060 |
| Structured aug. | 69.51 | 3.85 | 0.778 | 0.246 | −0.195 | −0.423 | 0.870 | 0.863 | 0.072 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7e. Sampling day deletion in MIMIC-IV testing

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 65.91 | 0.47 | 0.713 | 0.160 | −0.102 | −0.510 | 0.816 | 0.916 | 0.021 |
| Summary XGB | 63.99 | 0.80 | 0.762 | 0.208 | −0.175 | −0.535 | 0.817 | 0.868 | 0.049 |
| Plain GRU-D | 67.05 | 3.18 | 0.736 | 0.195 | −0.273 | −0.893 | 0.671 | 0.808 | 0.004 |
| Aug. GRU-D | 64.04 | 0.68 | 0.750 | 0.217 | −0.122 | −0.608 | 0.759 | 0.907 | 0.049 |
| Fixed fusion | 63.90 | 0.38 | 0.753 | 0.203 | −0.118 | −0.421 | 0.854 | 0.907 | 0.051 |
| Availability fusion | 63.91 | 0.49 | 0.747 | 0.207 | −0.099 | −0.476 | 0.819 | 0.922 | 0.050 |
| Aug. summary LR | 65.81 | 0.44 | 0.713 | 0.159 | −0.134 | −0.435 | 0.864 | 0.891 | 0.022 |
| Aug. summary XGB | 64.12 | 0.38 | 0.765 | 0.206 | −0.168 | −0.542 | 0.809 | 0.873 | 0.047 |
| Dual-clean | 66.98 | 3.15 | 0.736 | 0.195 | −0.274 | −0.889 | 0.674 | 0.807 | 0.005 |
| Sparse-only | 64.33 | 1.02 | 0.750 | 0.213 | −0.164 | −0.636 | 0.761 | 0.877 | 0.044 |
| Structured aug. | 63.56 | 0.23 | 0.755 | 0.218 | −0.080 | −0.518 | 0.787 | 0.937 | 0.056 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 66.79 | 1.36 | 0.697 | 0.144 | −0.035 | −0.658 | 0.729 | 0.970 | 0.008 |
| Summary XGB | 64.96 | 1.77 | 0.755 | 0.196 | −0.218 | −0.641 | 0.782 | 0.838 | 0.035 |
| Plain GRU-D | 71.36 | 7.49 | 0.725 | 0.176 | −0.475 | −1.159 | 0.594 | 0.698 | −0.060 |
| Aug. GRU-D | 65.29 | 1.93 | 0.745 | 0.199 | −0.176 | −0.747 | 0.710 | 0.870 | 0.030 |
| Fixed fusion | 64.57 | 1.06 | 0.748 | 0.194 | −0.145 | −0.535 | 0.810 | 0.888 | 0.041 |
| Availability fusion | 64.43 | 1.01 | 0.744 | 0.195 | −0.112 | −0.507 | 0.811 | 0.911 | 0.043 |
| Aug. summary LR | 66.67 | 1.30 | 0.704 | 0.143 | −0.121 | −0.576 | 0.796 | 0.901 | 0.009 |
| Aug. summary XGB | 64.53 | 0.79 | 0.761 | 0.198 | −0.172 | −0.581 | 0.792 | 0.870 | 0.041 |
| Dual-clean | 71.23 | 7.39 | 0.725 | 0.176 | −0.475 | −1.153 | 0.597 | 0.697 | −0.058 |
| Sparse-only | 65.97 | 2.66 | 0.747 | 0.195 | −0.263 | −0.801 | 0.714 | 0.812 | 0.020 |
| Structured aug. | 64.21 | 0.88 | 0.751 | 0.202 | −0.095 | −0.591 | 0.759 | 0.926 | 0.046 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 68.04 | 2.61 | 0.680 | 0.124 | 0.074 | −0.875 | 0.612 | 1.066 | −0.011 |
| Summary XGB | 66.35 | 3.16 | 0.742 | 0.180 | −0.261 | −0.776 | 0.731 | 0.811 | 0.014 |
| Plain GRU-D | 77.08 | 13.21 | 0.709 | 0.155 | −0.673 | −1.388 | 0.522 | 0.608 | −0.145 |
| Aug. GRU-D | 67.36 | 3.99 | 0.735 | 0.177 | −0.240 | −0.919 | 0.644 | 0.829 | −0.001 |
| Fixed fusion | 65.67 | 2.15 | 0.742 | 0.183 | −0.177 | −0.673 | 0.754 | 0.866 | 0.024 |
| Availability fusion | 65.18 | 1.75 | 0.737 | 0.185 | −0.118 | −0.565 | 0.788 | 0.907 | 0.032 |
| Aug. summary LR | 68.06 | 2.69 | 0.688 | 0.123 | −0.092 | −0.843 | 0.671 | 0.924 | −0.011 |
| Aug. summary XGB | 65.23 | 1.49 | 0.752 | 0.185 | −0.162 | −0.637 | 0.762 | 0.876 | 0.031 |
| Dual-clean | 76.86 | 13.03 | 0.710 | 0.156 | −0.671 | −1.382 | 0.526 | 0.608 | −0.142 |
| Sparse-only | 68.40 | 5.10 | 0.739 | 0.177 | −0.370 | −0.981 | 0.656 | 0.750 | −0.016 |
| Structured aug. | 65.38 | 2.05 | 0.742 | 0.183 | −0.114 | −0.706 | 0.711 | 0.912 | 0.029 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7f. Sampling day deletion in the hospital cohort

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 34.33 | −0.34 | 0.717 | 0.180 | −0.305 | −1.064 | 0.707 | 0.763 | 0.093 |
| Summary XGB | 39.15 | −0.22 | 0.720 | 0.088 | −0.450 | −1.541 | 0.562 | 0.678 | −0.034 |
| Plain GRU-D | 41.09 | 0.90 | 0.716 | 0.090 | −0.579 | −1.750 | 0.496 | 0.615 | −0.085 |
| Aug. GRU-D | 39.82 | 0.21 | 0.688 | 0.077 | −0.359 | −1.913 | 0.406 | 0.736 | −0.052 |
| Fixed fusion | 37.83 | 0.07 | 0.722 | 0.082 | −0.336 | −1.390 | 0.597 | 0.742 | 0.001 |
| Availability fusion | 37.23 | −0.25 | 0.742 | 0.087 | −0.357 | −1.130 | 0.700 | 0.726 | 0.017 |
| Aug. summary LR | 33.31 | −0.24 | 0.725 | 0.237 | −0.368 | −0.540 | 0.933 | 0.714 | 0.120 |
| Aug. summary XGB | 38.34 | −0.21 | 0.722 | 0.100 | −0.360 | −1.435 | 0.582 | 0.731 | −0.013 |
| Dual-clean | 41.07 | 0.88 | 0.715 | 0.090 | −0.579 | −1.755 | 0.494 | 0.614 | −0.085 |
| Sparse-only | 39.94 | 0.56 | 0.712 | 0.082 | −0.444 | −1.712 | 0.487 | 0.685 | −0.055 |
| Structured aug. | 39.14 | 0.09 | 0.699 | 0.076 | −0.304 | −1.783 | 0.446 | 0.770 | −0.034 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 34.12 | −0.55 | 0.714 | 0.191 | −0.248 | −0.990 | 0.721 | 0.803 | 0.099 |
| Summary XGB | 38.89 | −0.48 | 0.715 | 0.087 | −0.435 | −1.530 | 0.565 | 0.685 | −0.028 |
| Plain GRU-D | 42.20 | 2.01 | 0.716 | 0.110 | −0.661 | −1.810 | 0.483 | 0.580 | −0.115 |
| Aug. GRU-D | 40.08 | 0.48 | 0.686 | 0.079 | −0.377 | −1.928 | 0.402 | 0.727 | −0.059 |
| Fixed fusion | 37.92 | 0.17 | 0.723 | 0.083 | −0.345 | −1.401 | 0.594 | 0.737 | −0.002 |
| Availability fusion | 37.06 | −0.42 | 0.740 | 0.087 | −0.344 | −1.092 | 0.712 | 0.734 | 0.021 |
| Aug. summary LR | 33.52 | −0.04 | 0.723 | 0.229 | −0.370 | −0.637 | 0.896 | 0.715 | 0.115 |
| Aug. summary XGB | 38.18 | −0.36 | 0.717 | 0.096 | −0.334 | −1.433 | 0.580 | 0.746 | −0.009 |
| Dual-clean | 42.16 | 1.97 | 0.715 | 0.109 | −0.660 | −1.813 | 0.483 | 0.579 | −0.114 |
| Sparse-only | 40.57 | 1.18 | 0.709 | 0.086 | −0.494 | −1.771 | 0.472 | 0.660 | −0.072 |
| Structured aug. | 39.26 | 0.21 | 0.697 | 0.078 | −0.311 | −1.801 | 0.440 | 0.765 | −0.037 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 33.96 | −0.71 | 0.717 | 0.198 | −0.180 | −0.863 | 0.751 | 0.852 | 0.103 |
| Summary XGB | 38.73 | −0.64 | 0.717 | 0.084 | −0.425 | −1.502 | 0.574 | 0.690 | −0.023 |
| Plain GRU-D | 43.60 | 3.41 | 0.714 | 0.123 | −0.740 | −1.881 | 0.465 | 0.549 | −0.152 |
| Aug. GRU-D | 40.38 | 0.77 | 0.685 | 0.081 | −0.396 | −1.937 | 0.400 | 0.718 | −0.067 |
| Fixed fusion | 38.04 | 0.28 | 0.725 | 0.083 | −0.353 | −1.413 | 0.591 | 0.732 | −0.005 |
| Availability fusion | 36.90 | −0.58 | 0.739 | 0.088 | −0.335 | −1.047 | 0.728 | 0.739 | 0.025 |
| Aug. summary LR | 33.91 | 0.35 | 0.721 | 0.215 | −0.376 | −0.786 | 0.841 | 0.713 | 0.104 |
| Aug. summary XGB | 38.07 | −0.48 | 0.712 | 0.086 | −0.316 | −1.442 | 0.574 | 0.757 | −0.006 |
| Dual-clean | 43.54 | 3.34 | 0.713 | 0.123 | −0.739 | −1.884 | 0.465 | 0.548 | −0.150 |
| Sparse-only | 41.29 | 1.90 | 0.707 | 0.089 | −0.541 | −1.829 | 0.456 | 0.638 | −0.091 |
| Structured aug. | 39.40 | 0.35 | 0.696 | 0.079 | −0.319 | −1.812 | 0.437 | 0.761 | −0.041 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7g. Panel day deletion in development

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 70.70 | 0.57 | 0.739 | 0.215 | 0.023 | −0.153 | 0.920 | 1.020 | 0.056 |
| Summary XGB | 66.83 | 0.48 | 0.788 | 0.271 | −0.002 | −0.042 | 0.979 | 0.999 | 0.108 |
| Plain GRU-D | 67.64 | 1.87 | 0.785 | 0.277 | −0.208 | −0.309 | 0.943 | 0.850 | 0.097 |
| Aug. GRU-D | 66.17 | 0.71 | 0.796 | 0.287 | −0.050 | −0.100 | 0.972 | 0.962 | 0.117 |
| Fixed fusion | 66.80 | 0.35 | 0.798 | 0.272 | −0.019 | 0.183 | 1.099 | 0.985 | 0.108 |
| Availability fusion | 66.85 | 0.70 | 0.792 | 0.273 | −0.010 | 0.079 | 1.043 | 0.992 | 0.108 |
| Aug. summary LR | 70.48 | 0.35 | 0.749 | 0.221 | −0.002 | −0.047 | 0.979 | 0.999 | 0.059 |
| Aug. summary XGB | 66.74 | 0.38 | 0.788 | 0.272 | 0.013 | −0.044 | 0.971 | 1.011 | 0.109 |
| Dual-clean | 67.66 | 1.89 | 0.785 | 0.277 | −0.211 | −0.319 | 0.939 | 0.849 | 0.097 |
| Sparse-only | 66.23 | 0.89 | 0.796 | 0.286 | −0.095 | −0.129 | 0.980 | 0.928 | 0.116 |
| Structured aug. | 66.38 | 0.72 | 0.791 | 0.285 | −0.045 | −0.057 | 0.992 | 0.966 | 0.114 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 71.53 | 1.41 | 0.721 | 0.199 | 0.079 | −0.353 | 0.812 | 1.069 | 0.045 |
| Summary XGB | 67.62 | 1.27 | 0.780 | 0.257 | −0.002 | −0.113 | 0.944 | 0.999 | 0.098 |
| Plain GRU-D | 71.02 | 5.25 | 0.779 | 0.254 | −0.434 | −0.638 | 0.865 | 0.720 | 0.052 |
| Aug. GRU-D | 67.34 | 1.89 | 0.790 | 0.270 | −0.117 | −0.265 | 0.917 | 0.914 | 0.101 |
| Fixed fusion | 67.37 | 0.92 | 0.792 | 0.261 | −0.052 | 0.045 | 1.047 | 0.959 | 0.101 |
| Availability fusion | 67.67 | 1.52 | 0.787 | 0.258 | −0.021 | 0.054 | 1.036 | 0.983 | 0.097 |
| Aug. summary LR | 71.04 | 0.91 | 0.741 | 0.208 | 0.017 | −0.141 | 0.928 | 1.015 | 0.052 |
| Aug. summary XGB | 67.46 | 1.10 | 0.781 | 0.258 | 0.022 | −0.086 | 0.945 | 1.018 | 0.100 |
| Dual-clean | 71.09 | 5.32 | 0.778 | 0.254 | −0.438 | −0.649 | 0.861 | 0.718 | 0.051 |
| Sparse-only | 67.77 | 2.43 | 0.790 | 0.267 | −0.200 | −0.363 | 0.908 | 0.856 | 0.095 |
| Structured aug. | 67.60 | 1.94 | 0.785 | 0.268 | −0.111 | −0.226 | 0.937 | 0.918 | 0.098 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 72.68 | 2.56 | 0.703 | 0.178 | 0.160 | −0.555 | 0.702 | 1.145 | 0.030 |
| Summary XGB | 68.84 | 2.49 | 0.770 | 0.235 | −0.002 | −0.217 | 0.893 | 0.998 | 0.081 |
| Plain GRU-D | 76.11 | 10.34 | 0.774 | 0.235 | −0.667 | −0.910 | 0.810 | 0.611 | −0.016 |
| Aug. GRU-D | 69.04 | 3.58 | 0.784 | 0.251 | −0.194 | −0.441 | 0.858 | 0.862 | 0.079 |
| Fixed fusion | 68.17 | 1.72 | 0.786 | 0.249 | −0.090 | −0.107 | 0.990 | 0.930 | 0.090 |
| Availability fusion | 68.66 | 2.50 | 0.779 | 0.242 | −0.015 | 0.011 | 1.012 | 0.988 | 0.084 |
| Aug. summary LR | 71.83 | 1.71 | 0.733 | 0.193 | 0.042 | −0.279 | 0.859 | 1.036 | 0.041 |
| Aug. summary XGB | 68.57 | 2.21 | 0.773 | 0.238 | 0.031 | −0.162 | 0.905 | 1.026 | 0.085 |
| Dual-clean | 76.25 | 10.49 | 0.773 | 0.236 | −0.674 | −0.921 | 0.806 | 0.609 | −0.018 |
| Sparse-only | 70.08 | 4.74 | 0.784 | 0.250 | −0.318 | −0.588 | 0.838 | 0.785 | 0.065 |
| Structured aug. | 69.26 | 3.60 | 0.779 | 0.249 | −0.188 | −0.403 | 0.878 | 0.867 | 0.076 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7h. Panel day deletion in MIMIC-IV testing

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 66.10 | 0.67 | 0.708 | 0.156 | −0.111 | −0.569 | 0.793 | 0.909 | 0.018 |
| Summary XGB | 64.09 | 0.90 | 0.762 | 0.206 | −0.169 | −0.534 | 0.815 | 0.872 | 0.048 |
| Plain GRU-D | 66.69 | 2.82 | 0.734 | 0.198 | −0.261 | −0.878 | 0.675 | 0.814 | 0.009 |
| Aug. GRU-D | 64.17 | 0.81 | 0.749 | 0.215 | −0.122 | −0.625 | 0.751 | 0.907 | 0.047 |
| Fixed fusion | 63.99 | 0.47 | 0.752 | 0.202 | −0.118 | −0.436 | 0.847 | 0.907 | 0.049 |
| Availability fusion | 64.07 | 0.65 | 0.747 | 0.207 | −0.111 | −0.497 | 0.814 | 0.912 | 0.048 |
| Aug. summary LR | 65.94 | 0.57 | 0.709 | 0.156 | −0.138 | −0.483 | 0.843 | 0.888 | 0.020 |
| Aug. summary XGB | 64.28 | 0.54 | 0.765 | 0.204 | −0.161 | −0.545 | 0.806 | 0.878 | 0.045 |
| Dual-clean | 66.63 | 2.79 | 0.734 | 0.198 | −0.262 | −0.875 | 0.678 | 0.813 | 0.010 |
| Sparse-only | 64.41 | 1.11 | 0.749 | 0.209 | −0.156 | −0.646 | 0.754 | 0.882 | 0.043 |
| Structured aug. | 63.77 | 0.44 | 0.753 | 0.215 | −0.084 | −0.546 | 0.776 | 0.934 | 0.053 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 66.84 | 1.40 | 0.693 | 0.143 | −0.040 | −0.691 | 0.717 | 0.966 | 0.007 |
| Summary XGB | 65.09 | 1.90 | 0.752 | 0.195 | −0.204 | −0.642 | 0.777 | 0.848 | 0.033 |
| Plain GRU-D | 70.64 | 6.78 | 0.721 | 0.178 | −0.450 | −1.142 | 0.597 | 0.709 | −0.050 |
| Aug. GRU-D | 65.31 | 1.95 | 0.742 | 0.201 | −0.169 | −0.758 | 0.702 | 0.874 | 0.030 |
| Fixed fusion | 64.63 | 1.11 | 0.747 | 0.196 | −0.142 | −0.542 | 0.805 | 0.890 | 0.040 |
| Availability fusion | 64.64 | 1.22 | 0.743 | 0.197 | −0.128 | −0.537 | 0.803 | 0.900 | 0.040 |
| Aug. summary LR | 66.65 | 1.28 | 0.698 | 0.144 | −0.118 | −0.601 | 0.784 | 0.903 | 0.010 |
| Aug. summary XGB | 64.77 | 1.02 | 0.759 | 0.196 | −0.159 | −0.579 | 0.789 | 0.879 | 0.038 |
| Dual-clean | 70.53 | 6.69 | 0.722 | 0.179 | −0.450 | −1.136 | 0.601 | 0.708 | −0.048 |
| Sparse-only | 65.93 | 2.63 | 0.744 | 0.196 | −0.247 | −0.808 | 0.705 | 0.822 | 0.020 |
| Structured aug. | 64.36 | 1.03 | 0.747 | 0.202 | −0.095 | −0.618 | 0.746 | 0.926 | 0.044 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 67.94 | 2.50 | 0.684 | 0.124 | 0.064 | −0.839 | 0.628 | 1.057 | −0.009 |
| Summary XGB | 66.32 | 3.13 | 0.739 | 0.179 | −0.254 | −0.777 | 0.728 | 0.814 | 0.015 |
| Plain GRU-D | 76.31 | 12.45 | 0.707 | 0.159 | −0.656 | −1.376 | 0.526 | 0.614 | −0.134 |
| Aug. GRU-D | 67.12 | 3.76 | 0.735 | 0.181 | −0.235 | −0.909 | 0.647 | 0.832 | 0.003 |
| Fixed fusion | 65.57 | 2.05 | 0.742 | 0.186 | −0.174 | −0.665 | 0.757 | 0.868 | 0.026 |
| Availability fusion | 65.21 | 1.79 | 0.737 | 0.188 | −0.133 | −0.580 | 0.787 | 0.897 | 0.031 |
| Aug. summary LR | 67.97 | 2.60 | 0.690 | 0.124 | −0.095 | −0.818 | 0.683 | 0.921 | −0.010 |
| Aug. summary XGB | 65.16 | 1.42 | 0.752 | 0.186 | −0.158 | −0.624 | 0.768 | 0.879 | 0.032 |
| Dual-clean | 76.11 | 12.28 | 0.707 | 0.160 | −0.655 | −1.369 | 0.530 | 0.613 | −0.131 |
| Sparse-only | 68.09 | 4.78 | 0.739 | 0.180 | −0.359 | −0.968 | 0.659 | 0.756 | −0.012 |
| Structured aug. | 65.24 | 1.91 | 0.742 | 0.186 | −0.115 | −0.701 | 0.714 | 0.912 | 0.031 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S7i. Panel day deletion in the hospital cohort

**A. 25% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 34.31 | −0.36 | 0.714 | 0.184 | −0.320 | −1.115 | 0.691 | 0.754 | 0.093 |
| Summary XGB | 38.69 | −0.68 | 0.722 | 0.093 | −0.449 | −1.473 | 0.587 | 0.678 | −0.022 |
| Plain GRU-D | 41.15 | 0.96 | 0.711 | 0.081 | −0.577 | −1.777 | 0.485 | 0.615 | −0.087 |
| Aug. GRU-D | 39.94 | 0.33 | 0.684 | 0.073 | −0.363 | −1.935 | 0.399 | 0.734 | −0.055 |
| Fixed fusion | 37.89 | 0.13 | 0.721 | 0.081 | −0.338 | −1.402 | 0.593 | 0.741 | −0.001 |
| Availability fusion | 37.27 | −0.21 | 0.741 | 0.086 | −0.361 | −1.145 | 0.695 | 0.724 | 0.015 |
| Aug. summary LR | 33.33 | −0.23 | 0.720 | 0.243 | −0.379 | −0.618 | 0.907 | 0.708 | 0.119 |
| Aug. summary XGB | 38.13 | −0.42 | 0.719 | 0.109 | −0.364 | −1.427 | 0.586 | 0.728 | −0.007 |
| Dual-clean | 41.13 | 0.94 | 0.709 | 0.080 | −0.576 | −1.781 | 0.485 | 0.615 | −0.087 |
| Sparse-only | 40.08 | 0.69 | 0.706 | 0.080 | −0.445 | −1.746 | 0.475 | 0.685 | −0.059 |
| Structured aug. | 39.23 | 0.19 | 0.696 | 0.075 | −0.311 | −1.807 | 0.438 | 0.765 | −0.037 |

**B. 50% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 33.99 | −0.68 | 0.712 | 0.198 | −0.265 | −1.043 | 0.706 | 0.792 | 0.102 |
| Summary XGB | 38.70 | −0.67 | 0.717 | 0.089 | −0.439 | −1.497 | 0.577 | 0.682 | −0.022 |
| Plain GRU-D | 42.28 | 2.09 | 0.711 | 0.102 | −0.663 | −1.827 | 0.477 | 0.579 | −0.117 |
| Aug. GRU-D | 40.38 | 0.77 | 0.684 | 0.078 | −0.386 | −1.946 | 0.396 | 0.722 | −0.067 |
| Fixed fusion | 38.05 | 0.29 | 0.724 | 0.083 | −0.349 | −1.415 | 0.590 | 0.735 | −0.005 |
| Availability fusion | 37.07 | −0.41 | 0.740 | 0.088 | −0.346 | −1.098 | 0.710 | 0.733 | 0.021 |
| Aug. summary LR | 33.37 | −0.19 | 0.718 | 0.242 | −0.376 | −0.655 | 0.891 | 0.711 | 0.118 |
| Aug. summary XGB | 38.22 | −0.33 | 0.713 | 0.101 | −0.343 | −1.471 | 0.567 | 0.740 | −0.010 |
| Dual-clean | 42.23 | 2.04 | 0.710 | 0.098 | −0.662 | −1.829 | 0.477 | 0.578 | −0.116 |
| Sparse-only | 40.90 | 1.52 | 0.706 | 0.089 | −0.500 | −1.804 | 0.460 | 0.658 | −0.081 |
| Structured aug. | 39.56 | 0.51 | 0.696 | 0.079 | −0.323 | −1.828 | 0.432 | 0.759 | −0.045 |

**C. 75% nominal deletion of eligible follow-up groups**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 33.83 | −0.84 | 0.711 | 0.207 | −0.197 | −0.952 | 0.723 | 0.840 | 0.106 |
| Summary XGB | 38.52 | −0.85 | 0.714 | 0.086 | −0.425 | −1.484 | 0.581 | 0.688 | −0.018 |
| Plain GRU-D | 43.55 | 3.36 | 0.712 | 0.119 | −0.744 | −1.876 | 0.467 | 0.547 | −0.151 |
| Aug. GRU-D | 40.45 | 0.85 | 0.682 | 0.081 | −0.397 | −1.939 | 0.399 | 0.718 | −0.069 |
| Fixed fusion | 38.07 | 0.31 | 0.726 | 0.084 | −0.354 | −1.412 | 0.591 | 0.732 | −0.006 |
| Availability fusion | 36.85 | −0.63 | 0.740 | 0.088 | −0.331 | −1.027 | 0.734 | 0.742 | 0.026 |
| Aug. summary LR | 33.56 | 0.01 | 0.717 | 0.235 | −0.378 | −0.755 | 0.853 | 0.711 | 0.113 |
| Aug. summary XGB | 37.96 | −0.58 | 0.706 | 0.089 | −0.316 | −1.467 | 0.566 | 0.756 | −0.003 |
| Dual-clean | 43.48 | 3.29 | 0.711 | 0.119 | −0.743 | −1.877 | 0.468 | 0.547 | −0.149 |
| Sparse-only | 41.34 | 1.96 | 0.704 | 0.095 | −0.543 | −1.832 | 0.455 | 0.638 | −0.092 |
| Structured aug. | 39.44 | 0.39 | 0.695 | 0.082 | −0.321 | −1.809 | 0.438 | 0.761 | −0.042 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

## S8

### S8a. Reporting delays in development

**A. No added delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.51 | 0.00 | 0.771 | 0.229 | 0.011 | −0.013 | 0.989 | 1.009 | 0.072 |
| Summary LR | 70.12 | 0.00 | 0.754 | 0.227 | −0.015 | −0.003 | 1.004 | 0.987 | 0.064 |
| Summary XGB | 66.35 | 0.00 | 0.793 | 0.279 | 0.002 | 0.006 | 1.001 | 1.002 | 0.114 |
| Plain GRU-D | 65.77 | 0.00 | 0.791 | 0.299 | 0.008 | 0.092 | 1.042 | 1.007 | 0.122 |
| Aug. GRU-D | 65.45 | 0.00 | 0.799 | 0.300 | 0.008 | 0.049 | 1.019 | 1.007 | 0.126 |
| Fixed fusion | 66.45 | 0.00 | 0.801 | 0.280 | 0.009 | 0.304 | 1.144 | 1.008 | 0.113 |
| Availability fusion | 66.15 | 0.00 | 0.794 | 0.287 | 0.016 | 0.093 | 1.037 | 1.014 | 0.117 |
| Aug. summary LR | 70.13 | 0.00 | 0.753 | 0.228 | −0.018 | −0.004 | 1.005 | 0.985 | 0.064 |
| Aug. summary XGB | 66.36 | 0.00 | 0.791 | 0.278 | 0.010 | −0.022 | 0.983 | 1.008 | 0.114 |
| Dual-clean | 65.77 | 0.00 | 0.791 | 0.299 | 0.008 | 0.086 | 1.039 | 1.006 | 0.122 |
| Sparse-only | 65.34 | 0.00 | 0.800 | 0.303 | −0.001 | 0.110 | 1.053 | 1.000 | 0.128 |
| Structured aug. | 65.66 | 0.00 | 0.795 | 0.297 | 0.013 | 0.091 | 1.038 | 1.011 | 0.124 |

**B. One-day delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 69.58 | 0.07 | 0.768 | 0.228 | 0.011 | −0.030 | 0.981 | 1.010 | 0.071 |
| Summary LR | 71.71 | 1.59 | 0.714 | 0.193 | 0.148 | −0.423 | 0.760 | 1.135 | 0.043 |
| Summary XGB | 68.46 | 2.11 | 0.767 | 0.244 | −0.024 | −0.233 | 0.894 | 0.981 | 0.086 |
| Plain GRU-D | 68.29 | 2.52 | 0.766 | 0.262 | −0.280 | 0.052 | 1.178 | 0.793 | 0.089 |
| Aug. GRU-D | 67.54 | 2.09 | 0.778 | 0.265 | −0.193 | 0.106 | 1.158 | 0.851 | 0.099 |
| Fixed fusion | 67.76 | 1.31 | 0.786 | 0.256 | −0.095 | 0.274 | 1.184 | 0.923 | 0.096 |
| Availability fusion | 68.31 | 2.16 | 0.775 | 0.247 | −0.010 | 0.098 | 1.052 | 0.992 | 0.088 |
| Aug. summary LR | 71.35 | 1.22 | 0.732 | 0.201 | 0.066 | −0.331 | 0.828 | 1.059 | 0.048 |
| Aug. summary XGB | 68.16 | 1.80 | 0.773 | 0.246 | −0.003 | −0.188 | 0.906 | 0.998 | 0.090 |
| Dual-clean | 68.30 | 2.53 | 0.766 | 0.262 | −0.280 | 0.037 | 1.170 | 0.794 | 0.088 |
| Sparse-only | 67.92 | 2.58 | 0.776 | 0.265 | −0.308 | 0.005 | 1.178 | 0.774 | 0.094 |
| Structured aug. | 67.99 | 2.33 | 0.772 | 0.263 | −0.266 | 0.094 | 1.194 | 0.802 | 0.093 |

**C. Two-day delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 71.79 | 2.28 | 0.692 | 0.194 | 0.285 | −0.172 | 0.817 | 1.274 | 0.042 |
| Summary LR | 76.97 | 6.84 | 0.589 | 0.133 | 1.152 | −1.799 | 0.136 | 2.566 | −0.027 |
| Summary XGB | 91.92 | 25.57 | 0.611 | 0.122 | −0.962 | −1.724 | 0.415 | 0.459 | −0.227 |
| Plain GRU-D | 86.58 | 20.80 | 0.641 | 0.148 | −0.946 | −1.007 | 0.929 | 0.457 | −0.156 |
| Aug. GRU-D | 73.84 | 8.39 | 0.692 | 0.179 | −0.492 | −0.123 | 1.209 | 0.653 | 0.014 |
| Fixed fusion | 71.02 | 4.57 | 0.714 | 0.201 | −0.168 | 0.279 | 1.215 | 0.863 | 0.052 |
| Availability fusion | 71.79 | 5.64 | 0.692 | 0.194 | 0.285 | −0.172 | 0.817 | 1.274 | 0.042 |
| Aug. summary LR | 76.37 | 6.24 | 0.589 | 0.142 | 1.006 | −2.007 | 0.077 | 2.263 | −0.019 |
| Aug. summary XGB | 92.84 | 26.48 | 0.614 | 0.117 | −0.947 | −1.687 | 0.426 | 0.471 | −0.239 |
| Dual-clean | 86.74 | 20.97 | 0.641 | 0.148 | −0.947 | −1.013 | 0.925 | 0.457 | −0.158 |
| Sparse-only | 79.14 | 13.80 | 0.680 | 0.176 | −0.751 | −0.601 | 1.085 | 0.533 | −0.056 |
| Structured aug. | 76.69 | 11.04 | 0.679 | 0.179 | −0.644 | −0.283 | 1.201 | 0.579 | −0.024 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S8b. Reporting delays in MIMIC-IV testing

**A. No added delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.73 | 0.00 | 0.729 | 0.179 | −0.118 | −0.613 | 0.769 | 0.907 | 0.023 |
| Summary LR | 65.44 | 0.00 | 0.725 | 0.169 | −0.147 | −0.428 | 0.870 | 0.882 | 0.028 |
| Summary XGB | 63.19 | 0.00 | 0.769 | 0.213 | −0.141 | −0.443 | 0.848 | 0.892 | 0.061 |
| Plain GRU-D | 63.87 | 0.00 | 0.747 | 0.212 | −0.085 | −0.563 | 0.770 | 0.933 | 0.051 |
| Aug. GRU-D | 63.36 | 0.00 | 0.754 | 0.224 | −0.086 | −0.506 | 0.795 | 0.933 | 0.059 |
| Fixed fusion | 63.51 | 0.00 | 0.756 | 0.209 | −0.101 | −0.338 | 0.886 | 0.919 | 0.056 |
| Availability fusion | 63.42 | 0.00 | 0.751 | 0.220 | −0.083 | −0.453 | 0.822 | 0.934 | 0.058 |
| Aug. summary LR | 65.37 | 0.00 | 0.720 | 0.166 | −0.143 | −0.366 | 0.898 | 0.884 | 0.029 |
| Aug. summary XGB | 63.74 | 0.00 | 0.768 | 0.213 | −0.161 | −0.512 | 0.821 | 0.878 | 0.053 |
| Dual-clean | 63.83 | 0.00 | 0.747 | 0.214 | −0.087 | −0.562 | 0.771 | 0.932 | 0.052 |
| Sparse-only | 63.31 | 0.00 | 0.753 | 0.223 | −0.080 | −0.484 | 0.804 | 0.937 | 0.059 |
| Structured aug. | 63.33 | 0.00 | 0.758 | 0.223 | −0.075 | −0.480 | 0.804 | 0.941 | 0.059 |

**B. One-day delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 65.71 | −0.02 | 0.730 | 0.179 | −0.117 | −0.609 | 0.770 | 0.908 | 0.024 |
| Summary LR | 66.37 | 0.94 | 0.701 | 0.144 | 0.035 | −0.516 | 0.766 | 1.031 | 0.014 |
| Summary XGB | 66.88 | 3.69 | 0.726 | 0.174 | −0.240 | −0.846 | 0.691 | 0.823 | 0.006 |
| Plain GRU-D | 66.18 | 2.31 | 0.706 | 0.186 | −0.390 | −0.735 | 0.817 | 0.721 | 0.017 |
| Aug. GRU-D | 65.00 | 1.64 | 0.726 | 0.204 | −0.320 | −0.596 | 0.856 | 0.765 | 0.034 |
| Fixed fusion | 64.49 | 0.98 | 0.737 | 0.191 | −0.221 | −0.435 | 0.894 | 0.830 | 0.042 |
| Availability fusion | 64.83 | 1.41 | 0.737 | 0.191 | −0.141 | −0.514 | 0.821 | 0.890 | 0.037 |
| Aug. summary LR | 66.18 | 0.80 | 0.702 | 0.138 | −0.072 | −0.440 | 0.838 | 0.939 | 0.017 |
| Aug. summary XGB | 65.93 | 2.19 | 0.741 | 0.182 | −0.174 | −0.722 | 0.727 | 0.868 | 0.020 |
| Dual-clean | 66.20 | 2.37 | 0.706 | 0.189 | −0.401 | −0.735 | 0.822 | 0.715 | 0.016 |
| Sparse-only | 66.52 | 3.22 | 0.716 | 0.186 | −0.497 | −0.712 | 0.878 | 0.659 | 0.012 |
| Structured aug. | 64.84 | 1.51 | 0.723 | 0.187 | −0.284 | −0.541 | 0.869 | 0.787 | 0.037 |

**C. Two-day delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 67.56 | 1.84 | 0.661 | 0.139 | 0.203 | −0.830 | 0.595 | 1.185 | −0.004 |
| Summary LR | 69.90 | 4.47 | 0.602 | 0.106 | 1.147 | −2.008 | 0.094 | 2.602 | −0.039 |
| Summary XGB | 116.77 | 53.58 | 0.529 | 0.083 | −1.500 | −2.347 | 0.137 | 0.307 | −0.735 |
| Plain GRU-D | 75.45 | 11.59 | 0.606 | 0.109 | −0.876 | −1.400 | 0.667 | 0.470 | −0.121 |
| Aug. GRU-D | 67.33 | 3.97 | 0.661 | 0.140 | −0.430 | −0.639 | 0.894 | 0.687 | 0.000 |
| Fixed fusion | 66.43 | 2.91 | 0.665 | 0.141 | −0.161 | −0.579 | 0.812 | 0.870 | 0.013 |
| Availability fusion | 67.56 | 4.14 | 0.661 | 0.139 | 0.203 | −0.830 | 0.595 | 1.185 | −0.004 |
| Aug. summary LR | 69.81 | 4.44 | 0.600 | 0.106 | 0.869 | −2.062 | 0.087 | 2.049 | −0.037 |
| Aug. summary XGB | 94.27 | 30.52 | 0.554 | 0.101 | −1.186 | −2.191 | 0.210 | 0.379 | −0.401 |
| Dual-clean | 75.91 | 12.08 | 0.604 | 0.109 | −0.895 | −1.412 | 0.668 | 0.463 | −0.128 |
| Sparse-only | 74.07 | 10.77 | 0.637 | 0.128 | −0.878 | −1.041 | 0.895 | 0.469 | −0.101 |
| Structured aug. | 67.18 | 3.85 | 0.654 | 0.134 | −0.395 | −0.591 | 0.903 | 0.706 | 0.002 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

### S8c. Reporting delays in the hospital cohort

**A. No added delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.78 | 0.00 | 0.730 | 0.085 | −0.321 | −1.033 | 0.730 | 0.748 | 0.028 |
| Summary LR | 34.67 | 0.00 | 0.716 | 0.167 | −0.338 | −1.158 | 0.679 | 0.740 | 0.084 |
| Summary XGB | 39.37 | 0.00 | 0.730 | 0.085 | −0.459 | −1.528 | 0.566 | 0.675 | −0.040 |
| Plain GRU-D | 40.19 | 0.00 | 0.709 | 0.073 | −0.497 | −1.720 | 0.496 | 0.654 | −0.062 |
| Aug. GRU-D | 39.61 | 0.00 | 0.684 | 0.072 | −0.342 | −1.925 | 0.401 | 0.745 | −0.046 |
| Fixed fusion | 37.76 | 0.00 | 0.721 | 0.082 | −0.328 | −1.389 | 0.596 | 0.747 | 0.002 |
| Availability fusion | 37.48 | 0.00 | 0.740 | 0.083 | −0.370 | −1.205 | 0.674 | 0.718 | 0.010 |
| Aug. summary LR | 33.56 | 0.00 | 0.722 | 0.227 | −0.375 | −0.629 | 0.901 | 0.710 | 0.113 |
| Aug. summary XGB | 38.54 | 0.00 | 0.725 | 0.100 | −0.380 | −1.464 | 0.574 | 0.720 | −0.018 |
| Dual-clean | 40.19 | 0.00 | 0.708 | 0.073 | −0.497 | −1.725 | 0.495 | 0.653 | −0.062 |
| Sparse-only | 39.38 | 0.00 | 0.707 | 0.077 | −0.397 | −1.686 | 0.490 | 0.711 | −0.040 |
| Structured aug. | 39.05 | 0.00 | 0.695 | 0.074 | −0.300 | −1.795 | 0.441 | 0.771 | −0.032 |

**B. One-day delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.95 | 0.17 | 0.726 | 0.081 | −0.308 | −1.097 | 0.705 | 0.756 | 0.024 |
| Summary LR | 35.76 | 1.09 | 0.630 | 0.154 | −0.354 | −2.139 | 0.333 | 0.737 | 0.055 |
| Summary XGB | 39.37 | 0.00 | 0.689 | 0.076 | −0.531 | −1.682 | 0.524 | 0.630 | −0.040 |
| Plain GRU-D | 39.46 | −0.73 | 0.695 | 0.083 | −0.730 | −1.508 | 0.653 | 0.525 | −0.042 |
| Aug. GRU-D | 39.54 | −0.07 | 0.676 | 0.071 | −0.571 | −1.774 | 0.507 | 0.605 | −0.045 |
| Fixed fusion | 37.79 | 0.03 | 0.722 | 0.077 | −0.442 | −1.306 | 0.660 | 0.672 | 0.002 |
| Availability fusion | 37.26 | −0.22 | 0.734 | 0.081 | −0.347 | −1.150 | 0.694 | 0.731 | 0.016 |
| Aug. summary LR | 33.39 | −0.16 | 0.648 | 0.234 | −0.317 | −1.698 | 0.495 | 0.749 | 0.118 |
| Aug. summary XGB | 38.51 | −0.04 | 0.695 | 0.074 | −0.400 | −1.621 | 0.524 | 0.702 | −0.017 |
| Dual-clean | 39.48 | −0.71 | 0.692 | 0.084 | −0.737 | −1.518 | 0.651 | 0.521 | −0.043 |
| Sparse-only | 39.90 | 0.51 | 0.693 | 0.085 | −0.762 | −1.581 | 0.631 | 0.509 | −0.054 |
| Structured aug. | 38.63 | −0.41 | 0.697 | 0.078 | −0.522 | −1.553 | 0.585 | 0.628 | −0.021 |

**C. Two-day delay**

| Model | Brier | ΔBS | AUROC | AUPRC | CITL | Int. | Slope | O/E | BSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 36.17 | −0.61 | 0.774 | 0.094 | −0.094 | −0.533 | 0.849 | 0.917 | 0.044 |
| Summary LR | 35.03 | 0.36 | 0.598 | 0.155 | 0.880 | −2.888 | 0.057 | 2.193 | 0.075 |
| Summary XGB | 88.70 | 49.33 | 0.586 | 0.083 | −2.072 | −2.955 | 0.169 | 0.180 | −1.343 |
| Plain GRU-D | 45.70 | 5.51 | 0.664 | 0.115 | −1.377 | −1.320 | 1.034 | 0.290 | −0.207 |
| Aug. GRU-D | 38.10 | −1.50 | 0.697 | 0.110 | −0.889 | −0.734 | 1.072 | 0.444 | −0.007 |
| Fixed fusion | 36.29 | −1.47 | 0.772 | 0.105 | −0.555 | −0.279 | 1.112 | 0.598 | 0.041 |
| Availability fusion | 36.17 | −1.31 | 0.774 | 0.094 | −0.094 | −0.533 | 0.849 | 0.917 | 0.044 |
| Aug. summary LR | 34.94 | 1.38 | 0.603 | 0.156 | 0.596 | −2.906 | 0.056 | 1.695 | 0.077 |
| Aug. summary XGB | 67.03 | 28.49 | 0.609 | 0.086 | −1.743 | −2.908 | 0.170 | 0.225 | −0.771 |
| Dual-clean | 46.18 | 5.99 | 0.663 | 0.115 | −1.395 | −1.360 | 1.021 | 0.285 | −0.220 |
| Sparse-only | 44.85 | 5.47 | 0.676 | 0.103 | −1.355 | −1.011 | 1.203 | 0.295 | −0.185 |
| Structured aug. | 37.79 | −1.25 | 0.714 | 0.111 | −0.857 | −0.489 | 1.168 | 0.455 | 0.002 |

Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.

## S9

### S9a. Frozen alerts at a 10% source target in development

Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.

**A. Natural inputs**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 10.2 | 126.00 (106.50, 148.01) | 32.1 | 365.50 | 0.0 (0.0, 0.0) |
| Summary LR | 10.6 | 136.50 (115.50, 159.50) | 34.8 | 375.00 | 0.0 (0.0, 0.0) |
| Summary XGB | 10.6 | 157.00 (134.00, 180.50) | 40.1 | 350.50 | 0.0 (0.0, 0.0) |
| Plain GRU-D | 11.1 | 159.00 (135.50, 183.00) | 40.6 | 372.50 | 0.0 (0.0, 0.0) |
| Aug. GRU-D | 10.5 | 163.50 (140.00, 189.00) | 41.7 | 342.00 | 0.0 (0.0, 0.0) |
| Fixed fusion | 10.2 | 156.00 (133.00, 180.50) | 39.8 | 332.00 | 0.0 (0.0, 0.0) |
| Availability fusion | 10.3 | 155.50 (132.99, 180.50) | 39.7 | 337.50 | 0.0 (0.0, 0.0) |
| Aug. summary LR | 10.6 | 139.00 (118.49, 161.01) | 35.5 | 371.50 | 0.0 (0.0, 0.0) |
| Aug. summary XGB | 10.3 | 155.00 (132.50, 179.00) | 39.5 | 341.00 | 0.0 (0.0, 0.0) |

**B. 75% structured deletion, mean of 60 masks**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 10.2 | 126.00 (106.50, 148.01) | 32.1 | 365.50 | 0.0 (0.0, 0.0) |
| Summary LR | 8.5 | 92.88 (78.71, 108.09) | 23.7 | 315.16 | 8.0 (7.5, 8.5) |
| Summary XGB | 10.6 | 135.82 (116.67, 155.86) | 34.6 | 375.66 | 6.3 (5.8, 6.7) |
| Plain GRU-D | 24.6 | 235.12 (206.39, 264.67) | 60.0 | 948.72 | 15.1 (14.3, 15.8) |
| Aug. GRU-D | 14.5 | 183.55 (158.60, 210.09) | 46.8 | 514.26 | 6.5 (6.0, 7.0) |
| Fixed fusion | 12.7 | 169.83 (145.67, 195.32) | 43.3 | 438.81 | 4.0 (3.6, 4.4) |
| Availability fusion | 9.3 | 125.22 (105.76, 146.49) | 31.9 | 321.87 | 5.2 (4.7, 5.7) |
| Aug. summary LR | 9.5 | 106.22 (90.14, 124.18) | 27.1 | 350.60 | 6.9 (6.4, 7.4) |
| Aug. summary XGB | 10.1 | 134.12 (114.76, 155.08) | 34.2 | 349.85 | 5.8 (5.4, 6.2) |

**C. One-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 10.2 | 126.00 (106.50, 148.01) | 32.1 | 365.50 | 0.0 (0.0, 0.0) |
| Summary LR | 8.5 | 96.50 (79.50, 115.00) | 24.6 | 311.00 | 7.1 (6.5, 7.7) |
| Summary XGB | 11.4 | 147.50 (126.00, 172.00) | 37.6 | 398.00 | 6.7 (6.1, 7.3) |
| Plain GRU-D | 15.4 | 182.00 (157.00, 208.00) | 46.4 | 556.50 | 7.2 (6.6, 7.7) |
| Aug. GRU-D | 11.9 | 158.00 (135.50, 182.50) | 40.3 | 413.00 | 4.5 (4.1, 5.0) |
| Fixed fusion | 10.6 | 149.50 (127.00, 174.00) | 38.1 | 359.00 | 2.5 (2.2, 2.9) |
| Availability fusion | 9.2 | 131.00 (110.00, 153.50) | 33.4 | 313.00 | 4.6 (4.1, 5.1) |
| Aug. summary LR | 8.9 | 107.50 (89.00, 128.00) | 27.4 | 320.50 | 6.2 (5.7, 6.8) |
| Aug. summary XGB | 10.6 | 143.50 (122.50, 166.50) | 36.6 | 366.50 | 5.9 (5.4, 6.5) |

**D. Two-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 6.1 | 76.00 (60.00, 94.00) | 19.4 | 215.50 | 4.2 (3.7, 4.7) |
| Summary LR | 3.3 | 32.50 (23.00, 42.50) | 8.3 | 127.00 | 9.9 (9.2, 10.6) |
| Summary XGB | 45.9 | 235.50 (207.50, 264.51) | 60.1 | 1971.00 | 41.2 (39.9, 42.5) |
| Plain GRU-D | 49.0 | 262.50 (231.00, 294.00) | 67.0 | 2090.00 | 42.1 (41.0, 43.4) |
| Aug. GRU-D | 13.9 | 118.00 (99.00, 138.00) | 30.1 | 549.00 | 14.1 (13.3, 14.9) |
| Fixed fusion | 7.3 | 86.50 (69.00, 104.50) | 22.1 | 262.50 | 7.3 (6.7, 8.0) |
| Availability fusion | 4.9 | 64.00 (49.50, 81.00) | 16.3 | 173.00 | 8.7 (7.9, 9.4) |
| Aug. summary LR | 4.4 | 45.00 (33.00, 58.00) | 11.5 | 168.50 | 9.3 (8.6, 10.0) |
| Aug. summary XGB | 37.0 | 206.50 (180.50, 233.50) | 52.7 | 1572.00 | 33.5 (32.3, 34.6) |

### S9b. Frozen alerts at a 20% source target in development

Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.

**A. Natural inputs**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 20.2 | 221.50 (193.50, 250.01) | 56.5 | 747.50 | 0.0 (0.0, 0.0) |
| Summary LR | 21.7 | 217.50 (190.50, 247.00) | 55.5 | 824.50 | 0.0 (0.0, 0.0) |
| Summary XGB | 20.7 | 234.50 (205.00, 264.50) | 59.8 | 762.50 | 0.0 (0.0, 0.0) |
| Plain GRU-D | 20.2 | 237.00 (207.00, 267.50) | 60.5 | 732.50 | 0.0 (0.0, 0.0) |
| Aug. GRU-D | 20.4 | 243.50 (212.50, 275.00) | 62.1 | 734.50 | 0.0 (0.0, 0.0) |
| Fixed fusion | 20.8 | 247.50 (217.50, 280.50) | 63.1 | 752.50 | 0.0 (0.0, 0.0) |
| Availability fusion | 20.8 | 243.00 (213.00, 275.00) | 62.0 | 757.00 | 0.0 (0.0, 0.0) |
| Aug. summary LR | 21.3 | 212.00 (185.50, 241.51) | 54.1 | 813.50 | 0.0 (0.0, 0.0) |
| Aug. summary XGB | 20.6 | 233.50 (204.00, 264.00) | 59.6 | 755.50 | 0.0 (0.0, 0.0) |

**B. 75% structured deletion, mean of 60 masks**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 20.2 | 221.50 (193.50, 250.01) | 56.5 | 747.50 | 0.0 (0.0, 0.0) |
| Summary LR | 16.9 | 153.61 (134.34, 174.65) | 39.2 | 656.23 | 13.4 (12.8, 14.0) |
| Summary XGB | 20.7 | 222.18 (195.81, 250.17) | 56.7 | 773.55 | 9.9 (9.4, 10.4) |
| Plain GRU-D | 36.5 | 292.69 (261.21, 324.76) | 74.7 | 1461.08 | 18.4 (17.6, 19.3) |
| Aug. GRU-D | 24.1 | 247.68 (218.38, 278.80) | 63.2 | 911.96 | 8.7 (8.1, 9.3) |
| Fixed fusion | 23.0 | 246.62 (216.99, 277.82) | 62.9 | 857.52 | 5.1 (4.7, 5.6) |
| Availability fusion | 21.0 | 234.13 (205.38, 263.95) | 59.7 | 772.52 | 7.9 (7.3, 8.5) |
| Aug. summary LR | 18.9 | 177.87 (155.04, 202.08) | 45.4 | 729.95 | 10.8 (10.2, 11.4) |
| Aug. summary XGB | 20.4 | 219.96 (193.96, 247.62) | 56.1 | 758.47 | 9.0 (8.5, 9.6) |

**C. One-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 20.1 | 220.00 (192.00, 248.50) | 56.1 | 747.00 | 0.1 (0.0, 0.2) |
| Summary LR | 17.3 | 164.00 (141.50, 189.00) | 41.8 | 669.50 | 12.4 (11.6, 13.1) |
| Summary XGB | 20.8 | 222.00 (194.50, 252.51) | 56.6 | 779.00 | 10.2 (9.5, 10.9) |
| Plain GRU-D | 32.3 | 266.00 (234.49, 299.00) | 67.9 | 1287.50 | 15.0 (14.2, 15.8) |
| Aug. GRU-D | 26.7 | 260.50 (229.50, 292.52) | 66.5 | 1023.00 | 9.8 (9.1, 10.5) |
| Fixed fusion | 23.6 | 250.00 (219.50, 282.00) | 63.8 | 883.50 | 5.0 (4.5, 5.5) |
| Availability fusion | 21.4 | 238.00 (209.50, 270.00) | 60.7 | 791.50 | 7.6 (7.0, 8.2) |
| Aug. summary LR | 18.4 | 178.50 (154.49, 205.00) | 45.5 | 704.50 | 10.0 (9.3, 10.7) |
| Aug. summary XGB | 20.8 | 224.50 (196.50, 256.50) | 57.3 | 776.50 | 9.5 (8.8, 10.2) |

**D. Two-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 11.9 | 137.50 (115.99, 161.00) | 35.1 | 433.50 | 8.4 (7.7, 9.2) |
| Summary LR | 6.7 | 61.50 (48.99, 75.50) | 15.7 | 260.00 | 18.9 (18.0, 19.8) |
| Summary XGB | 62.8 | 304.00 (270.50, 338.50) | 77.6 | 2715.00 | 49.6 (48.2, 50.9) |
| Plain GRU-D | 74.0 | 350.50 (314.99, 386.01) | 89.4 | 3206.50 | 55.7 (54.5, 57.0) |
| Aug. GRU-D | 48.6 | 281.50 (251.49, 313.50) | 71.8 | 2052.00 | 35.7 (34.6, 36.8) |
| Fixed fusion | 22.6 | 187.50 (162.50, 214.00) | 47.8 | 900.00 | 16.7 (15.9, 17.6) |
| Availability fusion | 11.9 | 137.50 (115.50, 160.00) | 35.1 | 432.50 | 15.5 (14.6, 16.4) |
| Aug. summary LR | 8.9 | 82.50 (66.00, 99.50) | 21.0 | 345.50 | 16.8 (15.9, 17.8) |
| Aug. summary XGB | 62.5 | 308.00 (274.99, 342.50) | 78.6 | 2696.00 | 48.6 (47.3, 50.0) |

### S9c. Frozen alerts at a 10% source target in MIMIC-IV testing

Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.

**A. Natural inputs**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 9.4 | 24.00 (15.00, 33.02) | 27.0 | 91.00 | 0.0 (0.0, 0.0) |
| Summary LR | 10.3 | 20.00 (12.00, 29.00) | 22.5 | 106.00 | 0.0 (0.0, 0.0) |
| Summary XGB | 10.8 | 28.00 (18.00, 39.00) | 31.5 | 105.00 | 0.0 (0.0, 0.0) |
| Plain GRU-D | 8.9 | 24.00 (15.00, 34.00) | 27.0 | 85.00 | 0.0 (0.0, 0.0) |
| Aug. GRU-D | 9.0 | 27.00 (17.00, 37.00) | 30.3 | 84.00 | 0.0 (0.0, 0.0) |
| Fixed fusion | 9.2 | 28.00 (18.00, 38.00) | 31.5 | 85.00 | 0.0 (0.0, 0.0) |
| Availability fusion | 9.5 | 27.00 (17.00, 37.00) | 30.3 | 90.00 | 0.0 (0.0, 0.0) |
| Aug. summary LR | 10.3 | 20.00 (12.00, 29.00) | 22.5 | 107.00 | 0.0 (0.0, 0.0) |
| Aug. summary XGB | 10.8 | 27.00 (17.00, 38.00) | 30.3 | 106.00 | 0.0 (0.0, 0.0) |

**B. 75% structured deletion, mean of 60 masks**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 9.4 | 24.00 (15.00, 33.02) | 27.0 | 91.00 | 0.0 (0.0, 0.0) |
| Summary LR | 7.4 | 9.15 (5.63, 13.45) | 10.3 | 81.50 | 7.5 (6.4, 8.7) |
| Summary XGB | 12.4 | 30.57 (21.50, 40.72) | 34.3 | 121.18 | 7.3 (6.1, 8.4) |
| Plain GRU-D | 18.5 | 35.55 (25.08, 46.27) | 39.9 | 191.30 | 11.9 (10.3, 13.5) |
| Aug. GRU-D | 12.3 | 30.98 (21.57, 41.02) | 34.8 | 120.35 | 6.5 (5.4, 7.6) |
| Fixed fusion | 10.9 | 27.87 (18.62, 37.77) | 31.3 | 106.25 | 3.4 (2.6, 4.2) |
| Availability fusion | 8.7 | 22.10 (13.92, 30.83) | 24.8 | 84.48 | 5.1 (4.0, 6.2) |
| Aug. summary LR | 9.8 | 13.22 (8.47, 18.88) | 14.9 | 106.67 | 7.8 (6.6, 9.0) |
| Aug. summary XGB | 11.4 | 29.27 (20.65, 39.57) | 32.9 | 110.80 | 7.2 (6.1, 8.4) |

**C. One-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 9.4 | 24.00 (15.00, 33.02) | 27.0 | 91.00 | 0.0 (0.0, 0.0) |
| Summary LR | 7.4 | 11.00 (5.00, 18.00) | 12.4 | 80.00 | 5.9 (4.7, 7.3) |
| Summary XGB | 12.1 | 24.00 (15.00, 34.00) | 27.0 | 124.00 | 7.4 (5.9, 8.9) |
| Plain GRU-D | 10.6 | 26.00 (17.00, 36.00) | 29.2 | 104.00 | 4.8 (3.6, 6.0) |
| Aug. GRU-D | 10.3 | 26.00 (17.00, 36.00) | 29.2 | 101.00 | 4.2 (3.2, 5.4) |
| Fixed fusion | 9.7 | 25.00 (16.00, 35.00) | 28.1 | 94.00 | 2.4 (1.6, 3.3) |
| Availability fusion | 8.8 | 22.00 (13.00, 31.00) | 24.7 | 86.00 | 5.3 (4.1, 6.6) |
| Aug. summary LR | 9.3 | 13.00 (7.00, 21.00) | 14.6 | 101.00 | 7.2 (5.8, 8.7) |
| Aug. summary XGB | 11.9 | 27.00 (18.00, 38.00) | 30.3 | 119.00 | 7.7 (6.4, 9.2) |

**D. Two-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 6.1 | 16.00 (9.00, 24.00) | 18.0 | 59.00 | 3.3 (2.4, 4.3) |
| Summary LR | 2.3 | 3.00 (0.00, 7.00) | 3.4 | 25.00 | 9.0 (7.4, 10.6) |
| Summary XGB | 57.2 | 53.00 (40.00, 67.02) | 59.6 | 650.00 | 51.0 (48.0, 53.7) |
| Plain GRU-D | 23.0 | 27.00 (17.00, 38.00) | 30.3 | 256.00 | 20.8 (18.6, 23.1) |
| Aug. GRU-D | 6.6 | 14.00 (7.00, 22.00) | 15.7 | 67.00 | 7.2 (5.8, 8.7) |
| Fixed fusion | 6.2 | 15.00 (8.00, 23.00) | 16.9 | 61.00 | 5.5 (4.2, 6.8) |
| Availability fusion | 5.2 | 12.00 (6.00, 19.00) | 13.5 | 52.00 | 8.1 (6.6, 9.6) |
| Aug. summary LR | 4.5 | 6.00 (2.00, 11.00) | 6.7 | 49.00 | 9.8 (8.1, 11.5) |
| Aug. summary XGB | 55.0 | 52.00 (39.00, 67.00) | 58.4 | 624.00 | 48.9 (46.0, 51.6) |

### S9d. Frozen alerts at a 20% source target in MIMIC-IV testing

Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.

**A. Natural inputs**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 19.5 | 40.00 (28.00, 52.00) | 44.9 | 199.00 | 0.0 (0.0, 0.0) |
| Summary LR | 21.7 | 39.00 (28.00, 51.00) | 43.8 | 227.00 | 0.0 (0.0, 0.0) |
| Summary XGB | 21.0 | 49.00 (37.00, 63.00) | 55.1 | 209.00 | 0.0 (0.0, 0.0) |
| Plain GRU-D | 19.4 | 43.00 (31.00, 55.02) | 48.3 | 195.00 | 0.0 (0.0, 0.0) |
| Aug. GRU-D | 20.4 | 44.00 (32.00, 57.00) | 49.4 | 206.00 | 0.0 (0.0, 0.0) |
| Fixed fusion | 19.1 | 40.00 (28.00, 52.00) | 44.9 | 194.00 | 0.0 (0.0, 0.0) |
| Availability fusion | 19.9 | 45.00 (33.00, 58.00) | 50.6 | 199.00 | 0.0 (0.0, 0.0) |
| Aug. summary LR | 21.4 | 36.00 (25.00, 48.00) | 40.4 | 227.00 | 0.0 (0.0, 0.0) |
| Aug. summary XGB | 21.4 | 52.00 (39.00, 66.00) | 58.4 | 211.00 | 0.0 (0.0, 0.0) |

**B. 75% structured deletion, mean of 60 masks**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 19.5 | 40.00 (28.00, 52.00) | 44.9 | 199.00 | 0.0 (0.0, 0.0) |
| Summary LR | 15.4 | 21.63 (15.35, 28.70) | 24.3 | 167.52 | 12.7 (11.4, 14.2) |
| Summary XGB | 23.0 | 44.32 (33.25, 56.25) | 49.8 | 237.60 | 11.9 (10.4, 13.3) |
| Plain GRU-D | 29.3 | 48.90 (36.78, 61.87) | 54.9 | 311.52 | 13.6 (12.1, 15.1) |
| Aug. GRU-D | 21.6 | 44.17 (33.07, 56.43) | 49.6 | 220.63 | 8.6 (7.3, 9.9) |
| Fixed fusion | 21.0 | 43.78 (32.42, 56.28) | 49.2 | 213.55 | 5.5 (4.5, 6.6) |
| Availability fusion | 19.3 | 41.77 (30.57, 53.68) | 46.9 | 195.10 | 8.0 (6.7, 9.4) |
| Aug. summary LR | 20.2 | 29.77 (21.05, 39.48) | 33.4 | 217.90 | 11.7 (10.3, 13.1) |
| Aug. summary XGB | 21.1 | 42.73 (32.02, 54.25) | 48.0 | 216.67 | 10.5 (9.1, 11.8) |

**C. One-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 19.4 | 40.00 (28.00, 52.00) | 44.9 | 198.00 | 0.1 (0.0, 0.2) |
| Summary LR | 16.7 | 30.00 (20.00, 41.00) | 33.7 | 175.00 | 13.3 (11.4, 15.1) |
| Summary XGB | 22.6 | 41.00 (29.98, 53.00) | 46.1 | 236.00 | 13.4 (11.5, 15.3) |
| Plain GRU-D | 26.9 | 46.00 (34.00, 59.00) | 51.7 | 284.00 | 10.6 (8.9, 12.3) |
| Aug. GRU-D | 25.2 | 47.00 (35.00, 60.00) | 52.8 | 262.00 | 8.7 (7.2, 10.2) |
| Fixed fusion | 21.8 | 42.00 (30.00, 55.00) | 47.2 | 226.00 | 5.5 (4.3, 6.8) |
| Availability fusion | 19.5 | 40.00 (28.00, 52.00) | 44.9 | 200.00 | 8.0 (6.5, 9.6) |
| Aug. summary LR | 20.8 | 34.00 (23.98, 46.00) | 38.2 | 222.00 | 11.8 (10.0, 13.5) |
| Aug. summary XGB | 21.3 | 41.00 (30.00, 54.00) | 46.1 | 221.00 | 11.2 (9.4, 12.9) |

**D. Two-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 12.2 | 25.00 (16.00, 35.00) | 28.1 | 125.00 | 7.6 (6.0, 9.2) |
| Summary LR | 5.1 | 7.00 (2.00, 13.00) | 7.9 | 56.00 | 18.5 (16.4, 20.7) |
| Summary XGB | 64.8 | 63.00 (48.00, 79.00) | 70.8 | 733.00 | 51.1 (48.2, 53.9) |
| Plain GRU-D | 67.1 | 73.00 (58.00, 90.00) | 82.0 | 751.00 | 50.7 (47.9, 53.4) |
| Aug. GRU-D | 24.8 | 41.00 (30.00, 54.00) | 46.1 | 263.00 | 19.9 (17.8, 22.1) |
| Fixed fusion | 16.0 | 33.00 (23.00, 44.00) | 37.1 | 163.00 | 12.7 (10.9, 14.5) |
| Availability fusion | 11.9 | 25.00 (16.00, 35.00) | 28.1 | 121.00 | 14.3 (12.5, 16.3) |
| Aug. summary LR | 8.7 | 17.00 (10.00, 25.00) | 19.1 | 90.00 | 18.9 (16.8, 21.1) |
| Aug. summary XGB | 62.7 | 62.00 (48.00, 78.00) | 69.7 | 708.00 | 48.9 (46.1, 51.6) |

### S9e. Frozen alerts at a 10% source target in the hospital cohort

Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.

**A. Natural inputs**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 4.3 | 1.00 (0.00, 3.00) | 8.3 | 13.00 | 0.0 (0.0, 0.0) |
| Summary LR | 5.6 | 3.00 (0.00, 6.00) | 25.0 | 15.00 | 0.0 (0.0, 0.0) |
| Summary XGB | 4.3 | 1.00 (0.00, 3.00) | 8.3 | 13.00 | 0.0 (0.0, 0.0) |
| Plain GRU-D | 5.6 | 1.00 (0.00, 3.00) | 8.3 | 17.00 | 0.0 (0.0, 0.0) |
| Aug. GRU-D | 5.6 | 1.00 (0.00, 3.00) | 8.3 | 17.00 | 0.0 (0.0, 0.0) |
| Fixed fusion | 5.0 | 1.00 (0.00, 3.00) | 8.3 | 15.00 | 0.0 (0.0, 0.0) |
| Availability fusion | 4.0 | 1.00 (0.00, 3.00) | 8.3 | 12.00 | 0.0 (0.0, 0.0) |
| Aug. summary LR | 3.7 | 3.00 (0.00, 6.00) | 25.0 | 9.00 | 0.0 (0.0, 0.0) |
| Aug. summary XGB | 5.3 | 1.00 (0.00, 3.00) | 8.3 | 16.00 | 0.0 (0.0, 0.0) |

**B. 75% structured deletion, mean of 60 masks**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 4.3 | 1.00 (0.00, 3.00) | 8.3 | 13.00 | 0.0 (0.0, 0.0) |
| Summary LR | 3.3 | 2.32 (0.00, 5.32) | 19.3 | 8.20 | 4.7 (2.8, 6.7) |
| Summary XGB | 5.1 | 0.87 (0.00, 1.95) | 7.2 | 15.48 | 3.5 (2.0, 5.2) |
| Plain GRU-D | 8.1 | 2.47 (0.00, 5.47) | 20.6 | 23.77 | 3.0 (1.5, 4.6) |
| Aug. GRU-D | 5.6 | 1.00 (0.00, 3.00) | 8.3 | 17.03 | 2.6 (1.3, 4.0) |
| Fixed fusion | 5.2 | 1.00 (0.00, 3.00) | 8.3 | 15.67 | 1.5 (0.5, 2.7) |
| Availability fusion | 3.3 | 1.00 (0.00, 3.00) | 8.3 | 9.47 | 1.4 (0.4, 2.6) |
| Aug. summary LR | 4.6 | 2.83 (0.00, 6.00) | 23.6 | 12.07 | 2.3 (1.1, 3.8) |
| Aug. summary XGB | 5.0 | 0.55 (0.00, 1.38) | 4.6 | 15.42 | 3.1 (1.7, 4.7) |

**C. One-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 4.0 | 1.00 (0.00, 3.00) | 8.3 | 12.00 | 0.3 (0.0, 0.9) |
| Summary LR | 6.2 | 2.00 (0.00, 5.00) | 16.7 | 18.00 | 3.1 (1.2, 5.0) |
| Summary XGB | 6.8 | 2.00 (0.00, 5.00) | 16.7 | 20.00 | 5.6 (3.1, 8.1) |
| Plain GRU-D | 6.5 | 2.00 (0.00, 5.00) | 16.7 | 19.00 | 2.8 (1.2, 4.7) |
| Aug. GRU-D | 5.0 | 1.00 (0.00, 3.00) | 8.3 | 15.00 | 2.5 (0.9, 4.3) |
| Fixed fusion | 4.3 | 1.00 (0.00, 3.00) | 8.3 | 13.00 | 2.5 (0.9, 4.3) |
| Availability fusion | 3.4 | 1.00 (0.00, 3.00) | 8.3 | 10.00 | 1.2 (0.3, 2.5) |
| Aug. summary LR | 3.1 | 2.00 (0.00, 5.00) | 16.7 | 8.00 | 2.5 (0.9, 4.3) |
| Aug. summary XGB | 6.2 | 1.00 (0.00, 3.00) | 8.3 | 19.00 | 4.7 (2.5, 7.1) |

**D. Two-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 1.9 | 0.00 (0.00, 0.00) | 0.0 | 6.00 | 2.5 (0.9, 4.3) |
| Summary LR | 0.6 | 1.00 (0.00, 3.00) | 8.3 | 1.00 | 5.6 (3.1, 8.1) |
| Summary XGB | 52.2 | 7.00 (2.00, 12.00) | 58.3 | 161.00 | 49.7 (44.1, 55.0) |
| Plain GRU-D | 13.0 | 5.00 (1.00, 9.00) | 41.7 | 37.00 | 11.8 (8.4, 15.5) |
| Aug. GRU-D | 2.5 | 1.00 (0.00, 3.00) | 8.3 | 7.00 | 3.7 (1.9, 5.9) |
| Fixed fusion | 2.5 | 1.00 (0.00, 3.00) | 8.3 | 7.00 | 2.5 (0.9, 4.3) |
| Availability fusion | 1.2 | 0.00 (0.00, 0.00) | 0.0 | 4.00 | 2.8 (1.2, 4.7) |
| Aug. summary LR | 1.6 | 1.00 (0.00, 3.00) | 8.3 | 4.00 | 3.4 (1.6, 5.6) |
| Aug. summary XGB | 51.2 | 6.00 (2.00, 11.00) | 50.0 | 159.00 | 49.1 (43.5, 54.4) |

### S9f. Frozen alerts at a 20% source target in the hospital cohort

Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.

**A. Natural inputs**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 9.3 | 2.00 (0.00, 5.00) | 16.7 | 28.00 | 0.0 (0.0, 0.0) |
| Summary LR | 12.1 | 5.00 (1.00, 10.00) | 41.7 | 34.00 | 0.0 (0.0, 0.0) |
| Summary XGB | 9.9 | 2.00 (0.00, 5.00) | 16.7 | 30.00 | 0.0 (0.0, 0.0) |
| Plain GRU-D | 14.3 | 4.00 (1.00, 8.00) | 33.3 | 42.00 | 0.0 (0.0, 0.0) |
| Aug. GRU-D | 11.2 | 2.00 (0.00, 5.00) | 16.7 | 34.00 | 0.0 (0.0, 0.0) |
| Fixed fusion | 10.9 | 2.00 (0.00, 5.00) | 16.7 | 33.00 | 0.0 (0.0, 0.0) |
| Availability fusion | 10.2 | 2.00 (0.00, 5.00) | 16.7 | 31.00 | 0.0 (0.0, 0.0) |
| Aug. summary LR | 10.2 | 5.00 (1.00, 10.00) | 41.7 | 28.00 | 0.0 (0.0, 0.0) |
| Aug. summary XGB | 10.2 | 3.00 (0.00, 7.00) | 25.0 | 30.00 | 0.0 (0.0, 0.0) |

**B. 75% structured deletion, mean of 60 masks**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 9.3 | 2.00 (0.00, 5.00) | 16.7 | 28.00 | 0.0 (0.0, 0.0) |
| Summary LR | 7.5 | 3.42 (0.58, 7.00) | 28.5 | 20.88 | 7.4 (5.2, 9.9) |
| Summary XGB | 11.4 | 3.32 (0.63, 6.74) | 27.6 | 33.28 | 3.8 (2.2, 5.6) |
| Plain GRU-D | 15.4 | 3.37 (0.37, 7.00) | 28.1 | 46.27 | 3.3 (1.8, 5.1) |
| Aug. GRU-D | 11.5 | 2.72 (0.00, 6.00) | 22.6 | 34.40 | 2.3 (1.0, 3.7) |
| Fixed fusion | 10.8 | 2.00 (0.00, 5.00) | 16.7 | 32.90 | 1.1 (0.3, 2.1) |
| Availability fusion | 9.7 | 2.00 (0.00, 5.00) | 16.7 | 29.15 | 2.1 (0.9, 3.5) |
| Aug. summary LR | 9.2 | 4.38 (1.00, 8.38) | 36.5 | 25.10 | 5.1 (3.2, 7.2) |
| Aug. summary XGB | 10.9 | 2.83 (0.00, 6.50) | 23.6 | 32.12 | 3.8 (2.2, 5.5) |

**C. One-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 8.7 | 1.00 (0.00, 3.00) | 8.3 | 27.00 | 0.6 (0.0, 1.6) |
| Summary LR | 11.2 | 3.00 (0.00, 7.00) | 25.0 | 33.00 | 4.0 (1.9, 6.5) |
| Summary XGB | 13.4 | 3.00 (0.00, 6.00) | 25.0 | 40.00 | 5.9 (3.4, 8.7) |
| Plain GRU-D | 14.6 | 3.00 (0.00, 6.00) | 25.0 | 44.00 | 4.7 (2.5, 6.8) |
| Aug. GRU-D | 12.4 | 3.00 (0.00, 6.00) | 25.0 | 37.00 | 3.7 (1.9, 5.9) |
| Fixed fusion | 10.9 | 1.00 (0.00, 3.00) | 8.3 | 34.00 | 1.2 (0.3, 2.8) |
| Availability fusion | 9.3 | 1.00 (0.00, 3.00) | 8.3 | 29.00 | 2.8 (1.2, 4.7) |
| Aug. summary LR | 8.7 | 4.00 (1.00, 8.00) | 33.3 | 24.00 | 4.0 (2.2, 6.2) |
| Aug. summary XGB | 12.4 | 3.00 (0.00, 7.00) | 25.0 | 37.00 | 5.9 (3.4, 8.4) |

**D. Two-day reporting delay**

| Model | Alert % | Deaths (95% CI) | Sens. % | False | Flips % (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 5.3 | 1.00 (0.00, 3.00) | 8.3 | 16.00 | 4.0 (1.9, 6.2) |
| Summary LR | 2.2 | 1.00 (0.00, 3.00) | 8.3 | 6.00 | 11.2 (7.8, 14.6) |
| Summary XGB | 54.7 | 7.00 (2.00, 12.00) | 58.3 | 169.00 | 47.2 (41.6, 52.2) |
| Plain GRU-D | 55.3 | 8.00 (3.00, 14.00) | 66.7 | 170.00 | 41.6 (36.0, 46.9) |
| Aug. GRU-D | 12.1 | 2.00 (0.00, 5.00) | 16.7 | 37.00 | 9.0 (5.9, 12.4) |
| Fixed fusion | 7.5 | 1.00 (0.00, 3.00) | 8.3 | 23.00 | 7.1 (4.3, 10.2) |
| Availability fusion | 5.3 | 1.00 (0.00, 3.00) | 8.3 | 16.00 | 6.2 (3.7, 9.0) |
| Aug. summary LR | 3.1 | 1.00 (0.00, 3.00) | 8.3 | 9.00 | 9.6 (6.5, 13.0) |
| Aug. summary XGB | 54.7 | 6.00 (2.00, 11.00) | 50.0 | 170.00 | 46.9 (41.3, 52.2) |

In S9e, the first-value spline and availability fusion flagged zero deaths at a two-day delay. Resampling patients with fixed risks and cutoffs cannot generate a flagged death in this setting. A 0–0 count interval does not imply zero population sensitivity.

### S9g. Source thresholds and operational definitions

**A. Source alert target of 10%**

| Model | R1 F1 | R1 F2 | R1 F3 | R2 F1 | R2 F2 | R2 F3 | Final |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 0.17553 | 0.16424 | 0.15391 | 0.18009 | 0.15943 | 0.16979 | 0.18042 |
| Summary LR | 0.15487 | 0.16992 | 0.16010 | 0.12342 | 0.13918 | 0.15067 | 0.15984 |
| Summary XGB | 0.20940 | 0.22290 | 0.19128 | 0.20929 | 0.17641 | 0.20616 | 0.20283 |
| Plain GRU-D | 0.18419 | 0.13912 | 0.20089 | 0.19694 | 0.16061 | 0.17453 | 0.20386 |
| Aug. GRU-D | 0.20698 | 0.17922 | 0.20169 | 0.18979 | 0.17158 | 0.19847 | 0.20665 |
| Fixed fusion | 0.18527 | 0.16922 | 0.18376 | 0.18766 | 0.16905 | 0.18194 | 0.19458 |
| Availability fusion | 0.20249 | 0.16874 | 0.19569 | 0.18914 | 0.17158 | 0.18967 | 0.19906 |
| Aug. summary LR | 0.16073 | 0.16154 | 0.15794 | 0.12207 | 0.13694 | 0.15533 | 0.15279 |
| Aug. summary XGB | 0.22468 | 0.22173 | 0.19835 | 0.20485 | 0.17596 | 0.21441 | 0.20333 |

**B. Source alert target of 20%**

| Model | R1 F1 | R1 F2 | R1 F3 | R2 F1 | R2 F2 | R2 F3 | Final |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First-value spline | 0.10960 | 0.11366 | 0.10904 | 0.10488 | 0.11317 | 0.11523 | 0.11211 |
| Summary LR | 0.11038 | 0.11250 | 0.11184 | 0.09970 | 0.10492 | 0.11230 | 0.10839 |
| Summary XGB | 0.12324 | 0.11981 | 0.11894 | 0.11575 | 0.11233 | 0.11946 | 0.11580 |
| Plain GRU-D | 0.10222 | 0.09122 | 0.12897 | 0.10702 | 0.10894 | 0.12258 | 0.12108 |
| Aug. GRU-D | 0.12183 | 0.10847 | 0.13492 | 0.10689 | 0.11446 | 0.11796 | 0.12039 |
| Fixed fusion | 0.11895 | 0.11157 | 0.11773 | 0.10662 | 0.10990 | 0.11397 | 0.11608 |
| Availability fusion | 0.11274 | 0.10347 | 0.12314 | 0.10717 | 0.10549 | 0.11397 | 0.11481 |
| Aug. summary LR | 0.11102 | 0.11307 | 0.10985 | 0.09997 | 0.10329 | 0.11322 | 0.10748 |
| Aug. summary XGB | 0.12257 | 0.12077 | 0.11201 | 0.11625 | 0.11964 | 0.11514 | 0.11719 |

Thresholds were fitted on the source calibration holdout. Use unrounded probabilities in the CSV file.

## S10

### S10a. Equal alert budgets in development

A and B show deaths flagged at each budget. C reports sensitivity differences in percentage points.

**A. Natural inputs**

| Nominal budget | 5% | 10% | 15% | 20% | 25% | 30% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alerts per model | 240 | 481 | 721 | 961 | 1201 | 1442 |
| First-value spline | 70.50 | 125.00 | 180.50 | 220.50 | 246.00 | 274.00 |
| Summary LR | 74.50 | 130.00 | 169.50 | 203.00 | 235.00 | 259.00 |
| Summary XGB | 93.00 | 148.50 | 197.50 | 229.50 | 260.00 | 280.00 |
| Plain GRU-D | 101.00 | 147.50 | 191.00 | 230.00 | 261.50 | 281.00 |
| Aug. GRU-D | 99.00 | 156.50 | 199.00 | 236.00 | 263.50 | 287.50 |
| Fixed fusion | 90.00 | 152.50 | 203.00 | 242.00 | 266.00 | 290.50 |
| Availability fusion | 88.00 | 152.50 | 198.50 | 238.00 | 263.00 | 284.50 |
| Aug. summary LR | 77.50 | 129.50 | 172.50 | 203.00 | 232.50 | 258.50 |
| Aug. summary XGB | 93.00 | 150.00 | 198.00 | 231.00 | 251.50 | 276.00 |

**B. Structured deletion at 75%, averaged over 60 masks**

| Nominal budget | 5% | 10% | 15% | 20% | 25% | 30% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alerts per model | 240 | 481 | 721 | 961 | 1201 | 1442 |
| First-value spline | 70.50 | 125.00 | 180.50 | 220.50 | 246.00 | 274.00 |
| Summary LR | 60.68 | 105.39 | 142.58 | 170.52 | 194.29 | 217.29 |
| Summary XGB | 73.80 | 129.80 | 177.19 | 217.02 | 248.03 | 270.77 |
| Plain GRU-D | 73.21 | 128.89 | 175.17 | 209.02 | 239.43 | 266.72 |
| Aug. GRU-D | 79.98 | 140.80 | 187.41 | 222.90 | 250.72 | 274.41 |
| Fixed fusion | 76.82 | 140.67 | 190.13 | 227.68 | 255.24 | 279.92 |
| Availability fusion | 75.77 | 132.52 | 185.04 | 227.03 | 253.17 | 277.23 |
| Aug. summary LR | 61.52 | 110.67 | 149.21 | 185.52 | 216.01 | 240.81 |
| Aug. summary XGB | 76.24 | 131.98 | 180.72 | 216.78 | 247.25 | 269.03 |

**C. Paired sensitivity differences at the 20% budget**

| Contrast | Natural (95% CI) | Stress (95% CI) |
| --- | ---: | ---: |
| Aug. summary LR − aug. GRU-D | −8.42 (−12.40, −4.90) | −9.54 (−12.66, −6.69) |
| Aug. summary XGB − aug. GRU-D | −1.28 (−4.17, 1.14) | −1.56 (−3.91, 0.81) |
| Availability − fixed fusion | −1.02 (−2.59, 0.41) | −0.17 (−1.63, 1.16) |

### S10b. Equal alert budgets in MIMIC-IV testing

A and B show deaths flagged at each budget. C reports sensitivity differences in percentage points.

**A. Natural inputs**

| Nominal budget | 5% | 10% | 15% | 20% | 25% | 30% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alerts per model | 61 | 123 | 184 | 246 | 307 | 368 |
| First-value spline | 14.00 | 27.00 | 36.00 | 40.00 | 46.00 | 51.00 |
| Summary LR | 10.00 | 20.00 | 28.00 | 36.00 | 44.00 | 48.00 |
| Summary XGB | 16.00 | 27.00 | 38.00 | 49.00 | 57.00 | 61.00 |
| Plain GRU-D | 20.00 | 27.00 | 34.00 | 43.00 | 49.00 | 55.00 |
| Aug. GRU-D | 17.00 | 29.00 | 38.00 | 43.00 | 51.00 | 57.00 |
| Fixed fusion | 16.00 | 31.00 | 35.00 | 43.00 | 50.00 | 56.00 |
| Availability fusion | 16.00 | 29.00 | 37.00 | 45.00 | 52.00 | 57.00 |
| Aug. summary LR | 10.00 | 20.00 | 28.00 | 36.00 | 42.00 | 47.00 |
| Aug. summary XGB | 17.00 | 25.00 | 37.00 | 50.00 | 57.00 | 61.00 |

**B. Structured deletion at 75%, averaged over 60 masks**

| Nominal budget | 5% | 10% | 15% | 20% | 25% | 30% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alerts per model | 61 | 123 | 184 | 246 | 307 | 368 |
| First-value spline | 14.00 | 27.00 | 36.00 | 40.00 | 46.00 | 51.00 |
| Summary LR | 5.82 | 13.00 | 20.92 | 29.17 | 37.32 | 45.00 |
| Summary XGB | 13.55 | 27.27 | 33.82 | 40.40 | 46.82 | 53.33 |
| Plain GRU-D | 12.07 | 24.43 | 31.77 | 37.68 | 42.87 | 49.22 |
| Aug. GRU-D | 13.68 | 25.42 | 36.38 | 43.05 | 48.18 | 53.32 |
| Fixed fusion | 14.97 | 25.87 | 35.35 | 42.98 | 48.53 | 52.45 |
| Availability fusion | 15.32 | 26.02 | 35.32 | 41.90 | 46.90 | 52.88 |
| Aug. summary LR | 5.23 | 13.32 | 21.78 | 29.30 | 38.22 | 44.88 |
| Aug. summary XGB | 13.65 | 26.25 | 35.10 | 41.93 | 48.48 | 54.00 |

**C. Paired sensitivity differences at the 20% budget**

| Contrast | Natural (95% CI) | Stress (95% CI) |
| --- | ---: | ---: |
| Aug. summary LR − aug. GRU-D | −7.87 (−19.75, 1.25) | −15.45 (−23.82, −6.41) |
| Aug. summary XGB − aug. GRU-D | 7.87 (−5.26, 14.63) | −1.25 (−7.43, 3.95) |
| Availability − fixed fusion | 2.25 (−2.60, 8.64) | −1.22 (−4.77, 2.80) |

### S10c. Equal alert budgets in the hospital cohort

A and B show deaths flagged at each budget. C reports sensitivity differences in percentage points.

**A. Natural inputs**

| Nominal budget | 5% | 10% | 15% | 20% | 25% | 30% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alerts per model | 16 | 32 | 48 | 64 | 81 | 97 |
| First-value spline | 2.00 | 2.00 | 2.00 | 5.00 | 7.00 | 7.00 |
| Summary LR | 3.00 | 5.00 | 5.00 | 5.00 | 6.00 | 6.00 |
| Summary XGB | 1.00 | 2.00 | 3.00 | 4.00 | 7.00 | 8.00 |
| Plain GRU-D | 1.00 | 2.00 | 4.00 | 4.00 | 5.00 | 6.00 |
| Aug. GRU-D | 1.00 | 2.00 | 3.00 | 4.00 | 4.00 | 5.00 |
| Fixed fusion | 1.00 | 2.00 | 2.00 | 4.00 | 4.00 | 5.00 |
| Availability fusion | 1.00 | 2.00 | 3.00 | 4.00 | 6.00 | 7.00 |
| Aug. summary LR | 4.00 | 5.00 | 6.00 | 6.00 | 7.00 | 7.00 |
| Aug. summary XGB | 1.00 | 3.00 | 3.00 | 3.00 | 8.00 | 9.00 |

**B. Structured deletion at 75%, averaged over 60 masks**

| Nominal budget | 5% | 10% | 15% | 20% | 25% | 30% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Alerts per model | 16 | 32 | 48 | 64 | 81 | 97 |
| First-value spline | 2.00 | 2.00 | 2.00 | 5.00 | 7.00 | 7.00 |
| Summary LR | 3.08 | 3.62 | 4.58 | 5.60 | 6.33 | 7.62 |
| Summary XGB | 0.85 | 3.08 | 3.78 | 3.90 | 6.70 | 7.75 |
| Plain GRU-D | 1.42 | 2.82 | 3.18 | 4.00 | 5.03 | 6.30 |
| Aug. GRU-D | 1.02 | 2.70 | 3.00 | 3.73 | 4.37 | 5.00 |
| Fixed fusion | 1.02 | 2.00 | 2.72 | 4.00 | 4.00 | 6.45 |
| Availability fusion | 1.45 | 2.00 | 2.02 | 4.48 | 6.90 | 7.48 |
| Aug. summary LR | 2.88 | 4.35 | 5.45 | 5.60 | 7.12 | 7.82 |
| Aug. summary XGB | 0.50 | 2.35 | 3.43 | 4.02 | 5.98 | 8.12 |

**C. Paired sensitivity differences at the 20% budget**

| Contrast | Natural (95% CI) | Stress (95% CI) |
| --- | ---: | ---: |
| Aug. summary LR − aug. GRU-D | 16.67 (−11.11, 50.00) | 15.56 (−7.50, 45.56) |
| Aug. summary XGB − aug. GRU-D | −8.33 (−25.00, 25.00) | 2.36 (−6.92, 23.34) |
| Availability − fixed fusion | 0.00 (−15.38, 33.33) | 4.03 (−17.34, 35.01) |

## S11

### S11. Repeat availability and model controls

**A. MIMIC-IV development, out of fold (4805 patients, 392 deaths).**

| Stratum | n / deaths | First-value spline | Augmented GRU-D | Fixed fusion | Availability fusion |
| --- | ---: | ---: | ---: | ---: | ---: |
| R = 0 | 117 / 5 | 37.34 | 35.17 | 35.80 | 37.34 |
| 0 < R ≤ 0.5 | 2258 / 160 | 61.50 | 57.85 | 59.09 | 59.08 |
| R > 0.5 | 2430 / 227 | 78.51 | 73.98 | 74.77 | 74.11 |

**B. MIMIC-IV test (1228 patients, 89 deaths).**

| Stratum | n / deaths | First-value spline | Augmented GRU-D | Fixed fusion | Availability fusion |
| --- | ---: | ---: | ---: | ---: | ---: |
| R = 0 | 39 / 2 | 38.99 | 38.40 | 38.66 | 38.99 |
| 0 < R ≤ 0.5 | 539 / 31 | 52.36 | 50.64 | 50.86 | 50.89 |
| R > 0.5 | 650 / 56 | 78.42 | 75.41 | 75.50 | 75.28 |

**C. Anhui Chest Hospital (322 patients, 12 deaths).**

| Stratum | n / deaths | First-value spline | Augmented GRU-D | Fixed fusion | Availability fusion |
| --- | ---: | ---: | ---: | ---: | ---: |
| R = 0 | 149 / 4 | 26.21 | 27.43 | 26.66 | 26.21 |
| 0 < R ≤ 0.5 | 134 / 5 | 38.11 | 42.91 | 39.94 | 39.19 |
| R > 0.5 | 39 / 3 | 72.66 | 74.76 | 72.64 | 74.66 |

**D. Demographic and observation-process controls**

| Natural-input AUROC | Dev. OOF | MIMIC test | Hospital |
| --- | ---: | ---: | ---: |
| Age and sex | 0.588 | 0.538 | 0.733 |
| Age, sex and observation mask | 0.605 | 0.573 | 0.699 |

Use full-precision Brier values when weighting by stratum size. The hospital first-value spline gives 36.784006 on the displayed scale (36.78).

**E. Variation after repartitioning and refitting**

Augmented minus plain GRU-D, mean absolute change in OOF risk across refits (unscaled, 95% CI): 0.00106 (0.00045, 0.00174)

## S12

### S12. Realized Information Loss under Simulated Laboratory Report Deletion

Each row averages 30 masks. Records removed and nodes lost use the baseline totals in the panel heading. The five patient columns use all patients in the cohort. All entries after the mechanism are percentages except mean R.

Any row removed includes raw deletions without a change in daily inputs. Node loss and value change count patients losing a daily node and patients with a changed value at a retained node, respectively. They may overlap. Value only excludes node loss. Any node change counts the union once per patient per mask.

**A. MIMIC-IV development (4805 patients, 116615 records, 80423 nodes, R = 0.696)**

| Mechanism | Nominal % | Records removed | Nodes lost | Any row removed | Node loss | Value change | Value only | Any node change | Mean R after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Timestamp | 25 | 17.79 | 10.76 | 93.41 | 78.53 | 48.75 | 13.03 | 91.56 | 0.567 |
| Timestamp | 50 | 35.58 | 23.55 | 97.49 | 94.43 | 57.60 | 2.96 | 97.39 | 0.414 |
| Timestamp | 75 | 53.38 | 39.03 | 97.89 | 97.37 | 57.57 | 0.52 | 97.89 | 0.229 |
| Day | 25 | 17.75 | 14.29 | 40.81 | 33.89 | 11.90 | 6.64 | 40.53 | 0.525 |
| Day | 50 | 35.52 | 28.75 | 69.60 | 61.51 | 22.80 | 7.80 | 69.32 | 0.352 |
| Day | 75 | 53.47 | 43.50 | 88.24 | 82.96 | 32.93 | 5.14 | 88.10 | 0.176 |
| Panel-day | 25 | 17.84 | 14.34 | 60.81 | 53.35 | 15.78 | 7.15 | 60.50 | 0.524 |
| Panel-day | 50 | 35.62 | 28.75 | 86.49 | 81.18 | 27.91 | 5.13 | 86.31 | 0.352 |
| Panel-day | 75 | 53.43 | 43.42 | 95.72 | 93.86 | 36.62 | 1.81 | 95.67 | 0.177 |

Principal stress test (60 masks at 75% day or panel-day deletion). Raw records removed 53.45%, nodes lost 43.46%, patients with any node change 91.89%, value change only 3.48%, mean R 0.176.

**B. MIMIC-IV test (1228 patients, 30381 records, 20706 nodes, R = 0.705)**

| Mechanism | Nominal % | Records removed | Nodes lost | Any row removed | Node loss | Value change | Value only | Any node change | Mean R after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Timestamp | 25 | 17.90 | 10.73 | 93.02 | 77.95 | 48.85 | 13.25 | 91.20 | 0.575 |
| Timestamp | 50 | 35.84 | 23.49 | 96.78 | 93.71 | 57.71 | 2.95 | 96.67 | 0.422 |
| Timestamp | 75 | 53.74 | 39.04 | 97.16 | 96.59 | 57.50 | 0.56 | 97.16 | 0.234 |
| Day | 25 | 18.00 | 14.34 | 40.66 | 33.88 | 11.64 | 6.53 | 40.41 | 0.532 |
| Day | 50 | 35.85 | 28.83 | 69.29 | 61.43 | 22.19 | 7.59 | 69.02 | 0.357 |
| Day | 75 | 53.97 | 43.62 | 87.49 | 82.44 | 32.67 | 4.94 | 87.38 | 0.179 |
| Panel-day | 25 | 17.81 | 14.22 | 60.46 | 53.05 | 15.76 | 7.16 | 60.20 | 0.533 |
| Panel-day | 50 | 35.65 | 28.73 | 85.82 | 80.90 | 27.07 | 4.83 | 85.72 | 0.359 |
| Panel-day | 75 | 53.72 | 43.64 | 95.10 | 93.39 | 35.60 | 1.69 | 95.08 | 0.179 |

Principal stress test (60 masks at 75% day or panel-day deletion). Raw records removed 53.85%, nodes lost 43.63%, patients with any node change 91.23%, value change only 3.32%, mean R 0.179.

**C. Anhui Chest Hospital (322 patients, 4414 records, 3241 nodes, R = 0.226)**

| Mechanism | Nominal % | Records removed | Nodes lost | Any row removed | Node loss | Value change | Value only | Any node change | Mean R after |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Timestamp | 25 | 12.37 | 6.25 | 45.27 | 35.48 | 17.33 | 8.75 | 44.22 | 0.181 |
| Timestamp | 50 | 24.79 | 13.04 | 55.35 | 47.99 | 23.37 | 7.14 | 55.13 | 0.132 |
| Timestamp | 75 | 37.14 | 20.73 | 58.48 | 52.16 | 25.72 | 6.23 | 58.40 | 0.076 |
| Day | 25 | 12.77 | 7.90 | 20.30 | 16.41 | 5.92 | 3.89 | 20.30 | 0.169 |
| Day | 50 | 25.42 | 15.57 | 36.53 | 30.52 | 12.33 | 6.01 | 36.53 | 0.113 |
| Day | 75 | 37.05 | 23.16 | 49.37 | 42.88 | 18.17 | 6.49 | 49.37 | 0.058 |
| Panel-day | 25 | 12.18 | 7.84 | 26.59 | 22.54 | 6.90 | 4.06 | 26.59 | 0.169 |
| Panel-day | 50 | 24.82 | 15.73 | 42.90 | 37.51 | 13.29 | 5.39 | 42.90 | 0.112 |
| Panel-day | 75 | 37.44 | 23.58 | 53.30 | 47.62 | 19.04 | 5.68 | 53.30 | 0.055 |

Principal stress test (60 masks at 75% day or panel-day deletion). Raw records removed 37.24%, nodes lost 23.37%, patients with any node change 51.34%, value change only 6.09%, mean R 0.057.
