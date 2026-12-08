# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Exactly enumerate original endpoint pairs in the full-cluster incidence screen."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from importlib import import_module
import json
import subprocess
from time import monotonic

import numpy as np


probe = import_module("native-front-port-probe-run")
replay, base, OUTPUT = probe.replay, probe.base, probe.OUTPUT
INCIDENCE = OUTPUT / "native-port-incidence-result.json"
CRITERIA = ("any_two_B", "same_birth_layer", "only_same_birth_layer", "different_birth_layers",
            "different_birth_layers_without_direct", "same_birth_layer_without_direct",
            "different_birth_layers_p_.1_to_.9", "any_two_B_without_direct")
KINDS = ("wide_distinct", "wide_any")
TYPES = ("endpoint_pairs", "mass", "hard_gain", "soft_gain")
SCORES = tuple(f"{k}_{c}_{t}" for k in KINDS for c in CRITERIA for t in TYPES[1:])


def measure(binary, L, archive, source, prior, screen, columns, inventory, timeout):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    reference = np.fromfile(OUTPUT / screen["raw"], dtype="=f8").reshape(3 * reports, -1)
    cluster_counts = reference[:, columns.index("wide_ge2_eligible_clusters")]
    eligible_rows = np.flatnonzero(cluster_counts)
    if not eligible_rows.size:
        return {"group": group, "reports_per_pair": reports, "rows": [], "enumerated_pairs": 0,
                "counts": {f"{k}_{c}": 0 for k in KINDS for c in CRITERIA},
                "scores_by_pair": {s: [0., 0., 0.] for s in SCORES}, "recolor_variance_by_pair": {s: [0., 0., 0.] for s in SCORES}}
    mode = "inventory" if inventory else "exact"
    raw = binary.parent / f"R{L // 2}-group{group:02d}-eligible-{mode}.bin"
    selected_plan = raw.with_suffix(".plan")
    if not raw.is_file():
        plan = (OUTPUT / prior["plan"]).read_text().splitlines()
        if int(plan[0]) != len(reference) or len(plan) != len(reference) + 1:
            raise ValueError("original four-window plan does not match the incidence data")
        selected_plan.write_text(f"{len(eligible_rows)}\n" + "\n".join(plan[i + 1] for i in eligible_rows) + "\n")
        pending = raw.with_suffix(".bin.pending")
        command = (binary, L, archive["burn_per_chain"], archive["retained_per_chain"], *(c["SW"] for c in source["chains"]),
                   0, -2 if inventory else -1, selected_plan, pending)
        subprocess.run(list(map(str, command)), check=True, timeout=timeout)
        pending.replace(raw)
    data = np.fromfile(raw, dtype="=f8")
    if not np.isfinite(data).all():
        raise ValueError("nonfinite exhaustive raw record")
    size = len(KINDS) * len(CRITERIA) * len(TYPES)
    totals = {s: np.zeros(3) for s in SCORES}
    conditions = {f"{k}_{c}": 0 for k in KINDS for c in CRITERIA}
    record, offset, number_pairs = [], 0, 0
    for r in eligible_rows:
        archive_row = reference[r]
        pair, row = divmod(int(r), reports)
        head = data[offset:offset + 11]
        offset += 11
        if (not np.array_equal(head[:8], archive_row[:8]) or not np.isclose(head[9], archive_row[columns.index("Q0")], rtol=2e-13, atol=2e-14)
                or head[10] != cluster_counts[r]):
            raise ValueError("archive headers, I or number of eligible clusters changed")
        clusters = []
        for _ in range(int(head[10])):
            c, g, h, sites, g_mass, h_mass = data[offset:offset + 6]
            offset += 6
            n = int(g * h)
            number_pairs += n
            cluster = {"representative": int(c), "g_endpoints": int(g), "h_endpoints": int(h), "component_sites": int(sites),
                       "candidate_pairs": n, "screened_mass": g_mass * h_mass,
                       "endpoint_times_component_sites": n * int(sites)}
            if not inventory:
                cube = data[offset:offset + size].reshape(len(KINDS), len(CRITERIA), len(TYPES))
                offset += size
                bridge_low, bridge_high = data[offset:offset + 2]
                offset += 2
                if np.any(cube < 0) or np.any(cube[..., 0] > n) or np.any(cube[..., 1] > cluster["screened_mass"] + 2e-13):
                    raise ValueError("exhaustive event violated endpoint or magnetic-mass bounds")
                if np.any(cube[..., 3] > cube[..., 2] + 2e-13) or np.any(cube[..., 2] > cube[..., 1] + 2e-13):
                    raise ValueError("hard or soft gains exceeded the applicable bound")
                cluster.update({"events": {}, "wide_any_multilayer_bridge_count_range": [int(bridge_low), int(bridge_high)]})
                for i, k in enumerate(KINDS):
                    for j, c_name in enumerate(CRITERIA):
                        fields = dict(zip(TYPES, cube[i, j].tolist(), strict=True))
                        fields["endpoint_pairs"] = int(fields["endpoint_pairs"])
                        event = f"{k}_{c_name}"
                        conditions[event] += fields["endpoint_pairs"]
                        for t in TYPES[1:]:
                            totals[f"{event}_{t}"][pair] += fields[t] / reports
                        cluster["events"][event] = fields
            clusters.append(cluster)
        if not np.isclose(sum(c["screened_mass"] for c in clusters), archive_row[columns.index("wide_ge2")], rtol=2e-13, atol=2e-14):
            raise ValueError("enumerated cluster mass changed from the incidence screen")
        record.append({"pair": pair + 1, "row": row, "original_ordinal": int(r), "clusters": clusters})
    if offset != len(data):
        raise ValueError("exhaustive raw record length mismatch")
    return {"group": group, "reports_per_pair": reports, "rows": record, "enumerated_pairs": number_pairs,
            "incidence_raw": screen["raw"], "raw": str(raw.relative_to(OUTPUT)), "plan": str(selected_plan.relative_to(OUTPUT)),
            "elapsed_seconds": monotonic() - start, "counts": conditions,
            "scores_by_pair": {s: totals[s].tolist() for s in SCORES}, "recolor_variance_by_pair": {s: [0., 0., 0.] for s in SCORES}}


