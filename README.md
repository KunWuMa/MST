# MST | Multidimensional stress testing in acute myocardial infarction

Multidimensional Stress Testing of Machine Learning Models for In-Hospital Mortality Prediction in Acute Myocardial Infarction under Simulated Laboratory Report Loss and Delay

This repository contains the analysis code and aggregate results for the retrospective study by Wenfang Zhu, Kunwu Ma, Yuhong Chen, Jinpeng Xu, Ronghui Yu and Liang Zhang. The outcome was death during the remainder of the index hospitalization among patients still alive and hospitalized at midnight of the admission date plus three days. The analyses are exploratory. No alerts were delivered to patients or clinicians.

## Data availability

No patient-level datasets, individual predictions, split assignments or fitted weights are distributed in this repository. To request access to restricted Anhui Chest Hospital data, please contact the corresponding authors through the contact information in the article. Requests are subject to institutional authorization, ethics or regulatory clearance and applicable data-use requirements. Access cannot be guaranteed. Please do not include patient information in GitHub issues.

MIMIC-IV v2.2 is available to credentialed researchers through [PhysioNet](https://physionet.org/content/mimiciv/2.2/) under its own data-use requirements. Researchers must apply directly to PhysioNet for access. The authors cannot redistribute MIMIC-IV.

## Reproduce the results figures

Use Python 3.9.19 with the versions in requirements.txt. Run these commands from the repository root. The plotting script reads only published aggregate tables. Arial was used in the manuscript. Matplotlib may substitute a font on other systems.

~~~sh
python -m pip install -r requirements.txt
python analysis/verify_statistics.py
python analysis/plot_results.py
~~~

The statistical checks compare bootstrap multiplicities against literal resampling, including ties and repeated patients. Figures 2–5 are written to figures/png and figures/pdf. Figure 1 is a conceptual schematic. The public files omit the manuscript and its supplementary documents.

## Map from the paper to results

| Paper | Files under results/ |
| --- | --- |
| Table 1 and Table S1 | Table1_baseline.csv and TableS1_selection.csv |
| Table 2 and demographic controls | Table_model_natural.csv and Table_E1_natural_models.csv |
| Table 3 and Figure 2 | Table_augmented_and_fusion_paired.csv, Table_paired_patient_bootstrap.csv, Table_model_stress.csv and Table_error_curves.csv |
| Figure 3 and Table S2 | Table_E4_missingness_summary.csv, Table_E6_calibration_bins.csv, Table_E6_calibration_uncertainty.csv and TableS2_recurrent_controls.csv |
| Repeat availability and training stability | Table_native_R_stratified.csv and Table_E5_retraining_drift_paired.csv |
| Table 4 and Figure 4 | Table_strict_source_thresholds.csv, Table_frozen_alerts and Table_matched_burden files, including paired contrasts |
| Figure 5 and Table S3 | Table_gate files and Table_full_delay_models.csv |
| Table S4 and record exclusions | Table_E8_refit_stress_paired.csv and discordant_record_refit.csv |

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
python summarize.py
python calibration_uncertainty.py
python train_summary_aug.py
python predict_new.py
python thresholds.py
python joint_analysis.py
python auxiliary_analysis.py
python full_delay_metrics.py
python sensitivity.py
python sensitivity_stress.py
~~~

Model and evaluation outputs are separate from the archived aggregate results. The primary comparison uses paired patient resampling with fixed predictions. Bootstrap intervals do not include training uncertainty. No clinical action or prospective benefit was tested.
