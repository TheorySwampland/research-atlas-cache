"""Fit one variance-preserving gate move or a fixed four-gate consolidation."""

import math
import sys
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path


BETA = 0.221654626
H = math.tanh(BETA)
SIGNS = ((1, 1), (1, -1), (-1, 1), (-1, -1))
NATIVE = (H, H, H * H)


def factor(point, a, b):
    aa, bb, cc = point
    return 1 + aa * a + bb * b + cc * a * b


def relocate(native, centered):
    s, t, _ = native
    k0, ka, kb, kc = (
        sum(z * term(a, b) for z, (a, b) in zip(centered, SIGNS, strict=True))
        for term in (lambda a, b: 1, lambda a, b: a, lambda a, b: b, lambda a, b: a * b)
    )
    # The wedge level set has t(s) = -(k0 + ka*s)/(kb + kc*s).
    t_at_zero = -k0 / kb if kb else math.inf
    if t <= t_at_zero <= 1:
        sf, tf = 0., t_at_zero
    else:
        sf, tf = -(k0 + kb) / (ka + kc), 1.
    if not (0 <= sf < s and t < tf <= 1):
        raise ValueError(f"Failure outside weak-A strong-B part of wedge: {sf=}, {tf=}")
    failure = sf, tf, sf * tf
    direction = [c - f for c, f in zip(native, failure, strict=True)]

    def along(distance):
        return tuple(c + distance * d for c, d in zip(native, direction, strict=True))

    def residual(distance):
        a, b, c = along(distance)
        return b - a * c

    # B falls along the ray. Stop at B=0 or the upper bound on A or C.
    low = 0.
    high = min(
        (1 - c) / d if d > 0 else -c / d
        for c, d in zip(native, direction, strict=True)
        if d != 0
    )
    if residual(high) > 1e-12:
        raise ValueError("Ray does not reach the path in the ferromagnetic region")
    for _ in range(55):
        middle = (low + high) / 2
        if residual(middle) > 0:
            low = middle
        else:
            high = middle
    distance = (low + high) / 2
    a_path, _, c_path = along(distance)
    success = a_path, a_path * c_path, c_path
    barycentric = 1 / (1 + distance)
    return failure, success, barycentric


def fit(values):
    rows = [values[i : i + 5] for i in range(0, len(values), 5)]
    variance = sum(row[1] for row in rows) / sum(row[0] for row in rows)
    exterior = [
        [v / factor(NATIVE, a, b) for v in row]
        for row, (a, b) in zip(rows, SIGNS, strict=True)
    ]
    centered = [row[1] - variance * row[0] for row in exterior]
    failure, success, barycentric = relocate(NATIVE, centered)
    sf, tf, _ = failure
    a_path, _, c_path = success

    def moments(point, route):
        z = y2 = y4 = fg = untouched = route_aligned = both_aligned = 0.
        for row, (a, b) in zip(exterior, SIGNS, strict=True):
            w = factor(point, a, b)
            if w < -1e-12:
                raise ValueError("Negative sign weight")
            weight, second, fourth, cross, d = (w * v for v in row)
            z += weight
            y2 += second
            y4 += fourth
            fg += cross
            untouched += d
            if route(a, b) == 1:
                route_aligned += weight
                both_aligned += (weight + d) / 2
        return z, y2 / z, y4 / z, fg / z, untouched / z, route_aligned / z, both_aligned / z

    def bond_open(j):
        return -math.expm1(-2 * j)

    native = moments(NATIVE, lambda a, b: b)
    stay = moments(failure, lambda a, b: b)
    move = moments(success, lambda a, b: a * b)
    j_in = math.atanh(a_path)
    j_exit = math.atanh(c_path)
    p_move = barycentric * move[0] / native[0]
    p_stay = (1 - barycentric) * stay[0] / native[0]
    var2 = native[1] ** 2
    native_k = 3 - native[2] / var2
    move_k = 3 - move[2] / var2
    stay_k = 3 - stay[2] / var2
    for name, error in (
        ("mass", p_move + p_stay - 1),
        ("success variance", move[1] - native[1]),
        ("failure variance", stay[1] - native[1]),
        ("fourth cumulant", p_move * move_k + p_stay * stay_k - native_k),
        ("FG", p_move * move[3] + p_stay * stay[3] - native[3]),
    ):
        if abs(error) > 1e-10:
            raise ValueError(f"Misfit for {name}: {error}")
    return {
        "failure_t": tf,
        "failure_s": sf,
        "success_mass": p_move,
        "success_J_zx": j_in,
        "success_J_xu": j_exit,
        "success_J_xv": BETA,
        "success_series_t_over_native": a_path * c_path / H,
        "Y_variance": native[1],
        "FG_over_Y_variance": native[3] / native[1],
        "success_FG_relative_change": move[3] / native[3] - 1,
        "failure_FG_relative_change": stay[3] / native[3] - 1,
        "native_zu_open": bond_open(BETA) * native[5],
        "success_xu_open": bond_open(j_exit) * move[5],
        "native_xv_open": bond_open(BETA) * (1 + native[4]) / 2,
        "success_xv_open": bond_open(BETA) * (1 + move[4]) / 2,
        "native_zu_xv_both_open": bond_open(BETA) ** 2 * native[6],
        "success_xu_xv_both_open": bond_open(j_exit) * bond_open(BETA) * move[6],
        "native_K_over_variance_squared": native_k,
        "success_K_over_variance_squared_change": move_k - native_k,
    }