def summarize(groups, case, inventory):
    result = {"R": case["R"], "L": case["L"], "reports": 3 * sum(g["reports_per_pair"] for g in groups),
              "retained_reports": sum(len(g["rows"]) for g in groups), "enumerated_pairs": sum(g["enumerated_pairs"] for g in groups),
              "groups": groups}
    if not inventory:
        ordinary = replay.summarize_with_archive(groups, case)
        result["W"] = ordinary["estimates"]["W"]
        result["counts"] = {s: sum(g["counts"][s] for g in groups) for s in groups[0]["counts"]}
        result["estimates"] = {s: ordinary["estimates"][f"{s}_linear_K_lower_over_W"] for s in SCORES}
        result["leave_one_group_out"] = [{"W": p["W"], **{s: 2 * p[f"{s}_over_W"] / 3 for s in SCORES}}
                                         for p in ordinary["leave_one_group_out"]]
    return result


def main(workers, timeout, inventory):
    archive, old, screen = (json.loads(p.read_text()) for p in (base.ARCHIVE, base.DESTINATION, INCIDENCE))
    chains = {(c["L"], g["group"]): g for c in archive["cases"] for g in c["raw"]}
    prescreen = {(c["L"], g["group"]): g for c in screen["cases"] for g in c["groups"]}
    binary, digest = probe.build((OUTPUT / old["cases"][0]["raw"][0]["raw"]).parent)
    start = monotonic()
    mode = "inventory" if inventory else "exact"
    destination = OUTPUT / f"native-front-port-exhaustive-{mode}-result.json"
    groups = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for case in old["cases"]:
            L = case["L"]
            for row in case["raw"]:
                key = L, row["group"]
                jobs[pool.submit(measure, binary, L, archive, chains[key], row, prescreen[key], screen["raw_columns"], inventory, timeout)] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups[L, row["group"]] = row
            for selected in row["rows"]:
                for c in selected["clusters"]:
                    print(f"R{L // 2} group {row['group']} pair 0{selected['pair']} row {selected['row']}: "
                          f"C={c['representative']} |C|={c['component_sites']} {c['g_endpoints']}×{c['h_endpoints']}="
                          f"{c['candidate_pairs']} endpoint pairs", flush=True)
    report = {"format": "native-front-port-exhaustive/1", "source_digest": digest, "mode": mode,
              "incidence_report": INCIDENCE.name, "elapsed_seconds": monotonic() - start,
              "selection": "Only the reports and full exterior components C with both positive far-window mass and two independent middle components B in the exact full-cluster incidence screen can pay the two-B observable. Enumerate every original far endpoint pair inside those components. The other reports and components contribute exact zeros.",
              "readout": "Reuse the original two-source adaptive exploration, including exclusion of previously queried closed frontier bonds. A same-layer event requires two distinct B first born together; a different-layer event needs at least two distinct birth layers. Events with only a single birth layer are also separated. Wide distinct requires two separate red components per B at its birth. Wide any permits the same red component to certify the two external legs of any B. Both require distinct B port sites and retain one B per occupied birth layer for soft scoring.",
              "weights": "Sum actual g(a)h(b) times the event indicator, the hard reward (1-p)/(1+p), or the soft reward (1-p)t/(1+pt) with t=tanh(k*atanh(1/n_layers)). The connected-pair sum already supplies p. Reuse all four original groups with their original report counts, magnetic red pair weights and delete-one W. There is no endpoint sampling error.",
              "cases": [summarize([groups[case['L'], row['group']] for row in case['raw']], case, inventory)
                        for case in old["cases"]]}
    if inventory:
        for case in report["cases"]:
            visits = sum(c["endpoint_times_component_sites"] for g in case["groups"] for row in g["rows"] for c in row["clusters"])
            print(f"R{case['R']}: {case['enumerated_pairs']} endpoint pairs, {visits} total cluster-site visits", flush=True)
    pending = destination.with_suffix(".pending")
    pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    pending.replace(destination)
    print(destination, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=360)
    parser.add_argument("--inventory", action="store_true")
    args = parser.parse_args()
    main(args.workers, args.timeout, args.inventory)
