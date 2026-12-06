"""Read the 4^3 exact decimation; adjust the entire 2^3 torus, trace, and adjust again."""
import csv
import json
import math
from pathlib import Path
from itertools import combinations

HERE = Path(__file__).resolve().parent
TETRA = (0, 3, 5, 6)
PAIRS = list(combinations(range(4), 2))
J_NATIVE, J_FIRST = 0.221654626, 0.215


def spin(mask, index):
    return 1 if (mask >> index) & 1 else -1


def energy(mask):
    # At side two, there are two oriented NN bonds per distinct axial pair and
    # four forward-offset bonds per distinct face diagonal, counting both images.
    edges, diagonals = 0, 0
    for a, b in combinations(range(8), 2):
        sign = spin(mask, a) * spin(mask, b)
        distance = (a ^ b).bit_count()
        if distance == 1:
            edges += 2 * sign
        if distance == 2:
            diagonals += 4 * sign
    return edges, diagonals


def tetra_mask(mask):
    return sum(((mask >> idx) & 1) << i for i, idx in enumerate(TETRA))


def logsum(values):
    largest = max(values)
    return largest + math.log(sum(math.exp(v - largest) for v in values))


def trace(logw8):
    bins = [[] for _ in range(16)]
    for mask, value in enumerate(logw8):
        bins[tetra_mask(mask)].append(value)
    return [logsum(row) for row in bins]


def stats(logw4):
    logz = logsum(logw4)
    prob = [math.exp(w - logz) for w in logw4]
    c = sum(p * sum(spin(m, i) * spin(m, j) for i, j in PAIRS) / 6 for m, p in enumerate(prob))
    f = sum(p * math.prod(spin(m, i) for i in range(4)) for m, p in enumerate(prob))
    g = sum(math.prod(spin(m, i) for i in range(4)) * w for m, w in enumerate(logw4)) / 16
    b = sum(spin(m, 0) * spin(m, 1) * w for m, w in enumerate(logw4)) / 16
    k = 3*c*c-f
    return dict(C=c, F=f, K=k, K_over_C2=k/c**2, log_pair=b, log_four=g)


def fit(readout, target, allow_signed=False):
    lo, hi = (-0.5 if allow_signed else 0.0), 0.25
    if readout(lo) > target + 1e-13:
        raise ValueError("insufficient lower bracket")
    while readout(hi) < target:
        hi *= 2
    for _ in range(55):
        mid = (lo + hi) / 2
        if readout(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi)/2


E = [energy(m) for m in range(256)]
X = [sum(spin(m, i) * spin(m, j) for i,j in PAIRS) for m in range(16)]


def add(logw, observable, strength):
    return [w + strength * x for w, x in zip(logw, observable)]


def fit_tetra(logw4, target, allow_signed=False):
    t = fit(lambda v: stats(add(logw4, X, v))["C"], target, allow_signed)
    last = add(logw4, X, t)
    return t, last


def wick_log(c, f):
    return (math.log1p(6*c + f) + 3*math.log1p(-2*c + f) - 4*math.log1p(-f)) / 8


def sector_slope(logw, observable):
    bins = [[] for _ in range(16)]
    for m, value in enumerate(logw):
        bins[tetra_mask(m)].append((value, observable[m]))
    total = 0.0
    for mask, row in enumerate(bins):
        normalizer = logsum([w for w, _ in row])
        mean = sum(x * math.exp(w - normalizer) for w, x in row)
        total += (-1)**mask.bit_count() * mean / 16
    return total


def stage_file(name, field, values):
    write_table(name, [["mask", field]] + list(enumerate(values)))
    with (HERE.parent/"output"/name).open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert [int(row["mask"]) for row in rows] == list(range(len(values)))
    return [float(row[field]) for row in rows]


def run(initial, native, weak, model, coefficients):
    # 'initial' is the actual first coarse Hamiltonian (log-weight convention).
    o = [coefficients[0] * a + coefficients[1] * b for a,b in E]
    c_mid = (native["C"] + weak["C"])/2
    l1 = fit(lambda v: stats(trace(add(initial, o, v)))["C"], c_mid)
    after1 = add(initial, o, l1)
    if model == "NN_plus_face":
        after1 = stage_file("exact-stage-one.tsv", "logweight_after_global_tune", after1)
    inherited = trace(after1)
    if model == "NN_plus_face":
        inherited = stage_file("exact-tetra-input.tsv", "inherited_logweight", inherited)
    l2, final = fit_tetra(inherited, native["C"])
    first, last = stats(inherited), stats(final)
    assert abs(first["log_four"]-last["log_four"]) < 1e-13
    assert abs(first["C"]-c_mid) < 1e-12 and abs(last["C"]-native["C"]) < 1e-12
    assert abs(wick_log(last["C"], last["F"]) - last["log_four"]) < 1e-13
    delta_g = first["log_four"] - weak["log_four"]
    slopes = [sector_slope(add(initial, o, l1*i/64), o) for i in range(65)]
    integral = l1/192 * (slopes[0] + slopes[-1] + 2*sum(slopes[2:-1:2]) + 4*sum(slopes[1:-1:2]))
    assert abs(integral - delta_g) < 1e-11
    certified = 3*weak["C"]**2-last["F"]
    return {"model":model, "O_NN_and_face":coefficients, "lambda_on_cube":l1,
            "cube_after_tune":first, "lambda_on_tetra":l2, "terminal":last,
            "return_over_native_C2":certified/native["C"]**2,
            "four_sector_shift_by_step":[weak["log_four"]-native["log_four"],
                                         delta_g, last["log_four"]-first["log_four"]],
            "cube_four_sector_response_integral":integral,
            "final_over_native_K":last["K"]/native["K"]},after1,inherited,final


