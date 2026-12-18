"""Patient-level audit of Tables S2-S3, S5-S7, S9-S11. Requires authorized caches.

Run after the evaluation pipeline, using only trusted local inputs. No records
or predictions are exported. Assertions are part of the audit. Do not use -O.
"""
import json
from pathlib import Path
import revision_common as rc
from bootstrap_tools import ranked_stats, resample_weights, tie_order
import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

RESULTS = Path(__file__).resolve().parents[1] / "results"
OUT = rc.ROOT / "audit"
MODELS = rc.MODELS
FIG5 = ["Spline", "Summary_LR_Aug", "Aug", "AdaptiveFusion"]
CHECKS = {}
GATES, STRATA = [], []


def source(name):
    return pd.read_csv(RESULTS / (name + ".csv"), float_precision="round_trip")


def table(name, keys):
    z = source(name).set_index(keys)
    assert z.index.is_unique
    return z


def check(label, a, b, tol=1e-10):
    delta = float(np.max(np.abs(np.asarray(a, float) - np.asarray(b, float))))
    assert np.isfinite(delta) and delta <= tol, (label, delta)
    entry = CHECKS.setdefault(label, {"comparisons": 0, "max_abs_error": 0.})
    entry["comparisons"] += int(np.size(a))
    entry["max_abs_error"] = max(entry["max_abs_error"], delta)


def limits(z):
    return np.array([z[0], *np.nanquantile(z[1:], [.025, .975])])


def triple(row, key):
    return row[[key, key+"_low", key+"_high"]].to_numpy(float)


def gates(site, p, y):
    """Check archived K from raw report times. Rebuild retained-set intervals."""
    gate = table("Table_gate_performance", ["site", "condition", "minimum_K", "model"])
    full = table("Table_full_delay_models", ["site", "model"])
    k = np.load(rc.P / (site + "_K.npy"))
    raw = rc.c.raw_read(site)
    order = tie_order(site)
    for days in [1, 2]:
        cond = f"latency_{days}d"
        i = next(i for i,z in enumerate(rc.SC) if z["name"] == cond)
        d = raw.data(available=raw.av + days*raw.day_ns)
        observed = d["mask"].any(axis=1).sum(axis=1)
        check("S3 K", observed, k[i], 0)
        for threshold in [0, 4, 6]:
            ix = observed >= threshold
            yy = y[ix]
            n, e = len(yy), int(yy.sum())
            weights = resample_weights(n, 20266204)
            for model in FIG5:
                v = p[:, i, :, MODELS.index(model)][:, ix].astype(float)
                err = ((v - yy)**2).mean(axis=0)
                bs = weights @ err / n
                ranks = np.mean([ranked_stats(yy, row, weights, order[ix])[:, 0]
                                 for row in v], axis=0)
                check("S3 direct AUROC", ranks[0], np.mean([roc_auc_score(yy,row) for row in v]))
                check("S3 direct Brier", bs[0], err.mean())
                record = dict(site=site, condition=cond, minimum_K=threshold, model=model,
                              eligible_n=len(y), eligible_deaths=int(y.sum()), retained_n=n,
                              retained_deaths=e, rejected_deaths=int(y.sum())-e, prediction_coverage=n/len(y))
                for key, dist in [("Brier", bs), ("AUROC", ranks)]:
                    est, lo, hi = limits(dist)
                    record.update({key:est, key+"_low":lo, key+"_high":hi,
                                   key+"_valid":int(np.isfinite(dist[1:]).sum())})
                    if threshold:
                        z = gate.loc[site,cond,threshold,model]
                        check("S3 conditional estimates and intervals", [est,lo,hi], triple(z,key))
                        check("S3 coverage", [n,e,int(y.sum())-e,n/len(y)],
                              [z.retained_n,z.retained_deaths,z.rejected_deaths,z.prediction_coverage])
                    elif days == 2:
                        check("Figure 5 ungated", est, full.loc[(site,model),key])
                GATES.append(record)