LINKS = tuple(combinations(range(8), 2))
LINK_ID = {edge: i for i, edge in enumerate(LINKS)}
SIDE_A = (0, 1, 4, 5)
SIDE_B = (2, 3, 6, 7)
GRID = ((0, 1), (2, 3), (4, 5), (6, 7), (0, 4), (1, 5),
        (2, 6), (3, 7), (0, 2), (1, 3), (4, 6), (5, 7))


def link(i, j):
    return LINK_ID[min(i, j), max(i, j)]


def site_sign(state, vertex):
    return 1 - 2 * ((state << 1) >> vertex & 1)


LINK_SIGNS = tuple(
    tuple(site_sign(state, i) * site_sign(state, j) for state in range(128))
    for i, j in LINKS
)
CROSSINGS = tuple(link(i, j) for i in SIDE_A for j in SIDE_B)


@dataclass
class Law:
    rows: tuple
    coupling: tuple

    def moment(self, column):
        return math.fsum(row[column] for row in self.rows)

    def tilt(self, weights, couplings):
        # Check the physical coupling interpretation independently of the tilt.
        for weight, target in zip(weights, self.graph_likelihood(couplings), strict=True):
            if not math.isclose(weight / weights[0], target, rel_tol=1e-11, abs_tol=1e-14):
                raise ValueError("Spin likelihood does not match graph couplings")
        z = math.fsum(w * row[0] for w, row in zip(weights, self.rows, strict=True))
        result = tuple(
            tuple(w * value / z for value in row)
            for w, row in zip(weights, self.rows, strict=True)
        )
        return z, Law(result, tuple(couplings))

    def graph_likelihood(self, couplings):
        changes = [(b - a, LINK_SIGNS[i]) for i, (a, b) in
                   enumerate(zip(self.coupling, couplings, strict=True)) if a != b]
        return [math.exp(-2 * sum(d for d, signs in changes if signs[state] < 0))
                for state in range(128)]

    def cross_cut(self):
        coupling = list(self.coupling)
        for i in CROSSINGS:
            coupling[i] = 0.
        return self.tilt(self.graph_likelihood(coupling), coupling)[1]

    def cut_supply(self):
        return self.moment(2) - self.cross_cut().moment(2)


@dataclass
class History:
    law: Law
    cut: Law
    mass: float = 1.
    cut_mass: float = 1.

    def child(self, law, cut, p, p_cut):
        return History(law, cut, self.mass * p, self.cut_mass * p_cut)


def split_check(parent, first, second, p):
    v = parent.moment(1)
    if abs(first.moment(1) - v) > 1e-11 or abs(second.moment(1) - v) > 1e-11:
        raise ValueError("Changed variance in an estimated calibrated child")
    for column in (2, 3):
        if abs(p * first.moment(column) + (1 - p) * second.moment(column)
               - parent.moment(column)) > 1e-11:
            raise ValueError("Mixture did not reproduce parent moment")


