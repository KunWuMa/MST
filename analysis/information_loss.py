"""Table S12. Run after evaluate.py on authorized local inputs. No model fitting."""
import json
from pathlib import Path

import core as c
import numpy as np
import pandas as pd

SITES = ("development", "test", "hospital")
KINDS = ("random_timestamp", "day", "panel_day")


class Capture:
    """Let the original evaluation function supply its own raw-row mask."""
    def __init__(self, raw):
        self.raw = raw

    def __getattr__(self, name):
        return getattr(self.raw, name)

    def data(self, keep, available=None):
        self.keep = keep.copy()
        return self.raw.data(keep, available=available)


def summarize(site, archive):
    raw = c.raw_read(site)
    proxy = Capture(raw)
    base = raw.data()
    n = raw.n
    assert len(set(base["patient_id"])) == n
    valid = base["mask"].astype(bool)
    r0 = c.availability(base)
    assert raw.first.shape == raw.time.shape
    assert np.array_equal(raw.first, raw.kfirst[raw.rowkey])
    # Check that the raw cache contains only records eligible for natural inputs.
    day = (raw.av - raw.start[raw.i]) // raw.day_ns
    assert ((day >= 0) & (day < 3) & (raw.av < raw.lm[raw.i]) &
            (raw.time < raw.start[raw.i] + (day+1)*raw.day_ns)).all()
    assert np.array_equal(valid.any(1).sum(1), np.isfinite(base["first"][:, 2:]).sum(1))
    reps = c.CONTEXTS[:-1] if site == "development" else ["final"]
    cache = []
    for label in reps:
        meta = json.loads((c.P / f"{site}_{label}_metadata.json").read_text(encoding="utf8"))
        ix = np.asarray(meta["index"])
        assert np.array_equal(base["case_id"][ix], np.array(meta["case_id"], str))
        lookup = {s["name"]: j for j, s in enumerate(meta["scenarios"])}
        rs = np.load(c.P / f"{site}_{label}_availability.npy", mmap_mode="r")
        assert np.array_equal(rs[lookup["natural"]], r0[ix].astype("f"))
        cache.append((ix, lookup, rs))
    assert np.all(np.bincount(np.concatenate([z[0] for z in cache]), minlength=n)
                  == (2 if site == "development" else 1))
    ref = archive[archive.site == site].set_index("scenario")
    assert int(ref.loc["natural", "available_cells"]) == valid.sum()
    rows = []
    for kind in KINDS:
        for rep in range(30):
            previous = np.zeros(len(raw.time), bool)
            for q in (0.25, 0.50, 0.75):
                name = f"{kind}_{q}_{rep}"
                d = c.evaluation_deletion(proxy, kind, q, rep)
                removed = ~proxy.keep
                assert not (previous & ~removed).any()
                previous = removed
                assert not removed[raw.first].any()
                assert np.array_equal(base["first"], d["first"], equal_nan=True)
                after = d["mask"].astype(bool)
                assert not (after & ~valid).any()
                assert np.array_equal(after.any(1), valid.any(1))
                lost = valid & ~after
                changed = after & (base["values"] != d["values"])
                drop = lost.any((1, 2))
                value = changed.any((1, 2))
                affected = drop | value
                raw_hit = np.bincount(raw.i[removed], minlength=n) > 0
                assert np.all(~affected | raw_hit)
                r = c.availability(d)
                assert (r <= r0).all()
                assert np.array_equal(drop, r < r0)
                for ix, lookup, rs in cache:
                    assert np.array_equal(rs[lookup[name]], r[ix].astype("f")), name
                old = ref.loc[name]
                assert int(old.available_cells) == after.sum()
                assert int(old.R_zero_n) == (r == 0).sum()
                assert int(old.raw_sequence_unchanged_n) == (~affected).sum(), name
                rows.append(dict(
                    site=site, mechanism=kind, nominal_pct=int(q*100), mask=rep,
                    n=n, raw_n=len(removed), protected_n=raw.first.sum(), nodes_n=valid.sum(),
                    raw_removed_n=removed.sum(), nodes_lost_n=lost.sum(), nodes_changed_n=changed.sum(),
                    raw_removed_pct=100*removed.mean(), nodes_lost_pct=100*lost.sum()/valid.sum(),
                    patients_raw_pct=100*raw_hit.mean(), patients_lost_pct=100*drop.mean(),
                    patients_changed_value_pct=100*value.mean(), patients_value_only_pct=100*(value & ~drop).mean(),
                    patients_affected_pct=100*affected.mean(), mean_R_natural=r0.mean(), mean_R_after=r.mean()))
        print(site, kind, "checked", flush=True)
    return pd.DataFrame(rows)


def main():
    out = c.ROOT / "supplement"
    out.mkdir(exist_ok=True, parents=True)
    archive = pd.read_csv(c.RESULT / "Table_input_scenario_availability.csv")
    df = pd.concat([summarize(s, archive) for s in SITES], ignore_index=True)
    by = ["site", "mechanism", "nominal_pct"]
    assert len(df) == 810 and not df.duplicated(by+["mask"]).any()
    assert df.groupby(by).size().eq(30).all()
    summary = df.drop(columns="mask").groupby(by, sort=False, as_index=False).mean()
    for key in ["n", "raw_n", "protected_n", "nodes_n"]:
        summary[key] = summary[key].astype(int)
    assert len(summary) == 27 and not summary.isna().any().any()
    df.to_csv(out / "S12_mask_aggregates.csv", index=False)
    summary.to_csv(out / "TableS12_information_loss.csv", index=False)
    print("Verified 810 masks and 27 summaries.")


if __name__ == "__main__":
    main()
