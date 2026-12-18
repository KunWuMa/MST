"""Render the numbered results directly from published CSVs. Uses pandas for the study CSV conversion."""
import csv
import functools
import math
import pandas as pd
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results"
OUTPUT = ROOT / "work" / "Supplementary_tables.md"
FILES = {
    "metrics": "Supplement_metrics",
    "slopes": "Supplement_slopes",
    "extra_pairs": "Supplement_paired_Brier",
    "selection": "TableS1_selection",
    "S12_mask_aggregates": "S12_mask_aggregates",
}
pages = []
panels = []
lines = [
    "# Supplementary results",
    "",
    "Browse the study results by table number. These tables are generated from the "
    "[aggregate CSV files](./) with [one Python script](../analysis/supplement_tables.py). "
    "See the [README](../README.md) for definitions, model names and replication steps.",
    "",
    "**Reading the estimates.** Brier scores and Brier differences in S3–S8 and S11 A–C "
    "are multiplied by 1000. A negative paired difference favors the first model for Brier. "
    "Parentheses around interval limits denote 95% bootstrap intervals. Development results "
    "average two out-of-fold repetitions. Hospital results are exploratory given 12 deaths.",
    "",
    " | ".join(f"[S{i}](#s{i})" for i in range(1, 13)),
    "",
]