def cut_split_check(parent, first, second, p):
    for a, b, c in zip(parent.rows, first.rows, second.rows, strict=True):
        error = max(abs(p * y + (1 - p) * z - x) for x, y, z in zip(a, b, c, strict=True))
        if error > 1e-11:
            raise ValueError("Companion did not reproduce a parent histogram row")


def bidirectional_gate(history, z, x, u):
    """Try to reroute z-u through x, leaving all other couplings in place."""
    law, cut = history.law, history.cut
    za, zb, ab = link(z, x), link(z, u), link(x, u)
    s, t = math.tanh(law.coupling[za]), math.tanh(law.coupling[zb])
    original = s, t, s * t
    local = list(zip(LINK_SIGNS[za], LINK_SIGNS[zb], strict=True))
    native_factor = [factor(original, a, b) for a, b in local]
    variance = law.moment(1)
    centered = [0.] * 4
    for (a, b), row, w in zip(local, law.rows, native_factor, strict=True):
        centered[2 * (a < 0) + (b < 0)] += (row[1] - variance * row[0]) / w
    failure, success, barycentric = relocate(original, centered)
    success_coupling = list(law.coupling)
    success_coupling[za] = math.atanh(success[0])
    success_coupling[zb] = 0.
    success_coupling[ab] += math.atanh(success[2])
    failure_coupling = list(law.coupling)
    failure_coupling[za] = math.atanh(failure[0])
    failure_coupling[zb] = math.atanh(failure[1]) if failure[1] < 1 else math.inf
    z_success, moved = law.tilt(
        [factor(success, a, b) / w for (a, b), w in zip(local, native_factor, strict=True)],
        success_coupling,
    )
    z_failure, stayed = law.tilt(
        [factor(failure, a, b) / w for (a, b), w in zip(local, native_factor, strict=True)],
        failure_coupling,
    )
    probability = barycentric * z_success
    if abs(probability + (1 - barycentric) * z_failure - 1) > 1e-11:
        raise ValueError("Mismatched normalized probability in gate relocation")
    split_check(law, moved, stayed, probability)

    if cut.coupling[za] != law.coupling[za] or cut.coupling[zb] or cut.coupling[ab]:
        raise ValueError("Companion did not retain just the original local same-side arm")

    def cut_arm(new_s):
        coupling = list(cut.coupling)
        coupling[za] = math.atanh(new_s)
        return cut.tilt([(1 + new_s * a) / (1 + s * a) for a in LINK_SIGNS[za]], coupling)

    zs_cut, moved_cut = cut_arm(success[0])
    zf_cut, stayed_cut = cut_arm(failure[0])
    cut_probability = barycentric * zs_cut
    if abs(cut_probability + (1 - barycentric) * zf_cut - 1) > 1e-11:
        raise ValueError("Mismatched companion probability in gate relocation")
    cut_split_check(cut, moved_cut, stayed_cut, cut_probability)
    return (
        history.child(moved, moved_cut, probability, cut_probability),
        history.child(stayed, stayed_cut, 1 - probability, 1 - cut_probability),
    )


