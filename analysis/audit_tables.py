"""Reconcile the published CSVs without access to any participant data.

For a new replay of the frozen thresholds and patient-level eligibility,
see audit_predictions.py. The exported summaries cannot replace that step.
"""
from pathlib import Path
import math
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
checks = {}


def read(name):
    return pd.read_csv(R / (name+".csv"), float_precision="round_trip")


def index(name, cols):
    return read(name).set_index(cols, verify_integrity=True)


def verify(tag, a, b, tol=1e-10):
    error = abs(a-b)
    if not math.isfinite(error) or error > tol:
        raise ValueError((tag, a, b, error))
    q = checks.setdefault(tag, [0, 0.])
    q[0] += 1
    q[1] = max(q[1], error)


def audit():
    tab = index("Supplement_metrics", ["site","cond","model"])
    natural = index("Table_model_natural", ["site","model"])
    strata = read("Table_native_R_stratified")
    for key, group in strata[strata.condition=="natural"].groupby(["site","model"]):
        assert len(group)==3
        verify("S11 counts", group.n.sum(), natural.at[key,"n"])
        verify("S11 weighted Brier", (group.Brier*group.n).sum()/group.n.sum(), natural.at[key,"Brier"])

    for (site,cond,model), row in tab.iterrows():
        if cond != "structured75":
            continue
        for key in ["Brier","AUROC","AUPRC","calibration_slope","calibration_intercept",
                    "calibration_in_the_large","observed_expected","BSS"]:
            mean = sum(tab.at[(site,c,model),key] for c in ["day75","panel_day75"])/2
            verify("S2-S7 two 30-mask means", mean, row[key])

    controls = index("TableS2_recurrent_controls",["site","model"])
    for row in read("Table_paired_patient_bootstrap").itertuples():
        a,b = row.comparison.split(" - ")
        delta = controls.at[(row.site,a),"mean_Brier"] - controls.at[(row.site,b),"mean_Brier"]
        verify("S5 ablation contrasts", delta, row.difference)
    for row in read("Table_augmented_and_fusion_paired").itertuples():
        if row.metric not in ("Brier","Brier_degradation"):
            continue
        a,b = row.comparison.split(" - ")
        def delta(cond):
            return tab.at[(row.site,cond,a),"Brier"]-tab.at[(row.site,cond,b),"Brier"]
        value = delta(row.condition)
        if row.metric=="Brier_degradation":
            value -= delta("natural")
        verify("S5-S6 paired Brier and degradation", value, row.estimate)
    for row in read("Supplement_paired_Brier").itertuples():
        cond = {"latency1":"latency100","latency2":"latency200"}.get(row.condition,row.condition)
        a,b = row.comparison.split(" - ")
        verify("S6 additional paired Brier",
               tab.at[(row.site,cond,a),"Brier"]-tab.at[(row.site,cond,b),"Brier"],row.estimate)

    intervals = read("TableS3_figure5")
    gate = index("Table_gate_performance",["site","condition","minimum_K","model"])
    assert len(intervals)==72
    for row in intervals.itertuples():
        key = (row.site,row.condition,row.minimum_K,row.model)
        verify("S3 coverage",row.retained_n/row.eligible_n,row.prediction_coverage)
        verify("S3 deaths",row.retained_deaths+row.rejected_deaths,row.eligible_deaths)
        if row.minimum_K:
            for v in ["Brier","AUROC"]:
                for suffix in ["","_low","_high"]:
                    verify("S3 conditional results",getattr(row,v+suffix),gate.at[key,v+suffix])
        else:
            c = "latency100" if row.condition=="latency_1d" else "latency200"
            for v in ["Brier","AUROC"]:
                verify("S3-S8 ungated",getattr(row,v),tab.at[(row.site,c,row.model),v])

    threshold = index("Table_strict_source_thresholds",["context","burden_target","model"])
    assert len(threshold)==126
    for context,b,m in threshold.index:
        if b == .1:
            assert threshold.at[(context,b,m),"threshold"] >= threshold.at[(context,.2,m),"threshold"]
    alerts = read("Table_frozen_alerts")
    strict = alerts[alerts.policy=="strict_calibration"]
    assert len(strict)==216
    for row in strict.itertuples():
        verify("S9 alert counts",row.alert_rate*row.n,row.deaths_flagged+row.false_alerts)
        verify("S9 sensitivity",row.deaths_flagged/row.deaths,row.death_sensitivity)
    matched = index("Table_matched_burden",["site","condition","nominal_burden","model"])
    for (s,c,b,m),row in matched.iterrows():
        verify("S10 exact budgets", math.floor(b*row.n+.5),row.alerts)
        verify("S10 counts", row.deaths_flagged+row.false_alerts,row.alerts)
        verify("S10 sensitivity",row.deaths_flagged/row.deaths,row.death_sensitivity)
    for row in read("Table_matched_burden_paired").itertuples():
        a,b = row.comparison.split(" - ")
        def value(m):
            return matched.at[(row.site,row.condition,row.burden,m),row.metric]
        verify("S10 paired differences",value(a)-value(b),row.estimate)
    return pd.DataFrame([(k,*v) for k,v in checks.items()],columns=["check","comparisons","max_abs_error"])


if __name__=="__main__":
    result = audit()
    folder = ROOT / "work" / "audit"
    folder.mkdir(exist_ok=True,parents=True)
    result.to_csv(folder/"public_checks.csv",index=False)
    print(result.to_string(index=False))
    print("Aggregate checks passed. Replaying individual alert decisions requires authorized inputs.")
