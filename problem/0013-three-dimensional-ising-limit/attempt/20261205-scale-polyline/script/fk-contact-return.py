# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""One-sided magnetic response of clusters selected by physical contacts."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "fk-contact-return"
GEOMETRY = {"site": 1, "line": 2, "three_lines": 4, "plane": 8,
            "grid_lines": 16, "grid_planes": 32, "plane_patch": 64, "native": 0}
RATES = (.5, 1., 2., 4., 8., 16., 64.)
DYNAMIC = {"base": 1, "feedback": 2, "all_lines": 4, "native": 0}


class Ensemble:
    def __init__(self, path):
        with np.load(path) as raw:
            self.meta = json.loads(raw["metadata"].item())
            pairs, offsets = raw["pairs"], raw["offsets"]
            self.gates = raw["gates"].mean(axis=0)/[8,1] if "gates" in raw.files else None
        self.geometry = GEOMETRY if self.gates is None else DYNAMIC
        code, inverse = np.unique(pairs[:, 0], return_inverse=True)
        self.mass = (code >> 7).astype(float)
        self.mask = code & 127
        self.rows = csr_matrix((pairs[:, 1].astype(float), inverse, offsets),
                               shape=(len(offsets)-1, len(code)))
        self.mean_square = np.mean(self.rows @ self.mass**2)
        self.maximum = {}
        for name, bit in self.geometry.items():
            use = np.ones(len(code), dtype=bool) if bit == 0 else (self.mask & bit) != 0
            self.maximum[name] = np.maximum.reduceat((self.mass*use)[inverse], offsets[:-1])

    def profiles(self, unit, gate_unit):
        a = self.mass / unit
        second, fourth = a*a, a**4
        log1 = np.logaddexp(a, -a) - np.log(2)
        log2 = np.logaddexp(2*a, -2*a) - np.log(2)
        features = np.column_stack((second, 2*fourth, log1, log2, a*np.tanh(2*a)))
        profiles = {}
        site=1./unit
        def logcosh(x):
            return np.log1p(2*np.sinh(x/2)**2)
        isolated=np.array((site**2, 2*site**4, logcosh(site), logcosh(2*site), site*np.tanh(2*site)))
        for key, bit in self.geometry.items():
            active = 1. if bit == 0 else ((self.mask & bit) != 0)[:, None]
            table = self.rows @ (features*active)
            maximum=(self.maximum[key]/unit)**4
            profiles[key] = np.column_stack((table, maximum))
            if bit:
                missing_sites=self.rows @ (self.mass*((self.mask & bit)==0))
                profiles[key+"_spin"] = np.column_stack((table+missing_sites[:,None]*isolated, maximum))
        if self.gates is not None:
            return profiles, self.gates
        # Both triggers inspect completed earlier components. The physical cutoff
        # is frozen from independent training and held fixed in the jackknife.
        first = self.maximum["line"] >= .5*gate_unit
        second_gate = self.maximum["grid_lines"] >= 1.0*gate_unit
        for suffix in ("","_spin"):
            profiles["line_to_grid"+suffix] = np.where(first[:,None],profiles["grid_lines"+suffix],profiles["line"+suffix])
            profiles["line_to_grid_to_planes"+suffix] = np.where((first & second_gate)[:,None],
                                            profiles["grid_planes"+suffix],profiles["line_to_grid"+suffix])
        for t in RATES:
            q = -np.expm1(-t*a)
            c1, c2 = np.cosh(a)-1, np.cosh(2*a)-1
            marked = np.column_stack((q*features[:, 0], (3*q*q-q)*fourth, np.log1p(q*c1),
                                      np.log1p(q*c2), q*a*np.sinh(2*a)/(1+q*c2)))
            profiles[f"poisson_{t:g}"] = self.rows @ marked
        return profiles, (first.mean(), (first & second_gate).mean())


def readouts(table, full_second, *, poisson):
    A, one_site_fourth, log1, log2, m2 = table[:, :5].T
    v, variance = A.mean(), A.var()
    f1 = np.exp(log1).mean()
    z2 = np.exp(log2)
    m_over_h = (z2*m2).mean() / (2*z2.mean())
    ans = {"v": v, "D": 4*np.log(f1)-np.log(z2.mean()),
           "negative_k4": one_site_fourth.mean()-3*variance,
           "local_fourth": one_site_fourth.mean(), "variance_cost": 3*variance,
           "two_field_ess_fraction": z2.mean()**2/np.mean(z2*z2)}
    if not poisson:
        cov = np.mean((A-v)*(full_second-full_second.mean()))
        ans.update({"r_upper_at_2": 1-v+m_over_h,
                    "largest_fourth": np.mean(table[:, 5]),
                    "largest_only_k4_lower": 2*np.mean(table[:, 5])-3*variance,
                    "largest_cov_k4_lower": 2*np.mean(table[:, 5])-3*cov,
                    "covariance_cost": 3*cov})
    return ans


def estimate(group, frozen_unit):
    unit = np.sqrt(np.mean([r.mean_square for r in group]))
    packs = [r.profiles(unit, frozen_unit) for r in group]
    keys = packs[0][0]
    full = np.concatenate([x[0]["native"][:, 0] for x in packs])
    obs = {k: readouts(np.concatenate([x[0][k] for x in packs]), full,
                       poisson=k.startswith("poisson")) for k in keys}
    return {"sd_total_spin": unit, "first_gate_opens": np.mean([x[1][0] for x in packs]),
            "second_gate_opens": np.mean([x[1][1] for x in packs]), "model": obs}


def error(values):
    if isinstance(values[0], dict):
        return {k: error([v[k] for v in values]) for k in values[0]}
    x = np.asarray(values)
    return np.sqrt((len(x)-1)*np.mean((x-x.mean())**2))


def panel(side, old_units, mode):
    group = [Ensemble(RAW / f"{mode}-{side}-{i}.npz") for i in range(4)]
    unit = old_units[side]
    central = estimate(group, unit)
    jackknife = [estimate(group[:i]+group[i+1:], unit) for i in range(4)]
    se = error(jackknife)
    print(mode, side, "complete", flush=True)
    return {"L": side, "mode": mode, "geometry": group[0].meta["boundary"], "chains": [r.meta for r in group],
            "independent_gate_unit": unit, "central": central, "se": se}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sides", type=int, nargs="+", default=[16, 32, 64, 128])
    parser.add_argument("--modes", nargs="+", default=["free"], choices=["free","hierarchy-free","hierarchy-torus"])
    parser.add_argument("--output", type=Path, default=HERE.parent/"output"/"fk-contact-return-result.json")
    args = parser.parse_args()
    records = json.loads((HERE.parent / "output" / "seam-tree-confirm-result.json").read_text())["records"]
    old_units = {r["L"]: np.sqrt(r["native"]["variance_total_spins"]) for r in records}
    results = [panel(side, old_units, mode) for mode in args.modes for side in args.sides]
    args.output.write_text(json.dumps({"beta": .221654626, "unit": "native zero-field spin SD, recalculated on each delete-one group",
        "error": "four independent equal-length chains, delete-one-chain jackknife", "records": results}, indent=2)+"\n")