def balanced_ends(history, z, x, y):
    """Merge two crossing arms into either of the two original destination sites."""
    law, cut = history.law, history.cut
    arm_x, arm_y, fill = link(z, x), link(z, y), link(x, y)
    if cut.coupling[arm_x] or cut.coupling[arm_y] or x not in SIDE_B or y not in SIDE_B:
        raise ValueError("Cut companion has an input crossing to the arm merge")
    signs_x, signs_y = LINK_SIGNS[arm_x], LINK_SIGNS[arm_y]
    variance = law.moment(1)
    centered = [row[1] - variance * row[0] for row in law.rows]
    dx = math.fsum(w * e for w, e in zip(centered, signs_x, strict=True))
    dy = math.fsum(w * e for w, e in zip(centered, signs_y, strict=True))
    if min(dx, dy) <= 0:
        raise ValueError(f"Nonpositive fitted arm response: {dx=}, {dy=}")

    def endpoint(keep, delete, d_keep, d_delete):
        a = d_keep / (d_keep + d_delete)
        b = 1 - a
        j = law.coupling[delete]
        e = math.exp(-4 * j)
        gap = -math.expm1(-4 * j)
        norm = math.hypot(b * gap, 2 * math.sqrt(e) * a)
        distance = gap / (a * (1 + e) + norm)
        r = 4 * e * a / (b * gap + 2 * e * a + norm)
        factors = (b * (2 - r) + a * r, 2 - r, r, a * (2 - r) + b * r)
        pp, pm, mp, mm = map(math.log, factors)
        coupling = list(law.coupling)
        coupling[keep] += (pp + pm - mp - mm) / 4
        coupling[delete] = 0.
        coupling[fill] += (pp - pm - mp + mm) / 4
        z_end, result = law.tilt(
            [factors[2 * (p < 0) + (q < 0)]
             for p, q in zip(LINK_SIGNS[keep], LINK_SIGNS[delete], strict=True)],
            coupling,
        )
        # The uncut tilt's barycentric coefficient is for factors relative to
        # the current arms. Convert it to one for free-normalized tree factors.
        s, t = (math.tanh(law.coupling[arm]) for arm in (keep, delete))
        vacuum = math.fsum(
            (1 + s * p) * (1 + t * q) * f for (p, q), f in zip(SIGNS, factors, strict=True)
        ) / 4
        return distance, z_end, vacuum, result

    length_x, z_x, vacuum_x, law_x = endpoint(arm_x, arm_y, dx, dy)
    length_y, z_y, vacuum_y, law_y = endpoint(arm_y, arm_x, dy, dx)
    rho_x = length_y / (length_x + length_y)
    rho_y = length_x / (length_x + length_y)
    p_x, p_y = rho_x * z_x, rho_y * z_y
    p_x_cut, p_y_cut = rho_x * vacuum_x, rho_y * vacuum_y
    if abs(p_x + p_y - 1) > 1e-11:
        raise ValueError("Mismatched normalized probability in balanced arms")
    if abs(p_x_cut + p_y_cut - 1) > 1e-11:
        raise ValueError("Mismatched companion probability in balanced arms")
    split_check(law, law_x, law_y, p_x)
    # Both children have the same cut graph. Preserve the native fill edge,
    # if present, and erase only the increment created by this merge.
    return ((history.child(law_x, cut, p_x, p_x_cut), x),
            (history.child(law_y, cut, p_y, p_y_cut), y))


def history_cut_cost(root, child):
    variance = root.law.moment(1)
    if any(a > b + 1e-11 for a, b in zip(child.cut.coupling, child.law.coupling, strict=True)):
        raise ValueError("Companion is not obtained by weakening the physical graph")
    # Reconstruct the terminal cut directly from the same native histogram.
    direct = root.law.tilt(root.law.graph_likelihood(child.cut.coupling), child.cut.coupling)[1]
    cut_split_check(direct, child.cut, child.cut, 1.)
    child_variance = child.law.moment(1)
    deletion = child_variance - child.cut.moment(1)
    if abs(child_variance - variance) > 1e-11 or deletion < -1e-11:
        raise ValueError("Terminal susceptibility loss is inconsistent with calibration or GKS")
    return child.cut_mass * deletion