@functools.lru_cache(None)
def data(name):
    stem = FILES.get(name, name if name.startswith("Table") else "Table_" + name)
    with (D / (stem + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if name == "matched_burden":
        # Match the CSV read/write step used to prepare the publication.
        # A few means lie on two-decimal rounding boundaries.
        counts = pd.read_csv(D / (stem + ".csv"))["deaths_flagged"]
        for z, count in zip(rows, counts):
            assert abs(float(z["deaths_flagged"]) - count) < 1e-10
            z["deaths_flagged"] = str(count)
    if name == "frozen_alerts":
        rows = [z for z in rows if z["policy"] == "strict_calibration"]
    return rows


def one(file, **query):
    matches = [z for z in data(file) if all(z[key] == str(v) for key, v in query.items())]
    if len(matches) != 1:
        raise ValueError((file, query, len(matches)))
    return matches[0]


def val(x, k=3, m=1):
    v = float(x) * m
    if not math.isfinite(v):
        raise ValueError(x)
    if round(v, k) == 0:
        v = 0
    return f"{v:.{k}f}".replace("-", "−")


def ci(z, k=2, m=1, point="estimate", lo="low", hi="high"):
    a, b, c = [val(z[x], k, m) for x in [point, lo, hi]]
    return f"{a} ({b}, {c})"


def h(title):
    number, label = title.split(". ", 1)
    number = number.split()[-1]
    group = number.rstrip("abcdefghi")
    if group not in pages:
        pages.append(group)
        lines.extend(["## " + group, ""])
    lines.extend(["### " + number + ". " + label, ""])


def sub(label):
    lines.extend(["**" + label + "**", ""])


def note(text):
    lines.extend([text, ""])


def table(header, rows):
    panels.append([header] + rows)
    def md(row):
        if len(row) != len(header):
            raise ValueError("Column mismatch")
        return "| " + " | ".join(c.replace("\n", " ") for c in row) + " |"
    lines.extend([md(header), md(["---"] + ["---:"] * (len(header)-1))])
    lines.extend(md(r) for r in rows)
    lines.append("")


def validate():
    metrics = data("metrics")
    assert len(metrics) == len({(z["site"], z["model"], z["cond"]) for z in metrics}) == 504
    assert len(data("slopes")) == 27 and len(data("extra_pairs")) == 72
    assert len(data("frozen_alerts")) == 216
    for z in data("slopes"):
        ref = metric(z["site"], z["model"], "natural")
        assert int(float(z["valid"])) == 2000
        assert abs(float(z["slope"]) - float(ref["calibration_slope"])) < 2e-6
    for z in data("extra_pairs"):
        cond = {"latency1": "latency100", "latency2": "latency200"}.get(z["condition"], z["condition"])
        a, b = z["comparison"].split(" - ")
        diff = float(metric(z["site"], a, cond)["Brier"]) - float(metric(z["site"], b, cond)["Brier"])
        assert abs(diff - float(z["estimate"])) < 1e-9
    for z in data("frozen_alerts"):
        flagged = float(z["deaths_flagged"])
        assert abs(float(z["alert_rate"])*int(z["n"]) - flagged - float(z["false_alerts"])) < 1e-6
        assert abs(float(z["death_sensitivity"])*int(z["deaths"]) - flagged) < 1e-6
    for cond, file in [("natural", "model_natural"), ("structured75", "model_stress")]:
        for z in data(file):
            check = metric(z["site"], z["model"], cond)
            for key in ["Brier", "AUROC", "AUPRC"]:
                assert abs(float(check[key])-float(z[key])) < 3e-7

sites = ['development', 'test', 'hospital']
short = ['Dev. OOF', 'MIMIC test', 'Hospital']
titles = ['MIMIC-IV development, out of fold', 'MIMIC-IV test', 'Anhui Chest Hospital']
counts = ['4805 patients, 392 deaths', '1228 patients, 89 deaths', '322 patients, 12 deaths']
models = ['Spline', 'Summary_LR', 'Summary_XGB', 'Plain', 'Aug', 'FixedFusion', 'AdaptiveFusion', 'Summary_LR_Aug', 'Summary_XGB_Aug']
extras = ['CleanClean', 'SparseOnly', 'StructuredAug']
allm = models + extras
names = dict(zip(allm, ['First-value spline', 'Summary LR', 'Summary XGB', 'Plain GRU-D', 'Aug. GRU-D', 'Fixed fusion', 'Availability fusion', 'Aug. summary LR', 'Aug. summary XGB', 'Dual-clean', 'Sparse-only', 'Structured aug.']))

def metric(s, m, c):
    return one('metrics', site=s, model=m, cond=c)

def pair(s, c, k, measure='Brier'):
    return one('augmented_and_fusion_paired', site=s, condition=c, comparison=k, metric=measure)

def more(s, c, k):
    return one('extra_pairs', site=s, condition=c, comparison=k)

def desc(i):
    return titles[i] + ' (' + counts[i] + ').'

def percent(v):
    return val(v, 1, 100)
h('Table S1. Cohort selection')
table(['Selection stage', 'MIMIC-IV', 'Hospital'], [[z['stage'], z['MIMIC'], z['hospital']] for z in data('selection')])
for i, s in enumerate(sites):
    h(f"Table S2{chr(97 + i)}. Calibration and Brier skill in {['development', 'MIMIC-IV testing', 'the hospital cohort'][i]}")
    for j, (cond, label) in enumerate([('natural', 'A. Natural inputs'), ('fixed', 'B. Fixed 75% panel-day deletion, mask 0 (Figure 3 protocol)'), ('structured75', 'C. Mean over 60 structured deletion masks at 75%')]):
        sub(label)
        rows = []
        for m in models:
            z = metric(s, m, cond)
            sl = val(z['calibration_slope'])
            if j == 0:
                sl = ci(one('slopes', site=s, model=m), 2, 1, 'slope')
            rows.append([names[m], val(z['calibration_in_the_large']), val(z['calibration_intercept']), sl, val(z['observed_expected']), val(z['BSS'])])
        table(['Model', 'CITL', 'Intercept', 'Slope (95% CI)' if not j else 'Slope', 'O/E', 'BSS'], rows)
for i, s in enumerate(sites):
    cohort = ['MIMIC-IV development', 'MIMIC-IV test', 'Anhui Chest Hospital'][i]
    h(f'Table S3{chr(97+i)}. Coverage and predictive performance in {cohort}')
    note('K counts distinct laboratory variables available at prediction. Both gates retained everyone without added delay. Intervals are conditional on patients scored under that gate. A gate can change the case mix.')
    for lag in [1, 2]:
        sub(['A. One-day reporting delay', 'B. Two-day reporting delay'][lag-1])
        rows = []
        for k in [0, 4, 6]:
            for model in ['Spline','Summary_LR_Aug','Aug','AdaptiveFusion']:
                z = one('TableS3_figure5', site=s, condition=f'latency_{lag}d', model=model, minimum_K=k)
                rows.append(['None' if not k else f'K ≥ {k}', names[model],
                             z['retained_n'] + ' / ' + z['retained_deaths'], percent(z['prediction_coverage']),
                             z['rejected_deaths'] + ' / ' + z['eligible_deaths'],
                             ci(z, 2, 1000, 'Brier', 'Brier_low', 'Brier_high'),
                             ci(z, 3, 1, 'AUROC', 'AUROC_low', 'AUROC_high')])
        table(['Gate','Model','Scored\nn / deaths','Kept\n(%)','Unscored /\nall deaths',
               'Brier × 1000\n(95% CI)','AUROC\n(95% CI)'],rows)
    if s == 'hospital':
        note('At two days, AUROC used 1995 valid draws at K ≥ 4 and 1996 at K ≥ 6. Both gates retained six deaths. All Brier intervals used 2000 draws.')
h('Table S4. Independently refitted sensitivity analyses')
rows = []
for kind, s, label, n in [('exact72', 'test', 'Exact 72 hours, test', '1097 / 81'), ('relaxed4', 'test', 'At least 4 tests, test', '1230 / 89'), ('relaxed4', 'hospital', 'At least 4 tests, hospital', '337 / 12')]:
    rows.append([label, n] + [ci(one('Table_E8_refit_stress_paired', sensitivity=kind, site=s, metric='absolute_Brier', comparison='Aug - ' + ref), 2, 1000, 'difference') for ref in ['Plain', 'Spline']])
table(['Analysis and cohort', 'n / deaths', 'Aug. − plain (95% CI)', 'Aug. − spline (95% CI)'], rows)
note('The sample counts in this panel are the refit cohort denominators. The separate exclusion analysis is in [discordant_record_refit.csv](discordant_record_refit.csv).')
h('Table S5. Five GRU-D training conditions')
order = ['Plain', 'CleanClean', 'SparseOnly', 'Aug', 'StructuredAug']
mn = ['Plain', 'Dual-clean', 'Sparse-only', 'Random aug.', 'Structured aug.']
for i, s in enumerate(sites):
    sub('ABC'[i] + '. ' + desc(i))
    rows = []
    for k, m in enumerate(order):
        x = metric(s, m, 'natural')
        y = metric(s, m, 'structured75')
        rows.append([mn[k]] + [val(x['Brier'], 2, 1000), val(x['AUROC']), val(x['AUPRC']), val(y['Brier'], 2, 1000), val(y['AUROC']), val(y['AUPRC']), val(float(y['Brier']) - float(x['Brier']), 2, 1000)])
    table(['Training', 'Natural\nBrier', 'Natural\nAUROC', 'Natural\nAUPRC', 'Stress\nBrier', 'Stress\nAUROC', 'Stress\nAUPRC', 'Brier\nchange'], rows)
sub('D. Paired Brier differences under structured stress, × 1000 (95% CI)')
rows = []
for k, title in [('CleanClean - Plain', 'Dual-clean − plain'), ('SparseOnly - Aug', 'Sparse-only − random aug.'), ('Aug - Plain', 'Random aug. − plain'), ('StructuredAug - Aug', 'Structured − random aug.'), ('Aug - Shrink50', 'Random aug. − 50% shrinkage')]:
    rows.append([title] + [ci(pair(s, 'structured75', k), 2, 1000) if k == 'Aug - Plain' else ci(one('Table_paired_patient_bootstrap', site=s, comparison=k), 2, 1000, 'difference') for s in sites])
table(['Contrast'] + short, rows)
h('Table S6. Paired comparisons of augmentation and fusion')
for j, (k, label) in enumerate([('Aug - Plain', 'A. Augmented GRU-D minus plain GRU-D'), ('AdaptiveFusion - FixedFusion', 'B. Availability fusion minus fixed fusion')]):
    sub(label)
    rows = []
    for cond, cl in [('natural', 'Natural'), ('structured75', '75% stress')]:
        for y, yl in [('Brier', 'Brier'), ('AUROC', 'AUROC'), ('AUPRC', 'AUPRC')]:
            rows.append([cl + ' ' + yl] + [ci(pair(s, cond, k, y), 2 if y == 'Brier' else 3, 1000 if y == 'Brier' else 1) for s in sites])
    rows.append(['Brier degradation'] + [ci(pair(s, 'structured75', k, 'Brier_degradation'), 2, 1000) for s in sites])
    for lag in [1, 2]:
        rows.append([f'Day {lag} delay Brier'] + [ci(more(s, 'latency' + str(lag), k), 2, 1000) for s in sites])
    table(['Metric and input'] + short, rows)
note('Brier degradation compares changes from natural inputs. The 75% stress condition averages 30 day and 30 panel-day masks.')

def perf(s, cond):
    rows = []
    for m in allm:
        z = metric(s, m, cond)
        v = metric(s, m, 'natural')
        rows.append([names[m], val(z['Brier'], 2, 1000), val(float(z['Brier']) - float(v['Brier']), 2, 1000)] + [val(z[k]) for k in ['AUROC', 'AUPRC', 'calibration_in_the_large', 'calibration_intercept', 'calibration_slope', 'observed_expected', 'BSS']])
    table(['Model', 'Brier', 'ΔBS', 'AUROC', 'AUPRC', 'CITL', 'Int.', 'Slope', 'O/E', 'BSS'], rows)

def pnote():
    note('Brier and ΔBS are scaled by 1000. ΔBS is change from natural input. Int. is the jointly estimated calibration intercept. The final three rows are additional controls.')
for k, (kind, desc0, method) in enumerate([('random_timestamp', 'Sampling timestamp', 'Each distinct follow-up sampling timestamp for each variable formed one group.'), ('day', 'Sampling day', 'Follow-up observations from the same patient and calendar day formed one group across all variables.'), ('panel_day', 'Panel day', 'Follow-up observations were grouped by patient, day and panel. The blood count panel included hemoglobin, white blood cells and platelets. The chemistry panel included the other four tests.')]):
    for i, s in enumerate(sites):
        h('Table S7' + chr(97 + k * 3 + i) + '. ' + desc0 + ' deletion in ' + ['development', 'MIMIC-IV testing', 'the hospital cohort'][i])
        for j, q in enumerate([25, 50, 75]):
            sub('ABC'[j] + f'. {q}% nominal deletion of eligible follow-up groups')
            perf(s, kind + str(q))
        pnote()
for i, s in enumerate(sites):
    h('Table S8' + chr(97 + i) + '. Reporting delays in ' + ['development', 'MIMIC-IV testing', 'the hospital cohort'][i])
    for j, cond in enumerate(['natural', 'latency100', 'latency200']):
        sub(['A. No added delay', 'B. One-day delay', 'C. Two-day delay'][j])
        perf(s, cond)
    pnote()
for i, s in enumerate(sites):
    for j, b in enumerate(['0.1', '0.2']):
        h('Table S9' + chr(97 + i * 2 + j) + '. Frozen alerts at a ' + ['10%', '20%'][j] + ' source target in ' + ['development', 'MIMIC-IV testing', 'the hospital cohort'][i])
        note('Deaths denotes flagged deaths. False denotes nondeath alerts. Flips are changes from natural-input decisions. Fractional counts average masks or repetitions.')
        for l, (cond, title) in enumerate([('natural', 'Natural inputs'), ('structured75', '75% structured deletion, mean of 60 masks'), ('latency1', 'One-day reporting delay'), ('latency2', 'Two-day reporting delay')]):
            sub('ABCD'[l] + '. ' + title)
            rows = []
            for m in models:
                z = one('frozen_alerts', site=s, condition=cond, model=m, burden_target=b)
                rows.append([names[m], percent(z['alert_rate']), ci(z, 2, 1, 'deaths_flagged', 'deaths_flagged_low', 'deaths_flagged_high'), percent(z['death_sensitivity']), val(z['false_alerts'], 2), ci(z, 1, 100, 'alert_flip_rate', 'alert_flip_rate_low', 'alert_flip_rate_high')])
            table(['Model', 'Alert %', 'Deaths (95% CI)', 'Sens. %', 'False', 'Flips % (95% CI)'], rows)
note("In S9e, the first-value spline and availability fusion flagged zero deaths at a two-day delay. Resampling patients with fixed risks and cutoffs cannot generate a flagged death in this setting. A 0–0 count interval does not imply zero population sensitivity.")
h('Table S9g. Source thresholds and operational definitions')
for i, b in enumerate(['0.1', '0.2']):
    sub(['A. Source alert target of 10%', 'B. Source alert target of 20%'][i])
    rows = []
    for m in models:
        rows.append([names[m]] + [val(one('strict_source_thresholds', context=k, model=m, burden_target=b)['threshold'], 5) for k in [f'repeat{j}_fold{v}' for j in range(2) for v in range(3)] + ['final']])
    table(['Model', 'R1 F1', 'R1 F2', 'R1 F3', 'R2 F1', 'R2 F2', 'R2 F3', 'Final'], rows)
note('Thresholds were fitted on the source calibration holdout. Use unrounded probabilities in the CSV file.')
for i, s in enumerate(sites):
    h('Table S10' + chr(97 + i) + '. Equal alert budgets in ' + ['development', 'MIMIC-IV testing', 'the hospital cohort'][i])
    note('A and B show deaths flagged at each budget. C reports sensitivity differences in percentage points.')
    for j, cond in enumerate(['natural', 'structured75']):
        sub(['A. Natural inputs', 'B. Structured deletion at 75%, averaged over 60 masks'][j])
        rows = []
        for m in models:
            zs = [one('matched_burden', site=s, condition=cond, nominal_burden=b, model=m) for b in ['0.05', '0.1', '0.15', '0.2', '0.25', '0.3']]
            if not rows:
                rows.append(['Alerts per model'] + [z['alerts'] for z in zs])
            rows.append([names[m]] + [val(z['deaths_flagged'], 2) for z in zs])
        table(['Nominal budget', '5%', '10%', '15%', '20%', '25%', '30%'], rows)
    sub('C. Paired sensitivity differences at the 20% budget')
    rows = []
    for k, lab in [('Summary_LR_Aug - Aug', 'Aug. summary LR − aug. GRU-D'), ('Summary_XGB_Aug - Aug', 'Aug. summary XGB − aug. GRU-D'), ('AdaptiveFusion - FixedFusion', 'Availability − fixed fusion')]:
        rows.append([lab] + [ci(one('matched_burden_paired', site=s, condition=cc, burden='0.2', comparison=k, metric='death_sensitivity'), 2, 100) for cc in ['natural', 'structured75']])
    table(['Contrast', 'Natural (95% CI)', 'Stress (95% CI)'], rows)
h('Table S11. Repeat availability and model controls')
for i, s in enumerate(sites):
    sub('ABC'[i] + '. ' + desc(i))
    rows = []
    for g, lab in [('R=0', 'R = 0'), ('0<R<=0.5', '0 < R ≤ 0.5'), ('R>0.5', 'R > 0.5')]:
        zs = [one('native_R_stratified', site=s, condition='natural', group=g, model=m) for m in ['Spline', 'Aug', 'FixedFusion', 'AdaptiveFusion']]
        rows.append([lab, zs[0]['n'] + ' / ' + zs[0]['deaths']] + [val(z['Brier'], 2, 1000) for z in zs])
    table(['Stratum', 'n / deaths', 'First-value\nspline', 'Augmented\nGRU-D', 'Fixed\nfusion', 'Availability\nfusion'], rows)
sub('D. Demographic and observation-process controls')
rows = []
for name, lab in [('AgeSex_LR', 'Age and sex'), ('Mask_LR', 'Age, sex and observation mask')]:
    rows.append([lab] + [val(one('Table_E1_natural_models', site=s, model=name)['AUROC']) for s in sites])
table(['Natural-input AUROC'] + short, rows)
note('Use full-precision Brier values when weighting by stratum size. The hospital first-value spline gives 36.784006 on the displayed scale (36.78).')
sub('E. Variation after repartitioning and refitting')
note('Augmented minus plain GRU-D, mean absolute change in OOF risk across refits (unscaled, 95% CI): ' + ci(one('Table_E5_retraining_drift_paired', comparison='Aug - Plain'), 5, 1, 'difference'))


h("Table S12. Realized Information Loss under Simulated Laboratory Report Deletion")
note("Each row averages 30 masks. Records removed and nodes lost use the baseline totals in the panel heading. The five patient columns use all patients in the cohort. All entries after the mechanism are percentages except mean R.")
note("Any row removed includes raw deletions without a change in daily inputs. Node loss and value change count patients losing a daily node and patients with a changed value at a retained node, respectively. They may overlap. Value only excludes node loss. Any node change counts the union once per patient per mask.")
summaries = data("TableS12_information_loss")
mask_rows = data("S12_mask_aggregates")
assert len(mask_rows) == 810 and len(summaries) == 27
mechs = {"random_timestamp": "Timestamp", "day": "Day", "panel_day": "Panel-day"}
s12_cols = ["raw_removed_pct", "nodes_lost_pct", "patients_raw_pct", "patients_lost_pct",
            "patients_changed_value_pct", "patients_value_only_pct", "patients_affected_pct"]
s12_head = ["Mechanism", "Nominal\n%", "Records\nremoved", "Nodes\nlost", "Any row\nremoved",
            "Node\nloss", "Value\nchange", "Value\nonly", "Any node\nchange", "Mean R\nafter"]
for i, site in enumerate(sites):
    cohort = ["MIMIC-IV development", "MIMIC-IV test", "Anhui Chest Hospital"][i]
    base = next(z for z in summaries if z["site"] == site)
    sub(f"{'ABC'[i]}. {cohort} ({base['n']} patients, {base['raw_n']} records, "
        f"{base['nodes_n']} nodes, R = {val(base['mean_R_natural'])})")
    s12_rows = []
    for mechanism, label in mechs.items():
        for rate in (25, 50, 75):
            z = one("TableS12_information_loss", site=site, mechanism=mechanism, nominal_pct=rate)
            masks = [m for m in mask_rows if m["site"] == site and m["mechanism"] == mechanism
                     and m["nominal_pct"] == str(rate)]
            assert sorted(int(m["mask"]) for m in masks) == list(range(30))
            for key in z.keys() - {"site", "mechanism", "nominal_pct"}:
                average = math.fsum(float(m[key]) for m in masks) / len(masks)
                assert math.isclose(float(z[key]), average, rel_tol=1e-11, abs_tol=1e-11)
            for m in masks:
                assert abs(float(m["patients_lost_pct"]) + float(m["patients_value_only_pct"])
                           - float(m["patients_affected_pct"])) < 1e-9
                assert float(m["patients_affected_pct"]) <= float(m["patients_raw_pct"]) + 1e-9
                for key, num, den in [("raw_removed_pct", "raw_removed_n", "raw_n"),
                                      ("nodes_lost_pct", "nodes_lost_n", "nodes_n")]:
                    assert abs(float(m[key]) - 100*float(m[num])/float(m[den])) < 1e-9
            s12_rows.append([label, str(rate)] + [val(z[k], 2) for k in s12_cols] + [val(z["mean_R_after"])])
    table(s12_head, s12_rows)
    principal = [m for m in mask_rows if m["site"] == site and m["nominal_pct"] == "75"
                 and m["mechanism"] in ("day", "panel_day")]
    assert len(principal) == 60
    def average_of(key, decimals=2):
        return val(math.fsum(float(m[key]) for m in principal) / 60, decimals)
    note("Principal stress test (60 masks at 75% day or panel-day deletion). "
         f"Raw records removed {average_of('raw_removed_pct')}%, nodes lost {average_of('nodes_lost_pct')}%, "
         f"patients with any node change {average_of('patients_affected_pct')}%, "
         f"value change only {average_of('patients_value_only_pct')}%, mean R {average_of('mean_R_after', 3)}.")

if __name__ == "__main__":
    validate()
    assert len(panels) == 101 and len(pages) == 12
    rendered = "\n".join(lines).rstrip() + "\n"
    if sys.argv[1:] == ["--check"]:
        archived = D / "Supplementary_tables.md"
        if archived.read_text(encoding="utf-8") != rendered:
            raise SystemExit("Rendered tables differ from the archived version.")
        print("S1-S12 checked: 101 panels match the archived report.")
    elif len(sys.argv) == 1:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_text(rendered, encoding="utf-8")
        print("Created", OUTPUT)
    else:
        raise SystemExit("Usage: python analysis/supplement_tables.py [--check]")
