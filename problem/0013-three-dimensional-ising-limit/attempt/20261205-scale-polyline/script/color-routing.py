# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Four independent color-specific terminal spins, read through three ordinary field strengths."""

from itertools import product
import json
import math
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "common-hub-run.py"))
FREE = runpy.run_path(str(HERE / "hub-path-control.py"))
H = np.array(((1,1,1,1), (1,1,-1,-1), (1,-1,1,-1), (-1,1,1,-1)))
C = np.array((1,1,1,2))
S = (.125, .25, .5, 1.)
MASKS = tuple(range(16))
PARTS = {mask: tuple(sub for sub in range(1, mask+1)
                     if sub & mask == sub and sub & (mask & -mask)) for mask in MASKS[1:]}
SIGNS = np.array(list(product((-1, 1), repeat=4)))
RAYS = (SIGNS*C) @ H
ABS_RAYS = tuple(sorted(set(np.abs(RAYS).ravel())))
DEN = 2*math.sqrt(sum(C**2))
ASSIGNMENTS = np.array(list(product(range(4), repeat=4)))
LABELS = (ASSIGNMENTS[:, :, None] == np.arange(4)[None, None, :])
SUBSET = np.einsum("qij,i->qj", LABELS, np.array((1,2,4,8)))
READ = np.prod(H[np.arange(4), ASSIGNMENTS], axis=1)
PARITY = np.array([m.bit_count()%2 for m in MASKS])


def moments(group, h):
    """All square-free native window moments from one deterministic ordinary field."""
    total = np.zeros(16)
    for start in range(0, len(group), 1024):
        rows = group[start:start+1024]
        arg = h*rows[:, :, 4]
        weight = np.cosh(arg).prod(axis=1)
        u = np.tanh(arg)
        var = 1-u*u
        factors = (None, u, var, -2*u*var, -2*var*(1-3*u*u))
        products = {0: 1.}
        cumulants = {}
        raw = {0: np.ones(len(rows))}
        for m in MASKS[1:]:
            bit = m & -m
            products[m] = products[m ^ bit]*rows[:, :, bit.bit_length()-1]
            cumulants[m] = (products[m]*factors[m.bit_count()]).sum(axis=1)
            raw[m] = sum(cumulants[sub]*raw[m ^ sub] for sub in PARTS[m])
        total += [np.dot(weight, raw[m]) for m in MASKS]
    return total/len(group)


def amplitude(inputs):
    """Average all terminal spin signs and contract four independent native copies."""
    values, masses = [], []
    for ray in RAYS:
        lookup = np.stack([inputs[ABS_RAYS.index(abs(n))] * np.where(PARITY, np.sign(n), 1)
                           for n in ray])
        product_by_assignment = np.prod(lookup[np.arange(4), SUBSET], axis=1)
        values.append(math.fsum((READ*product_by_assignment).tolist())/4)
        masses.append(np.prod(lookup[:, 0]))
    return np.mean(values), np.mean(masses)


def evaluate(chain):
    variance = chain[0]
    blocks = chain[1:].reshape(len(S), len(ABS_RAYS), len(MASKS))
    b = []
    result = {}
    for s, stage in zip(S, blocks):
        measure, z = amplitude(stage)
        b.append(measure/variance**2)
        result[f"B_{s}"] = b[-1]
        result[f"Z_{s}"] = z
        result[f"modified_signal_{s}"] = b[-1]/z
    for i, j in ((0,1), (1,2), (2,3), (0,2)):
        ratio = (S[i]/S[j])**2
        result[f"native_lower_{S[i]}_{S[j]}"] = (b[i]-ratio*b[j])/(1-ratio)
    return result


def covariance_gaussian(cov, h):
    shift = h*cov[:4,4]
    raw = [1.]
    for m in MASKS[1:]:
        bit = m & -m
        i = bit.bit_length()-1
        rest = m ^ bit
        raw.append(shift[i]*raw[rest]+sum(cov[i,j]*raw[rest^(1<<j)] for j in range(4) if rest & (1<<j)))
    return math.exp(h*h*cov[4,4]/2)*np.array(raw)


def test():
    if ABS_RAYS != (1,3,5):
        raise ArithmeticError("terminal-ray design unexpectedly uses a zero or new field")
    rng = np.random.default_rng(2365)
    x = rng.normal(size=(5,5))
    cov = x @ x.T / 5
    for s in S:
        obs = [covariance_gaussian(cov, s*k/DEN) for k in ABS_RAYS]
        score, z = amplitude(obs)
        if abs(score) > 2e-12*z:
            raise ArithmeticError("Gaussian original must have zero score")
    group = rng.normal(size=(1,4,5))
    spin = np.array(list(product((-1,1), repeat=4))) @ group[0]
    for h in (.1, -.33):
        direct = [np.mean(np.exp(h*spin[:,4])*np.prod(spin[:,[i for i in range(4) if m & (1<<i)]], axis=1))
                  for m in MASKS]
        np.testing.assert_allclose(moments(group, h), direct, rtol=1e-12, atol=1e-12)


def run(boundary, side, confirm):
    norm = BASE["training"](side,boundary)
    scales = np.array([math.sqrt(norm["V0_training"])]*4+[norm["sd_original_total_mean_training"]])
    replicas = []
    for i in range(4,8):
        if boundary == "free":
            panel = "long32" if confirm and side == 32 else ("long" if confirm else "short")
            group = FREE["independent_orbit"](side,i,panel)[0] / scales
        else:
            group = BASE["raw_native"](boundary,side,i)[0] / scales
        variance = np.mean((group[:,:,:4]**2).sum(axis=1))
        data = [[moments(group, s*k/DEN) for k in ABS_RAYS] for s in S]
        replicas.append(np.r_[variance,np.ravel(data)])
    stack = np.stack(replicas)
    center = evaluate(stack.mean(axis=0))
    leaves = [evaluate(np.delete(stack, i, axis=0).mean(axis=0)) for i in range(len(stack))]
    result = {key: {"value": float(v), "replica_se": float(math.sqrt(len(leaves)-1)*
              np.std([row[key] for row in leaves]))} for key,v in center.items()}
    return {"L": side, "boundary": boundary, "long_confirmation": confirm, "training": norm, "results": result}


def main():
    test()
    cases = []
    for boundary in ("periodic","free"):
        for side in (8,16,32):
            panels = (False,True) if boundary=="free" else (False,)
            for confirm in panels:
                row = run(boundary, side, confirm)
                cases.append(row)
                print(side, boundary, confirm, row["results"]["native_lower_0.125_0.25"], flush=True)
    record = {"scope": "terminal shared whole-box mode, separate positive Ising spin for each of four Hadamard colors",
              "strengths":S, "couplings_in_color_units":C.tolist(), "ordinary_field_multiples":list(map(int, ABS_RAYS)),
              "ordinary_field_multiplier_denominator":DEN, "Gaussian_null":"exact for any joint Gaussian covariance",
              "input":"positive-field native partition and mixed moments; the zero-field four-point is never read",
              "uncertainty":"delete-one-independent-heldout-chain conditional on the training units", "case":cases}
    output = HERE.parent / "output" / "color-routing-result.json"
    pending = output.with_suffix(".pending")
    pending.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
    pending.replace(output)


if __name__ == "__main__":
    main()