def susceptibility_budget(root, successful, stopped):
    variance = root.law.moment(1)
    groups = (successful, *stopped)
    costs = [math.fsum(history_cut_cost(root, child) for child in group) for group in groups]
    leaves = [child for group in groups for child in group]
    for weight in ("mass", "cut_mass"):
        if abs(math.fsum(getattr(child, weight) for child in leaves) - 1) > 1e-11:
            raise ValueError(f"Terminal {weight} did not sum to one")
    cut_cost = variance - root.cut.moment(1)
    error = abs(math.fsum(costs) - cut_cost)
    if error > 1e-11:
        raise ValueError("Physical susceptibility deletion budget did not close")
    crossing_cost = math.fsum(
        child.cut_mass * (child.law.moment(1) - child.law.cross_cut().moment(1))
        for child in successful
    )
    if not -1e-11 <= crossing_cost <= costs[0] + 1e-11:
        raise ValueError("Successful deletion budget did not split into nonnegative costs")
    return {
        "matched_native_cut_variance_loss_fraction": cut_cost / variance,
        "matched_cut_success_probability": math.fsum(child.cut_mass for child in successful),
        "matched_variance_budget_success_fraction": costs[0] / cut_cost,
        "matched_variance_budget_success_cross_only": crossing_cost / cut_cost,
        "matched_variance_budget_success_fill_only": (costs[0] - crossing_cost) / cut_cost,
        "matched_variance_budget_first_failure": costs[1] / cut_cost,
        "matched_variance_budget_second_failure": costs[2] / cut_cost,
        "matched_variance_budget_last_failure": costs[3] / cut_cost,
        "matched_variance_budget_error": error,
    }


def bundle_root(values):
    total = math.fsum(values[::4])
    rows = tuple(tuple(v / total for v in values[i:i + 4]) for i in range(0, len(values), 4))
    native = Law(rows, tuple(BETA if edge in GRID else 0. for edge in LINKS))
    return History(native, native.cross_cut())


def fit_bundle(values):
    root = bundle_root(values)
    native = root.law
    row_0, failure_0 = bidirectional_gate(root, 0, 1, 2)
    moved_rows, failure_1 = bidirectional_gate(row_0, 4, 5, 6)
    intermediate = []
    final = []
    failure_2 = []
    for first, a in balanced_ends(moved_rows, 1, 2, 3):
        for second, b in balanced_ends(first, 5, 6, 7):
            intermediate.append(second)
            one_source, stayed = bidirectional_gate(second, 1, 5, a)
            failure_2.append(stayed)
            for child, end in balanced_ends(one_source, 5, a, b):
                if sum(child.law.coupling[i] > 0 for i in CROSSINGS) != 1:
                    raise ValueError("Successful branch has not consolidated to one crossing")
                final.append((child, end))
    final_p = math.fsum(child.mass for child, _ in final)

    def average(values):
        return math.fsum(child.mass * v for (child, _), v in zip(final, values, strict=True)) / final_p

    fg = native.moment(2)
    variance = native.moment(1)
    cut = fg - root.cut.moment(2)
    pair_cut = math.fsum(child.mass * child.law.cut_supply() for child in intermediate) / moved_rows.mass
    success_cut = average(child.law.cut_supply() for child, _ in final)
    success_fgs = [child.law.moment(2) for child, _ in final]
    final_j = [child.law.coupling[link(5, end)] for child, end in final]
    budget = susceptibility_budget(root, [child for child, _ in final], ((failure_0,), (failure_1,), failure_2))
    return {
        "p_first_row": row_0.mass,
        "p_both_rows": moved_rows.mass,
        "p_final_given_both_rows": final_p / moved_rows.mass,
        "p_all_moves": final_p,
        "final_J_mean": average(final_j),
        "final_J_min": min(final_j),
        "final_J_max": max(final_j),
        "final_tanh_J_mean": average(map(math.tanh, final_j)),
        "native_FG_over_variance": fg / variance,
        "success_FG_relative_change": average(success_fgs) / fg - 1,
        "native_cut_supply_over_variance": cut / variance,
        "two_gate_cut_supply_over_native": pair_cut / cut,
        "success_cut_supply_over_variance": success_cut / variance,
        "success_cut_supply_over_native": success_cut / cut,
        "success_probability_weighted_cut_ratio": final_p * success_cut / cut,
        "min_native_local_state_probability": min(row[0] for row in native.rows),
        **budget,
    }


