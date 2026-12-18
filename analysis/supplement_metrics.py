"""Compute aggregate supplement results from trusted, locally fitted models.

Run after predict_new.py and calibration_uncertainty.py. Nothing from work/
is automatically copied to the public results directory.
"""
from pathlib import Path

import revision_common as rc
import joblib
import numpy as np
import pandas as pd
from scipy.special import expit, logit
from bootstrap_tools import resample_weights
from evaluate import make_scenario, score

EXTRA = ["CleanClean", "SparseOnly", "StructuredAug"]
ALL = rc.MODELS + EXTRA
OUT = rc.ROOT / "supplement"
CONTRASTS = [
    ("Aug", "Plain"), ("CleanClean", "Plain"), ("SparseOnly", "Aug"),
    ("StructuredAug", "Aug"), ("AdaptiveFusion", "FixedFusion"), ("Aug", "Spline"),
]


def assemble(site):
    """Align original predictions by evaluation row within each OOF repeat."""
    if not rc.SC:
        raise FileNotFoundError("Run the authorized evaluation pipeline first.")
    base, y = rc.load_site(site)
    n, repeats = len(y), len(base)
    source = rc.load(rc.c.P / "test_final_metadata.json")["scenarios"]
    ti = [i for i, z in enumerate(source) if z["kind"] == "random_timestamp"]
    scenarios = rc.SC + [source[i] for i in ti]
    assert len(ti) == 90 and len(scenarios) == 273 and len(rc.STRESS) == 60
    assert [z["q"] for z in rc.SC[-2:]] == [1, 2]
    a = np.full((repeats, len(scenarios), n, len(ALL)), np.nan, "f")
    a[:, :len(rc.SC), :, :9] = base
    pi = np.full((repeats, n), np.nan)
    labels = rc.CONTEXTS[:-1] if repeats == 2 else ["final"]
    contexts = []
    for label in labels:
        meta = rc.load(rc.c.P / f"{site}_{label}_metadata.json")
        ix = np.array(meta["index"])
        r = int(label[6]) if repeats == 2 else 0
        expected = rc.split(label)["evaluation"] if repeats == 2 else np.arange(n)
        assert np.array_equal(ix, expected) and np.isnan(pi[r, ix]).all()
        assert np.array_equal(meta["y"], y[ix])
        pi[r, ix] = meta["source_pi"]
        old = np.load(rc.c.P / f"{site}_{label}_predictions.npy", mmap_mode="r")
        assert [meta["scenarios"][i] for i in rc.SCIX + ti] == scenarios
        for j, model in enumerate(EXTRA, 9):
            a[r, :, :, j][:, ix] = old[rc.SCIX + ti, :, rc.c.MODELS.index(model)]
        for j, model in enumerate(rc.MODELS[:7]):
            a[r, len(rc.SC):, :, j][:, ix] = old[ti, :, rc.c.MODELS.index(model)]
        contexts.append((label, r, ix))

    # Use the original shared masks. The two augmented summary models did
    # not have timestamp-level predictions in the primary evaluation cache.
    raw = rc.c.raw_read(site)
    models = {k: joblib.load(rc.P / k / "summary_aug.joblib") for k in labels}
    checks = [0, rc.STRESS[0], rc.STRESS[-1]]
    for i in checks + list(range(len(rc.SC), len(scenarios))):
        d = make_scenario(raw, scenarios[i], None, None)
        for label, r, ix in contexts:
            v = rc.predict_aug(models[label], rc.c.subset(d, ix)).astype("f")
            if i in checks:
                np.testing.assert_allclose(v, a[r, i, ix, 7:9], atol=1e-7, rtol=1e-5)
            else:
                a[r, i, ix, 7:9] = v
    assert np.isfinite(a).all() and np.isfinite(pi).all()
    return a, y, pi, scenarios


