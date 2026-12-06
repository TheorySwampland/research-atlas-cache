# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "scipy>=1.13,<2"]
# ///
"""Test a positive corner interaction against a single genuine free-box join."""

import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp, roots_hermitenorm

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "split-seam"
BINS = 1024
TILES = np.array(list(product(range(4), repeat=3)))
OCTANTS = ((TILES // 2) @ np.array([4, 2, 1]))[:, None] == np.arange(8)
CENTER = 8 * ((TILES > 0) & (TILES < 3)).all(axis=1) - 1
SIGNS = np.array(list(product((-1, 1), repeat=8)), dtype=np.float64).T


def chain_data(side, i, histogram=True):
    file = RAW / f"free-{side}-{i}.npz"
    with np.load(file) as record:
        meta = json.loads(record["metadata"].item())
        assert (meta["side"], meta["replica"], meta["beta"], meta["boundary"]) == (side, i, .221654626, "free")
        tiles = record["orbit"].astype(np.float64)
    x = tiles.sum(axis=2) / side**3
    u = tiles @ CENTER / side**3
    c = 8 * (tiles @ OCTANTS) / side**3
    z = c - x[:, :, None]
    whole_sq = (x*x).sum(axis=1)
    contrast_sq = (z*z).sum(axis=1)
    cross = (x[:, :, None]*z).sum(axis=1)
    moments = np.array([whole_sq.mean(), (x*u).sum(axis=1).mean(), contrast_sq.mean(),
                        (3*whole_sq**2 - 2*(x**4).sum(axis=1)).mean(),
                        (whole_sq[:, None]*contrast_sq + 2*cross**2 -
                         2*((x[:, :, None]*z)**2).sum(axis=1)).mean(),
                        (3*cross*contrast_sq - 2*(x[:, :, None]*z**3).sum(axis=1)).mean(),
                        (3*contrast_sq**2 - 2*(z**4).sum(axis=1)).mean()])
    assert np.max(np.abs(c.mean(axis=2) - x)) < 1e-12
    # The five-point transforms for the native parent can use the original unbinned cluster coefficients.
    if not histogram:
        return {"moments": moments, "coefficients": x}
    cache = RAW / f"hist-v1-{side}-{i}-{BINS}.npz"
    if cache.exists() and cache.stat().st_mtime >= file.stat().st_mtime:
        with np.load(cache) as data:
            hist = data["hist"]
    else:
        hist = np.zeros((2*BINS+1, 2*BINS+1), dtype=np.uint32)
        for start in range(0, len(x), 128):
            xx = np.rint(BINS * (x[start:start+128] @ SIGNS)).astype(int) + BINS
            for k in range(8):
                cc = np.rint(BINS * (c[start:start+128, :, k] @ SIGNS)).astype(int) + BINS
                np.add.at(hist, (xx, cc), 1)
        assert hist.sum() == len(x)*SIGNS.shape[1]*8
        np.savez_compressed(cache, hist=hist)
    return {"moments": moments, "coefficients": x, "hist": hist}


def aggregate(chains):
    moments = np.mean([chain["moments"] for chain in chains], axis=0)
    v, profile, z2, x4, xxzz, xzzz, z4 = moments
    x = np.concatenate([chain["coefficients"] for chain in chains]) / np.sqrt(v)
    def pressure(t):
        return np.log(np.mean(np.cosh(t*x).prod(axis=1)))
    f2 = pressure(2.)
    z = np.cosh(2*x).prod(axis=1)
    r = np.average((x*np.tanh(2*x)).sum(axis=1), weights=z) / 2
    return {"V": v, "inward_response": profile/v, "contrast_variance": z2/v,
            "d": 3 - x4/v**2, "mixed_two": (v*z2-xxzz)/v**2,
            "mixed_three": -xzzz/v**2, "contrast_four": (3*z2*z2-z4)/v**2,
            "D": 4*pressure(1.)-f2, "r": r}


class Child:
    def __init__(self, chains, stride):
        full = np.sum([chain["hist"] for chain in chains], axis=0, dtype=np.int64)
        axis = np.arange(-BINS, BINS+1)
        if stride > 1:
            index = np.rint(axis / stride).astype(int) + BINS//stride
            nonzero = np.nonzero(full)
            width = 2*(BINS//stride)+1
            labels = index[nonzero[0]] * width + index[nonzero[1]]
            full = np.bincount(labels, weights=full[nonzero], minlength=width**2).reshape(width,width)
            axis = np.arange(-(BINS//stride), BINS//stride+1) * stride
        rows = np.flatnonzero(full.sum(axis=1))
        cols = np.flatnonzero(full.sum(axis=0))
        self.p = full[np.ix_(rows, cols)].astype(float)
        self.p /= self.p.sum()
        v = (self.p.sum(axis=1) * (axis[rows]/BINS)**2).sum()
        self.x = axis[rows] / (BINS * np.sqrt(v))
        self.c = axis[cols] / (BINS * np.sqrt(v))
        # The exact corner conditional mean equals the whole magnetization by cube symmetry.
        self.corner_correction = self.x - (self.p @ self.c) / self.p.sum(axis=1)

    def transform(self, hx, hc):
        x_exponent = self.x[:, None]*hx + self.corner_correction[:, None]*hc
        c_exponent = self.c[:, None]*hc
        x_max = x_exponent.max(axis=0)
        c_max = c_exponent.max(axis=0)
        xx = np.exp(x_exponent - x_max)
        cc = np.exp(c_exponent - c_max)
        prob = xx * (self.p @ cc)
        weighted_c = xx * (self.p @ (self.c[:, None]*cc)) + self.corner_correction[:, None]*prob
        normalizer = prob.sum(axis=0)
        mx = self.x @ prob / normalizer
        mc = weighted_c.sum(axis=0) / normalizer
        xx2 = self.x**2 @ prob / normalizer
        xc = self.x @ weighted_c / normalizer
        return x_max+c_max+np.log(normalizer), mx, mc, xx2, xc


class Joining:
    def __init__(self, child, rho, nodes):
        self.child, self.rho = child, rho
        self.nodes, weights = roots_hermitenorm(nodes)
        self.log_weights = np.log(weights) - .5*np.log(2*np.pi)

    def moments(self, g, mix, h=0.):
        u = np.sqrt(g) * self.nodes
        hx = (1-mix)*u + h/(8*np.sqrt(self.rho))
        logz, x, c, xx, xc = self.child.transform(hx, mix*u)
        logmass = self.log_weights + 8*logz
        partition = logsumexp(logmass)
        mass = np.exp(logmass - partition)
        variance = mass @ (xx + 7*x*x) / (8*self.rho)
        profile = mass @ (xc - xx + 7*x*(c-x)) / (8*self.rho)
        return partition, variance, profile, mass @ x / np.sqrt(self.rho)

    def match(self, mix):
        def residual(g):
            return self.moments(g, mix)[1] - 1
        high = .0625
        while residual(high) < 0:
            high *= 2
            if high > 16:
                raise ArithmeticError("target variance outside computed range")
        g = brentq(residual, 0., high, xtol=1e-11)
        return g, self.moments(g, mix)[2]

    def read(self, mix, g):
        base, variance, profile, _ = self.moments(g, mix)
        assert abs(variance-1.) < 1e-7
        f1 = self.moments(g, mix, 1.)[0] - base
        f2, _, _, magnetization = self.moments(g, mix, 2.)
        return {"mix": mix, "g": g, "profile": profile, "r": magnetization/2,
                "D": 4*f1 - (f2-base)}

    def calibrated(self, target):
        g0, p0 = self.match(0.)
        g1, p1 = self.match(1.)
        if target < p0 or target > p1:
            mix, g = (0., g0) if target < p0 else (1., g1)
        else:
            mix = brentq(lambda c: self.match(c)[1] - target, 0., 1., xtol=2e-7)
            g, _ = self.match(mix)
        return self.read(0., g0), self.read(mix, g), p1


def compare(left, right, nodes, stride):
    native, parent = aggregate(left), aggregate(right)
    rho = parent["V"] / native["V"]
    join = Joining(Child(left, stride), rho, nodes)
    uniform, corner, pmax = join.calibrated(parent["inward_response"])
    e = parent["inward_response"] / native["contrast_variance"]
    # In the Gaussian calculation the selected strength below matches the two native covariances.
    gaussian_mix = e / (1 - 1/(8*rho))
    k2, k3, k4 = (native[key] for key in ("mixed_two", "mixed_three", "contrast_four"))
    gain = 6*e**2*k2 + 4*e**3*k3 + e**4*k4
    return {"rho": rho, "child_d": native["d"], "parent_d": parent["d"],
            "native_profile": parent["inward_response"], "reference_max_profile": pmax,
            "gaussian_mix": gaussian_mix, "gaussian_field_e": e, "fit_mix": corner["mix"],
            "fit_g": corner["g"], "fit_profile": corner["profile"], "mix2_over_d": k2/native["d"],
            "directional_excess_over_d": gain/native["d"], "native_D": parent["D"],
            "uniform_D": uniform["D"], "corner_D": corner["D"], "native_r": parent["r"],
            "uniform_r": uniform["r"], "corner_r": corner["r"],
            "corner_minus_uniform_D": corner["D"]-uniform["D"],
            "corner_cost": corner["D"]-parent["D"], "uniform_cost": uniform["D"]-parent["D"]}


if __name__ == "__main__":
    records = {b: [chain_data(b, i, b<64) for i in range(4)] for b in (8,16,32,64)}
    result = {"beta": .221654626, "experiments": [],
              "method": "Four new free-box FK chains at each size. Independently average the signs of the "
                        "seven largest FK clusters and of the residue. Use all eight corners. The held observable "
                        "D is not used in the two-point fit. Chain deletions refit both variances and the profile. "
                        "Errors conditional on the numerical beta omit unsampled tails and numerical integration."}
    for b in (8,16,32):
        left, right = records[b], records[2*b]
        point = compare(left, right, 80, 1)
        print("central", b, point, flush=True)
        leaves = [compare(left[:i]+left[i+1:], right[:i]+right[i+1:], 80, 1) for i in range(4)]
        error = {k: np.sqrt(3)*np.std([p[k] for p in leaves]) for k in point}
        quadrature = compare(left, right, 112, 1)
        bin_check = compare(left, right, 80, 2)
        result["experiments"].append({"child_size": b, "value": point, "chain_se": error,
                                      "higher_quadrature": quadrature, "coarser_bins": bin_check})
        (HERE.parent/"output"/"corner-seam-result.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
