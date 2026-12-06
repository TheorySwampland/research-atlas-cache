"""Bring the measured four-window signal back to each original periodic model."""

import argparse
import csv
import gzip
import json
import math
from pathlib import Path
from statistics import fmean

HERE = Path(__file__).resolve().parent
CHAINS = HERE.parent / "output" / "replica-mean.tsv"
GROUPS = ("native", "weak", "tuned")
FIELDS = ("Cpoint", "F4point", "V", "C", "F4")


def save_chain_means():
    rows = []
    for length in (8, 16, 32):
        directory = HERE.parent / "output" / "raw" / "lift" / str(length)
        for group in GROUPS:
            paths = sorted(directory.glob(group + "-[0-9][0-9].csv.gz"))
            if len(paths) != 10:
                raise ValueError(f"Expected 10 validation replicas for {length}, {group}")
            for path in paths:
                with gzip.open(path, "rt") as stream:
                    data = list(csv.DictReader(stream))
                if len(data) != 4096:
                    raise ValueError(f"Incomplete validation replica {path}")
                row = [fmean(float(record[key]) for record in data) for key in FIELDS]
                rows.append([length, group, path.name.split("-")[1][:2], len(data), *row])
    with CHAINS.open("w", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(("L", "group", "replica", "kept", *FIELDS))
        writer.writerows(rows)


def four_log(c, f):
    return (math.log1p(6*c+f) + 3*math.log1p(-2*c+f) - 4*math.log1p(-f)) / 8


def metrics(means):
    native, weak, tuned = (means[group] for group in GROUPS)
    result = {}
    for probe, ci, fi, unit in (("window", 3, 4, native[2]**2),
                                ("point", 0, 1, native[0]**2)):
        c0, cm, ct = native[ci], weak[ci], tuned[ci]
        fm, ft = weak[fi], tuned[fi]
        bound = (3*cm**2 - ft)/unit
        out = {"bound": bound, "weak_C_over_native_C": cm/c0, "tuned_C_over_native_C": ct/c0,
               "tuned_minus_bound": 3*(ct**2-cm**2)/unit,
               "weak_minus_bound": (ft-fm)/unit}
        for group, row in means.items():
            c, f = row[ci], row[fi]
            k = 3*c*c - f
            g = four_log(c, f)
            out[group + "_signal"] = k/unit
            out[group + "_signal_over_own_C2"] = k/c**2
            out[group + "_log_four"] = g
            out[group + "_wick_log_gap"] = (four_log(c, 3*c**2) - g)/unit
        result.update({probe + "_" + k: v for k,v in out.items()})
    return result


def chain_mean(rows):
    return [fmean(column) for column in zip(*rows)]


def evaluate(groups):
    means = {group:chain_mean(rows) for group,rows in groups.items()}
    center = metrics(means)
    variances = dict.fromkeys(center, 0.0)
    for group, rows in groups.items():
        n = len(rows)
        omissions = [metrics(dict(means, **{group: chain_mean(rows[:i]+rows[i+1:])}))
                     for i in range(n)]
        for key in center:
            values = [sample[key] for sample in omissions]
            avg = fmean(values)
            variances[key] += (n-1)/n * sum((v-avg)**2 for v in values)
    return {key:{"value": value, "se": math.sqrt(variances[key])} for key,value in center.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-raw", action="store_true", help="rebuild the table of independent chain means")
    if parser.parse_args().from_raw:
        save_chain_means()
    groups = {}
    with CHAINS.open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            group = groups.setdefault(int(row["L"]), {}).setdefault(row["group"], [])
            group.append(tuple(float(row[key]) for key in FIELDS))
    result = {length:evaluate(data) for length,data in groups.items()}
    (HERE.parent / "output" / "measurement.json").write_text(json.dumps(result, indent=2) + "\n")
    for length, data in result.items():
        print(length, " ".join(f"{key}={data[key]['value']:.5f}±{data[key]['se']:.5f}"
              for key in ("window_native_signal", "window_weak_signal", "window_tuned_signal", "window_bound",
                          "window_tuned_C_over_native_C", "point_tuned_C_over_native_C")))


if __name__ == "__main__":
    main()