def metrics(site, a, y, pi, scenarios):
    """Fit calibration separately in each repetition and mask before averaging."""
    rows = []
    for j, model in enumerate(ALL):
        for i, z in enumerate(scenarios):
            kind, q = z["kind"], z["q"]
            cond = "natural" if kind == "natural" else kind + str(int(q * 100))
            for r in range(len(a)):
                stats = score(y, a[r, i, :, j].astype(float), pi[r], True)
                row = dict(site=site, cond=cond, model=model, q=q, **stats)
                rows.append(row)
                if i in rc.STRESS:
                    rows.append(dict(row, cond="structured75"))
                    if kind == "panel_day" and z["rep"] == 0:
                        rows.append(dict(row, cond="fixed"))
    frame = pd.DataFrame(rows)
    assert not frame.isna().any().any()
    return frame.groupby(["site", "cond", "model"], as_index=False).mean(numeric_only=True)


def slopes(y, p, weights):
    """Weighted two-parameter logistic calibration, bounded Newton steps."""
    x = logit(np.clip(p, 1e-6, 1 - 1e-6))
    out = []
    for start in range(0, len(weights), 100):
        w = weights[start:start+100].astype(float)
        a, b = np.zeros(len(w)), np.ones(len(w))
        u, v = w @ y, w @ (x*y)
        for _ in range(60):
            prob = expit(a[:, None] + b[:, None]*x)
            f = w*prob
            h = f*(1-prob)
            r, s = u-f.sum(1), v-f@x
            aa, ab, bb = h.sum(1), h@x, h@(x*x)
            det = aa*bb - ab**2
            det[det <= 1e-15] = np.nan
            da, db = (bb*r - ab*s)/det, (aa*s - ab*r)/det
            norm = np.maximum(abs(da), abs(db))
            step = np.minimum(1, 5/np.maximum(norm, 1e-10))
            a += step*da
            b += step*db
            if np.nanmax(norm) < 1e-7:
                break
        b[(norm > 1e-7) | (u == 0) | (u == len(y))] = np.nan
        out.extend(b)
    return np.array(out)


def bounds(z):
    # Row zero has unit multiplicities and gives the original estimate.
    return z[0], *np.nanquantile(z[1:], [.025, .975]), int(np.isfinite(z[1:]).sum())


def uncertainty(site, a, y, old):
    w = resample_weights(len(y)).astype(float)
    ci, paired = [], []
    for j, model in enumerate(rc.MODELS):
        prev = old[(old.site == site) & (old.condition == "natural") &
                   (old.model == model) & (old.metric == "calibration_slope")]
        if len(prev):
            est, lo, hi, valid = prev.iloc[0][["point", "low", "high", "valid_bootstrap"]]
        else:
            vals = [slopes(y, p.astype(float), w) for p in a[:, 0, :, j]]
            est, lo, hi, valid = bounds(np.mean(vals, axis=0))
        ci.append(dict(site=site, model=model, slope=est, low=lo, high=hi, valid=valid))

    for condition, ix in [("natural", [0]), ("structured75", rc.STRESS),
                          ("latency1", [len(rc.SC)-2]), ("latency2", [len(rc.SC)-1])]:
        errors = ((a[:, ix].astype(float) - y[None, None, :, None])**2).mean((0, 1))
        for left, right in CONTRASTS:
            delta = errors[:, ALL.index(left)] - errors[:, ALL.index(right)]
            est, lo, hi, valid = bounds(w @ delta / len(y))
            assert valid == rc.B
            paired.append(dict(site=site, condition=condition, comparison=left+" - "+right,
                               estimate=est, low=lo, high=hi))
    return pd.DataFrame(ci), pd.DataFrame(paired)


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    old = pd.read_csv(rc.EXP / "results/Table_E6_calibration_uncertainty.csv")
    tables, intervals, pairs = [], [], []
    for site in rc.SITES:
        print("Scoring", site, flush=True)
        a, y, pi, scenarios = assemble(site)
        tables.append(metrics(site, a, y, pi, scenarios))
        ci, contrasts = uncertainty(site, a, y, old)
        intervals.append(ci)
        pairs.append(contrasts)
        del a
    for frames, count, name in [(tables, 504, "metrics"), (intervals, 27, "slopes"),
                                (pairs, 72, "paired_Brier")]:
        frame = pd.concat(frames, ignore_index=True)
        assert len(frame) == count and not frame.isna().any().any()
        frame.to_csv(OUT / f"Supplement_{name}.csv", index=False)
    print("Aggregate results written to work/supplement/")


if __name__ == "__main__":
    main()