def walsh_project_pairs(values):
    constant = sum(values)/256
    coeff = {(i,j):sum(w*spin(m,i)*spin(m,j) for m,w in enumerate(values))/256
             for i,j in combinations(range(8),2)}
    return [constant+sum(v*spin(m,i)*spin(m,j) for (i,j),v in coeff.items()) for m in range(256)]


def write_table(name, rows):
    with (HERE.parent/"output"/name).open("w",newline="") as stream:
        writer=csv.writer(stream,delimiter="\t",lineterminator="\n")
        writer.writerows(rows)


def signed_profiles(weak8, native, weak):
    axis, face = zip(*E)
    # A given face diagonal occurs four times in this side-two bond convention.
    face_pair = sum(w*spin(m, 0)*spin(m, 3) for m,w in enumerate(weak8))/256
    mid = (native["C"]+weak["C"])/2
    result = []
    for fraction in (1.0, 0.75, 0.5, 0.25, 0.0):
        db = -(1-fraction)*face_pair/4
        partial = add(weak8, face, db)
        da = fit(lambda a: stats(trace(add(partial, axis, a)))["C"], mid)
        inherited = trace(add(partial, axis, da))
        l2, final = fit_tetra(inherited, native["C"])
        end = stats(final)
        result.append({"retained_face_fraction": fraction, "delta_axis": da, "delta_face": db,
                       "final_tetra_pair_tilt":l2, **end,
                       "signal_minus_native_over_native_C2": end["K_over_C2"]-native["K_over_C2"]})
    # The following interpolation asks a different question. It uses the original
    # four-point result as a target and tests representability on this finite torus.
    left, right = result[-1], result[-2]
    def terminal(t):
        a = (1-t)*left["delta_axis"] + t*right["delta_axis"]
        b = (1-t)*left["delta_face"] + t*right["delta_face"]
        inherited = trace(add(add(weak8, axis, a), face, b))
        lam, final = fit_tetra(inherited, native["C"], allow_signed=True)
        return {"delta_axis":a, "delta_face":b, "final_tetra_pair_tilt":lam,
                "retained_face_fraction":1+4*b/face_pair, **stats(final)}
    assert terminal(0)["F"] < native["F"] < terminal(1)["F"]
    lo, hi = 0., 1.
    for _ in range(48):
        t = (lo+hi)/2
        if terminal(t)["F"] < native["F"]:
            lo = t
        else:
            hi = t
    match = terminal((lo+hi)/2)
    assert abs(match["F"]-native["F"]) < 1e-13
    return result, match


def main():
    with (HERE.parent/"output"/"exact-logweight.tsv").open() as stream:
        rows=list(csv.DictReader(stream,delimiter="\t"))
    assert [int(row["mask"]) for row in rows]==list(range(256))
    native8=[float(row["log_weight_Jcrit"]) for row in rows]
    weak8=[float(row["log_weight_J215"]) for row in rows]
    native,weak=stats(trace(native8)),stats(trace(weak8))
    record={"fine_native_J":J_NATIVE,"fine_tuned_J":J_FIRST,
            "native":native,"fine_weak":weak,"profiles":{},"controls":{}}
    for name,coef in (("NN",[1.,0.]),("NN_plus_face",[1.,.5]),("face_only",[0.,.5])):
        report,after1,coarse,final=run(weak8,native,weak,name,coef)
        record["profiles"][name]=report
        if name=="NN_plus_face":
            base=report
            write_table("exact-stage-two.tsv",[["mask","inherited_logweight","after_final_tune"]]
                        +[[m,x,y] for m,(x,y) in enumerate(zip(coarse,final))])
    for name,initial in (("reset_to_bare_J215_NN", [J_FIRST*a for a,b in E]),
                         ("drop_order_four_and_higher",walsh_project_pairs(weak8)),
                         ("no_midscale_interaction",weak8)):
        l1=0.0 if name=="no_midscale_interaction" else base["lambda_on_cube"]
        h4=trace(add(initial,[a+.5*b for a,b in E],l1))
        fixed=stats(add(h4,X,base["lambda_on_tetra"]))
        refit, endpoint = fit_tetra(h4,native["C"],allow_signed=True)
        record["controls"][name]={"fixed_lambdas":fixed,
                                   "last_pair_adjustment_refit":refit,"at_matched_C":stats(endpoint)}
    original_fraction=native["K_over_C2"]
    for row in record["profiles"].values():
        assert row["return_over_native_C2"]<=original_fraction+1e-12
    (record["strengthen_axis_weaken_inherited_face"],
     record["exploratory_match_using_native_F"]) = signed_profiles(weak8, native, weak)
    (HERE.parent/"output"/"exact-flow.json").write_text(json.dumps(record,indent=2)+"\n")


if __name__=="__main__":
    main()