def stratified(site, p, y):
    groups = table("Table_native_R_stratified", ["site","condition","model","group"])
    natural = table("Table_model_natural", ["site","model"])
    R = rc.c.availability(rc.c.load_data(site))
    for j,model in enumerate(MODELS):
        error = ((p[:,0,:,j].astype(float)-y)**2).mean(0)
        weighted, n = 0., 0
        for label,mask in [("R=0",R==0),("0<R<=0.5",(R>0)&(R<=.5)),("R>0.5",R>.5)]:
            z = groups.loc[site,"natural",model,label]
            check("S11 strata", [mask.sum(),y[mask].sum(),error[mask].mean()], [z.n,z.deaths,z.Brier])
            weighted += z.n*z.Brier
            n += z.n
        assert n == len(y)
        overall = natural.loc[(site,model),"Brier"]
        check("S11 weighted vs overall", weighted/n, overall)
        check("S11 direct vs overall", error.mean(), overall)
        STRATA.append(dict(site=site, model=model, n=n, weighted_Brier=weighted/n,
                           overall_Brier=overall, absolute_error=abs(weighted/n-overall)))


def calibration_and_brier(site, p, y):
    t = table("Supplement_metrics", ["site","cond","model"])
    pi = np.full((len(p),len(y)),np.nan)
    for label in rc.CONTEXTS[:-1] if site=="development" else ["final"]:
        z = rc.load(rc.c.P / f"{site}_{label}_metadata.json")
        pi[int(label[6]) if site=="development" else 0,z["index"]] = z["source_pi"]
    assert np.isfinite(pi).all() and len(rc.STRESS)==60
    keys = ["Brier","BSS","AUROC","AUPRC","calibration_slope","calibration_in_the_large",
            "calibration_intercept","observed_expected"]
    for j,model in enumerate(MODELS):
        rows = []
        for i in rc.STRESS:
            values = [rc.score(y,p[r,i,:,j].astype(float),pi[r],True) for r in range(len(p))]
            a = np.mean([[v[k] for k in keys] for v in values],axis=0)
            rows.append(a)
            if rc.SC[i]["kind"]=="panel_day" and rc.SC[i]["rep"]==0:
                check("S2 fixed mask",a,t.loc[(site,"fixed",model),keys])
        check("S2 60 masks",np.mean(rows,axis=0),t.loc[(site,"structured75",model),keys])
        for kind in ["day","panel_day"]:
            select=[z for z,i in zip(rows,rc.STRESS) if rc.SC[i]["kind"]==kind]
            assert len(select)==30
            check("S7 30 masks",np.mean(select,axis=0),t.loc[(site,kind+"75",model),keys])
    # Independent recovery of the three extra recurrent controls for S5.
    for model in ["CleanClean","SparseOnly","StructuredAug","Shrink50"]:
        for cond,indices in [("natural",[0]),("structured75",rc.STRESS)]:
            sums = 0.
            for label in rc.CONTEXTS[:-1] if site=="development" else ["final"]:
                z = rc.load(rc.c.P / f"{site}_{label}_metadata.json")
                arr = np.load(rc.c.P / f"{site}_{label}_predictions.npy",mmap_mode="r")
                v = arr[[rc.SCIX[i] for i in indices],:,rc.c.MODELS.index(model)].astype(float)
                sums += ((v-y[z["index"]])**2).sum()
            score = sums/(len(indices)*len(y)*len(p))
            if model != "Shrink50":
                check("S5 control Brier",score,t.loc[(site,cond,model),"Brier"])
            elif cond=="structured75":
                z = table("Table_paired_patient_bootstrap",["site","comparison"])
                check("S5 shrinkage",t.loc[(site,cond,"Aug"),"Brier"]-score,
                      z.loc[(site,"Aug - Shrink50"),"difference"])