def fit_perpendicular_rescue(values):
    root = bundle_root(values)
    _, first_failure = bidirectional_gate(root, 0, 1, 2)
    dropped = link(0, 1)
    if first_failure.law.coupling[dropped] or first_failure.cut.coupling[dropped]:
        raise ValueError("Rescue requires that the first failure dropped the same-side arm")

    # Reroute the strengthened 0--2 crossing from the failed graph through
    # the perpendicular same-side neighbor 4, then merge with its 4--6 crossing.
    rerouted, second_failure = bidirectional_gate(first_failure, 0, 4, 2)
    success = balanced_ends(rerouted, 4, 2, 6)
    for child, _ in success:
        if sum(child.law.coupling[i] > 0 for i in CROSSINGS) != 3:
            raise ValueError("Perpendicular rescue did not leave three crossings")
    leaves = [child for child, _ in success] + [second_failure]
    for weight in ("mass", "cut_mass"):
        if abs(math.fsum(getattr(child, weight) for child in leaves)
               - getattr(first_failure, weight)) > 1e-11:
            raise ValueError(f"Rescue changed the first failure's {weight}")

    native_cost = root.law.moment(1) - root.cut.moment(1)
    first_cost = history_cut_cost(root, first_failure)
    rescue_cost = math.fsum(history_cut_cost(root, child) for child, _ in success)
    error = abs(rescue_cost + history_cut_cost(root, second_failure) - first_cost)
    if error > 1e-11:
        raise ValueError("Rescue did not conserve the first-failure deletion budget")
    rescue_p = math.fsum(child.mass for child, _ in success)
    rescue_p_cut = math.fsum(child.cut_mass for child, _ in success)
    fg_native = root.law.cut_supply()
    fg_failed = first_failure.law.cut_supply()
    fg_rescued = math.fsum(child.mass * child.law.cut_supply() for child, _ in success) / rescue_p
    final_strengths = [child.law.coupling[link(4, endpoint)] for child, endpoint in success]
    j_rescued = math.fsum(child.mass * j for (child, _), j in zip(success, final_strengths,
                                                               strict=True)) / rescue_p
    return {
        "first_failure_probability": first_failure.mass,
        "first_failure_cut_probability": first_failure.cut_mass,
        "rescue_probability_of_all_paths": rescue_p,
        "rescue_probability_given_first_failure": rescue_p / first_failure.mass,
        "rescue_cut_probability_of_all_paths": rescue_p_cut,
        "rescue_cut_probability_given_first_failure": rescue_p_cut / first_failure.cut_mass,
        "rescue_matched_budget_fraction_of_native": rescue_cost / native_cost,
        "rescue_matched_budget_fraction_of_first_failure": rescue_cost / first_cost,
        "failed_crossing_J_before_rescue": first_failure.law.coupling[link(0, 2)],
        "rescue_surviving_J_mean": j_rescued,
        "rescue_surviving_J_min": min(final_strengths),
        "rescue_surviving_J_max": max(final_strengths),
        "rescue_FG_cut_supply_over_first_failure": fg_rescued / fg_failed,
        "rescue_FG_cut_supply_over_native": fg_rescued / fg_native,
        "rescue_matched_budget_error": error,
    }


def main(paths, estimate, columns):
    # All files in one fit have the same lattice and block size.
    headers, blocks = set(), []
    for path in paths:
        with Path(path).open() as handle:
            headers.add(handle.readline().strip().split(" seed=")[0])
            blocks.extend([float(v) for v in line.split()] for line in handle if line.strip())
    if len(headers) != 1 or len(blocks) < 2 or any(len(block) != columns for block in blocks):
        raise ValueError(f"Expected at least two compatible {columns}-column sampler blocks")
    total = [math.fsum(column) for column in zip(*blocks, strict=True)]
    full = estimate(total)
    leave_one_out = [
        estimate([t - b for t, b in zip(total, block, strict=True)]) for block in blocks
    ]
    print(headers.pop(), f"blocks={len(blocks)} (delete-one-block jackknife SE)")
    for name, value in full.items():
        samples = [leave_out[name] for leave_out in leave_one_out]
        mean = math.fsum(samples) / len(samples)
        se = math.sqrt((1 - 1 / len(samples)) * math.fsum((v - mean) ** 2 for v in samples))
        print(f"{name:44} {value: .8g}  +/- {se:.2g}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    panel = {"--bundle": fit_bundle, "--bundle-rescue": fit_perpendicular_rescue}
    if mode in panel:
        main(sys.argv[2:], panel[mode], 512)
    else:
        main(sys.argv[1:], fit, 20)
