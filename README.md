# MST | Multidimensional stress testing in acute myocardial infarction

Multidimensional Stress Testing of Machine Learning Models for In-Hospital Mortality Prediction in Acute Myocardial Infarction under Simulated Laboratory Report Loss and Delay

This repository contains the analysis code and aggregate results for the retrospective study by Wenfang Zhu, Kunwu Ma, Yuhong Chen, Jinpeng Xu, Ronghui Yu and Liang Zhang. The outcome was death during the remainder of the index hospitalization among patients still alive and hospitalized at midnight of the admission date plus three days. The analyses are exploratory. No alerts were delivered to patients or clinicians.

## Start here

**[Browse Tables S1–S12 in the browser](results/Supplementary_tables.md)** · [Figures 2–5](figures/png/) · [Figures S1–S4](#supplementary-figures) · [All aggregate CSV files](results/) · [Analysis code](analysis/)

- **Readers** can inspect the tables and figures on GitHub without installing software or requesting clinical records.
- **Reviewers** can follow the links below to the unrounded results. Run the public checks to regenerate the tables and figures from the CSVs.
- **Researchers with authorized data** can follow [the reanalysis instructions](#reanalysis-with-authorized-inputs) to fit models and recompute metrics using harmonized inputs.

## Data availability

No patient-level datasets, individual predictions, split assignments or fitted weights are distributed in this repository. To request access to restricted Anhui Chest Hospital data, please contact the corresponding authors through the contact information in the article. Requests are subject to institutional authorization, ethics or regulatory clearance and applicable data-use requirements. Access cannot be guaranteed. Please do not include patient information in GitHub issues.

MIMIC-IV v2.2 is available to credentialed researchers through [PhysioNet](https://physionet.org/content/mimiciv/2.2/) under its own data-use requirements. Researchers must apply directly to PhysioNet for access. The authors cannot redistribute MIMIC-IV.

## Public checks and reproduction

To check the supplement alone, use Python 3.9 with pandas 2.2.3 and NumPy 1.26.3. From the repository root, run the following commands.

~~~sh
python -m pip install numpy==1.26.3 pandas==2.2.3
python analysis/audit_tables.py
python analysis/supplement_tables.py --check
python analysis/supplement_tables.py
~~~

The audit checks the arithmetic of the published tables and writes work/audit/public_checks.csv. The --check invocation compares all rendered panels with the published report. The final command writes an editable copy to `work/Supplementary_tables.md`. It does not overwrite archived results. The 101 result panels exclude the navigation table in the Word supplement. Selection counts and sensitivity cohort sizes are descriptive study records. This check does not re-extract patients or refit models.

### Reproduce the results figures

Use Python 3.9.19 with the versions in requirements.txt. Run these commands from the repository root. Both plotting scripts read only published aggregate tables. Arial was used in the manuscript. Matplotlib may substitute a font on other systems.

~~~sh
python -m pip install -r requirements.txt
python analysis/verify_statistics.py
python analysis/plot_results.py
python analysis/plot_supplement.py
~~~

The statistical checks compare bootstrap multiplicities against literal resampling, including ties and repeated patients. Figures 2–5 are written to figures/png and figures/pdf. Figure 1 is a conceptual schematic. The manuscript and supplementary Word files are not distributed here.

### Supplementary figures

Open the PNG for a quick comparison or the vector PDF for closer inspection. Run [plot_supplement.py](analysis/plot_supplement.py) from the repository root with the command above to rebuild all four figures from public aggregates.

| Figure | Comparison | Files | Source tables |
| --- | --- | --- | --- |
| S1 | Natural and stressed Brier scores for five GRU-D training conditions | [PNG](figures/png/Figure_S1.png) · [PDF](figures/pdf/Figure_S1.pdf) | [S5](results/Supplementary_tables.md#s5) |
| S2 | Change in Brier score by mechanism, probability and cohort | [PNG](figures/png/Figure_S2.png) · [PDF](figures/pdf/Figure_S2.pdf) | [S7a–i](results/Supplementary_tables.md#s7) |
| S3 | Alert rate and sensitivity for deaths under 0-, 1- and 2-day delays | [PNG](figures/png/Figure_S3.png) · [PDF](figures/pdf/Figure_S3.pdf) | [S9d and S9f](results/Supplementary_tables.md#s9) |
| S4 | Observed nodes lost and patients with changed inputs | [PNG](figures/png/Figure_S4.png) · [PDF](figures/pdf/Figure_S4.pdf) | [S12](results/Supplementary_tables.md#s12) |

Figures S1 and S2 use [model metrics](results/Supplement_metrics.csv). Figure S1 averages the 60 whole-day and panel-day masks at 75% deletion for its stress comparison. In Figure S2, each cell averages 30 masks. Negative values indicate lower error than with natural inputs.

Figure S3 uses [frozen alerts](results/Table_frozen_alerts.csv) at the 20% source target. Alert rates use the whole cohort, whereas sensitivity uses only deaths. Figure S4 averages the day and panel-day rows of [realized input loss](results/TableS12_information_loss.csv) at each probability. The markers for nominal deletion refer to eligible groups. The observed loss denominator includes protected nodes.

## Map from the paper to results

| Paper | Files under results/ |
| --- | --- |
| Table 1 and Table S1 | Table1_baseline.csv and TableS1_selection.csv |
| Table 2 and demographic controls | Table_model_natural.csv and Table_E1_natural_models.csv |
| Table 3 and Figure 2 | Table_augmented_and_fusion_paired.csv, Table_paired_patient_bootstrap.csv, Table_model_stress.csv and Table_error_curves.csv |
| Figure 3 | Table_E4_missingness_summary.csv, Table_E6_calibration_bins.csv and Table_E6_calibration_uncertainty.csv |
| Repeat availability and training stability | Table_native_R_stratified.csv and Table_E5_retraining_drift_paired.csv |
| Table 4 and Figure 4 | Table_strict_source_thresholds.csv, Table_frozen_alerts and Table_matched_burden files, including paired contrasts |
| Figure 5 and Table S3 | Table_gate files and Table_full_delay_models.csv |
| Table S4 and record exclusions | Table_E8_refit_stress_paired.csv and discordant_record_refit.csv |

### Supplementary results

Each table number opens its results. The file links open the source estimates. The three Supplement CSVs extend the earlier manuscript analyses. Use them for full model coverage and avoid inferring coverage from older filenames such as TableS2_recurrent_controls.csv.

| Table | What to look for | Aggregate sources |
| --- | --- | --- |
| [S1](results/Supplementary_tables.md#s1) | Study population and exclusions | [Selection](results/TableS1_selection.csv) |
| [S2](results/Supplementary_tables.md#s2) | Three cohorts, natural input, fixed mask and mean stress | [Calibration and skill](results/Supplement_metrics.csv), [27 natural slope intervals](results/Supplement_slopes.csv) |
| [S3](results/Supplementary_tables.md#s3) | Figure 5, gated and ungated performance | [All 72 rows and CIs](results/TableS3_figure5.csv), [Gates](results/Table_gate_performance.csv), [coverage](results/Table_gate_coverage.csv) |
| [S4](results/Supplementary_tables.md#s4) | Exact 72 hours, relaxed eligibility and discordant records | [Refits](results/Table_E8_refit_stress_paired.csv), [record exclusions](results/discordant_record_refit.csv) |
| [S5](results/Supplementary_tables.md#s5) | Five GRU-D training conditions and paired contrasts | [Full metrics](results/Supplement_metrics.csv), [ablation pairs](results/Table_paired_patient_bootstrap.csv), [primary pairs](results/Table_augmented_and_fusion_paired.csv) |
| [S6](results/Supplementary_tables.md#s6) | Augmented minus plain GRU-D and availability minus fixed fusion | [Primary intervals](results/Table_augmented_and_fusion_paired.csv), [additional Brier pairs including delays](results/Supplement_paired_Brier.csv) |
| [S7](results/Supplementary_tables.md#s7) | Three deletion mechanisms at 25%, 50% and 75% | [All conditions](results/Supplement_metrics.csv) |
| [S8](results/Supplementary_tables.md#s8) | No delay, one day and two days with no gate | [All conditions](results/Supplement_metrics.csv) |
| [S9](results/Supplementary_tables.md#s9) | Frozen thresholds for 10% and 20% source targets | [Cutoffs](results/Table_strict_source_thresholds.csv), [alerts](results/Table_frozen_alerts.csv), [pairs](results/Table_frozen_alerts_paired.csv) |
| [S10](results/Supplementary_tables.md#s10) | Equal budgets from 5% to 30% | [Matched alerts](results/Table_matched_burden.csv), [pairs](results/Table_matched_burden_paired.csv) |
| [S11](results/Supplementary_tables.md#s11) | Repeat availability, controls and refitting | [Strata](results/Table_native_R_stratified.csv), [controls](results/Table_E1_natural_models.csv), [refit variability](results/Table_E5_retraining_drift_paired.csv) |
| [S12](results/Supplementary_tables.md#s12) | Realized report loss and daily input changes | [27 conditions](results/TableS12_information_loss.csv), [810 cohort-level mask summaries](results/S12_mask_aggregates.csv), [calculation](analysis/information_loss.py) |

### Internal consistency and Figure 5

The [public audit](analysis/audit_tables.py) checks natural Brier scores against patient-count-weighted strata, the two 30-mask means against the 60-mask estimate, paired Brier differences against absolute scores, and the arithmetic of alert counts and sensitivity differences. Use unrounded data. For example, the hospital first-value spline gives 36.784006 on the Brier × 1000 scale, which rounds to 36.78. Weighting rounded cells instead gives 36.788106. [Weighted checks](results/Audit_S11_weighted.csv) cover all nine primary models.

In [S3a–c](results/Supplementary_tables.md#s3), minimum_K = 0 denotes no gate. A threshold of 4 or 6 retains patients with at least that many distinct test variables. Scores and 95% intervals are computed within the retained set. In the hospital cohort after two days of delay, the AUROC calculation used 1995 and 1996 valid bootstrap draws at K ≥ 4 and K ≥ 6, respectively. In S9e, a fixed cutoff with no flagged deaths gives a degenerate empirical interval. Population sensitivity can still be positive.

Replaying threshold decisions needs the [controlled-input audit](analysis/audit_predictions.py) and locally generated prediction caches. After the authorized pipeline below, run python analysis/audit_predictions.py from the repository root with assertions enabled. The script checks the calibration quantiles against 126 cutoffs, applies them to the appropriate folds or final model and recomputes 216 rows of alert estimates and intervals. The 18 final cutoffs apply separately to both evaluation cohorts. It also recomputes top-k counts from the original rankings and checks matched-budget intervals against saved joint bootstrap draws. See [audit discrepancies](results/Audit_checks.csv) for the comparison counts and largest absolute differences. Counts refer to numeric comparisons, including repeated cutoffs and patient-level K checks. The audit reads the published CSVs and writes only aggregate tables under work/audit/.

### Checking realized input loss

For Table S12, each row of the mask file describes a complete cohort under one deletion mask. No individual masks or clinical records are distributed. The nominal deletion probability targets follow-up groups. Raw loss divides removed rows by all retained baseline laboratory rows, including protected first specimens and duplicates. Node loss divides newly missing patient–day–variable cells by the observed baseline cells. A changed value is a numerical change at a node that remains observed, before neural preprocessing.

The patient percentages use the full cohort. A patient with a removed row may have unchanged daily inputs. Any node change equals node loss plus value change without node loss. Patients can have both a lost node and a changed retained value, so the two inclusive percentages must not be added. R is the mean patient repeat-availability index. Table 1 reports a median. Each patient contributes once per mask, regardless of cross-validation repetitions.

The public check averages all 30 masks for each combination of site, mechanism and nominal percentage. To reproduce Section 3.2, average the 60 rows per cohort with nominal_pct = 75 and mechanism equal to day or panel_day. The timestamp masks are excluded from that contrast. Each group of 30 is descriptive and shares the original cohort.

### How to read the CSV files

For example, to check the natural-input Brier comparison in S6A, open [primary paired estimates](results/Table_augmented_and_fusion_paired.csv). Select `site=test`, `condition=natural`, `comparison=Aug - Plain` and `metric=Brier`. Multiply estimate, low and high by 1000 to obtain **−0.50 (−1.24, 0.26)**. Lower Brier favors the first model. This interval includes zero.

- **Rows.** [Supplement_metrics.csv](results/Supplement_metrics.csv) has 504 rows covering three sites, 12 strategies and 14 conditions. Use site, model and cond as the joint key. The nine main models are Spline, Summary_LR, Summary_XGB, Plain, Aug, FixedFusion, AdaptiveFusion, Summary_LR_Aug and Summary_XGB_Aug. AdaptiveFusion is availability fusion. CleanClean, SparseOnly and StructuredAug are the three additional controls in S5.
- **Inputs.** natural is the zero-delay reference. random_timestamp, day and panel_day have suffixes 25, 50 or 75. fixed is 75% panel-day deletion with mask 0. structured75 averages 60 masks. latency100 and latency200 mean one and two days in this CSV only. The q field is a fraction for deletion and days for delay. The paired CSV uses latency1 and latency2.
- **Calibration.** Calibration-in-the-large fixes the slope at one. The joint intercept is estimated with the slope. O/E divides observed by expected deaths. Brier skill uses source-core prevalence as the reference. The natural slope file gives 95% intervals for nine models per site. Other conditions report point estimates.
- **Intervals.** The 72 Brier contrasts use 2000 paired patient draws. For S5D use the original ablation-pair file for its original resampling stream, including the shrinkage comparison. The delay rows for S6 are in the new paired file. For S9 filter policy to strict_calibration. Targets are source alert fractions, not absolute risk cutoffs.

Development contains 4805 patients with 392 deaths. The test and hospital cohorts contain 1228 patients with 89 deaths and 322 with 12 deaths, respectively. Development estimates average two out-of-fold repetitions. The hospital cohort is nonconsecutive.

In the CSV files, Brier values and differences are unscaled unless a column explicitly specifies scaling. Several printed tables multiply Brier by 1000. Proportions are stored on the 0–1 scale. AUPRC denotes average precision. The structured75 condition averages 30 whole-day and 30 panel-day masks with the first sampling timestamp protected. Fractional alerts are averages across masks or repetitions. The mask_rep column in grouped summaries is an average of replicate indices, not a sample count. Fixed-mask calibration uses panel-day mask 0. Strict calibration thresholds are primary. Legacy OOF thresholds are sensitivity analyses. Conditional gate performance excludes patients without predictions.

## Reanalysis with authorized inputs

The analysis starts with harmonized, cohort-specific inputs. The extraction of identifiable hospital records and site-specific database access are outside this release. Exact refitting cannot be performed from the aggregate files alone. The scripts retain study-specific cohort dimensions, seeds and model names. Work files are written under the ignored work/ directory. Only use locally generated trusted intermediate files.

Place the following controlled inputs under work/inputs/. Use the same case order for every file within a cohort. The site prefixes are development, test and hospital.

- SITE_sequence.npz contains values, mask and delta of shape N × 3 × 7, demo with age and male indicator, y, case_id and patient_id. Use numeric arrays and string identifiers without pickled objects.
- SITE_first.csv.gz contains case_id, patient_id, age, male and the seven first available measurements. Their order is creatinine, hemoglobin, wbc, platelets, sodium, potassium and glucose. Model units are mg/dL for creatinine and glucose, g/dL for hemoglobin, 10⁹/L for cell counts and mmol/L for electrolytes.
- SITE_day3_cohort.csv.gz contains case_id, patient_id, age, male, death, admit, landmark, end_time, event_time and event_after_recorded_discharge.
- mimic_labs.csv.gz and hospital_labs.csv.gz contain case_id, feature, sample_time, available and value. Use harmonized units and report availability times constrained to be no earlier than sampling.
- Sensitivity analyses also require direction2_mimic_early_features.csv.gz and direction2_hospital_early_features.csv.gz before landmark exclusion, with demographics, identifiers, admission and outcome fields, dischtime and deathtime for MIMIC, and discharge for the hospital. The file direction2_assignments.csv.gz maps case_id to site (MIMIC_train or MIMIC_test) for the original source split.

Run each module below as a separate Python process from analysis/ in the indicated order. The study used deterministic CPU training with PyTorch 2.3.1. Run the primary and sensitivity pipelines in a fresh working directory to avoid reusing earlier fit caches.

~~~sh
python prepare.py
python run_stability.py
python train.py
python evaluate.py
python information_loss.py
python summarize.py
python calibration_uncertainty.py
python train_summary_aug.py
python predict_new.py
python thresholds.py
python joint_analysis.py
python auxiliary_analysis.py
python full_delay_metrics.py
python supplement_metrics.py
python sensitivity.py
python sensitivity_stress.py
~~~

To recompute S12 from authorized caches after evaluate.py, run [information_loss.py](analysis/information_loss.py) from analysis/. It replays the shared evaluation masks, checks the resulting R values against the saved predictions' availability arrays and verifies node totals and patient input changes against the archived scenario counts. The two S12 outputs are written to `work/supplement/`. No new model training is needed when the original caches are available.

The [supplement analysis](analysis/supplement_metrics.py) reads the local fit and prediction caches, reconstructs the timestamp deletions for both augmented summary models and checks their predictions against three saved conditions. It fits calibration within each mask and repetition. It reuses available natural slope intervals from calibration_uncertainty.py and computes the remaining intervals with shared patient draws. Its three CSV outputs go to `work/supplement/`. Compare these files with their namesakes in results/. Model fitting and bootstrap estimation require authorized inputs. Only the public checks above run on aggregate results alone.

Model and evaluation outputs are separate from the archived aggregate results. The primary comparison uses paired patient resampling with fixed predictions. Bootstrap intervals do not include training uncertainty. No clinical action or prospective benefit was tested.