def alerts(site, p, y):
    th = table("Table_strict_source_thresholds", ["context","burden_target","model"])
    f = source("Table_frozen_alerts")
    f = f[f.policy=="strict_calibration"].set_index(["site","condition","burden_target","model"])
    w = resample_weights(len(y),20266203).astype(float)
    ev = w@y
    for burden in [.1,.2]:
        cutoff = np.full((len(p),len(y),len(MODELS)), np.nan)
        for label in rc.CONTEXTS[:-1] if site=="development" else ["final"]:
            holdout = np.load(rc.P / label / "source_calibration_predictions.npz")
            assert list(holdout["models"]) == MODELS
            assert np.array_equal(holdout["indices"],rc.split(label)["calibration"])
            q = np.quantile(holdout["predictions"],1-burden,axis=0)
            reported = [th.loc[(label,burden,m),"threshold"] for m in MODELS]
            check("S9g thresholds",q,reported,2e-15)
            ix = rc.split(label)["evaluation"] if site=="development" else np.arange(len(y))
            if site=="development":
                assert not np.intersect1d(ix,holdout["indices"]).size
            cutoff[int(label[6]) if site=="development" else 0,ix] = reported
        assert np.isfinite(cutoff).all()
        baseline = p[:,0]>=cutoff
        for cond,ix in [("natural",[0]),("structured75",rc.STRESS),
                        ("latency1",[len(rc.SC)-2]),("latency2",[len(rc.SC)-1])]:
            h = p[:,ix] >= cutoff[:,None]
            hit = h.mean(axis=(0,1))
            tp = w@(hit*y[:,None])
            fp = w@(hit*(1-y[:,None]))
            flip = w@(h!=baseline[:,None]).mean((0,1))/len(y)
            sen = np.divide(tp,ev[:,None],out=np.full_like(tp,np.nan),where=ev[:,None]>0)
            for j,m in enumerate(MODELS):
                row = f.loc[site,cond,burden,m]
                for key,x in [("deaths_flagged",tp),("false_alerts",fp),("alert_rate",(tp+fp)/len(y)),
                              ("alert_flip_rate",flip),("death_sensitivity",sen)]:
                    check("S9 reconstructed alerts and intervals",limits(x[:,j]),triple(row,key))


def matched(site, p, y):
    b = table("Table_matched_burden",["site","condition","model","nominal_burden"])
    pair = table("Table_matched_burden_paired",["site","condition","comparison","metric","burden"])
    cached = np.load(rc.P / (site+"_joint_bootstrap.npz"))
    assert list(cached["models"])==MODELS
    e = cached["events"]
    order = tie_order(site)
    budgets = [.05,.1,.15,.2,.25,.3]
    ks = np.floor(len(y)*np.array(budgets)+.5).astype(int)
    for ci,(cond,ix) in enumerate([("natural",[0]),("structured75",rc.STRESS)]):
        tp = cached["ranking"][ci,:,:,2:]
        for j,m in enumerate(MODELS):
            detected = np.mean([np.cumsum(y[np.lexsort((order,-r))])[ks-1]
                                for r in p[:,ix,:,j].reshape(-1,len(y))],axis=0)
            check("S10 direct top-k",detected,tp[j,0])
            for u,budget in enumerate(budgets):
                row=b.loc[site,cond,m,budget]
                check("S10 alert count", [row.alerts,row.actual_burden], [ks[u],ks[u]/len(y)])
                hits = tp[j,:,u]
                sen = np.divide(hits,e,out=np.full_like(hits,np.nan),where=e>0)
                for key,x in [("deaths_flagged",hits),("false_alerts",ks[u]-hits),("death_sensitivity",sen)]:
                    check("S10 matched estimates and intervals",limits(x),triple(row,key))
        for a,z in rc.selected_comparisons():
            diff = tp[MODELS.index(a)]-tp[MODELS.index(z)]
            for u,budget in enumerate(budgets):
                delta = diff[:,u]
                sen = np.divide(delta,e,out=np.full_like(delta,np.nan),where=e>0)
                for key,x in [("deaths_flagged",delta),("death_sensitivity",sen)]:
                    row=pair.loc[site,cond,a+" - "+z,key,budget]
                    check("S10 paired estimates and intervals",limits(x),triple(row,"estimate") if "estimate_low" in row else row[["estimate","low","high"]])


def main():
    OUT.mkdir(exist_ok=True,parents=True)
    for site in rc.SITES:
        p,y = rc.load_site(site)
        for fn in [gates, stratified, calibration_and_brier, alerts, matched]:
            print(site,fn.__name__,flush=True)
            fn(site,p,y)
    assert len(GATES)==72 and len(STRATA)==27
    pd.DataFrame(GATES).to_csv(OUT/"TableS3_figure5.csv",index=False)
    pd.DataFrame(STRATA).to_csv(OUT/"Audit_S11_weighted.csv",index=False)
    pd.DataFrame.from_dict(CHECKS,orient="index").rename_axis("check").to_csv(OUT/"Audit_checks.csv")
    print("All controlled-input checks passed.")


if __name__=="__main__":
    main()
