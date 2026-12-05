"""Check the interface expansion in two reflected halves by exact spin sums."""

from fractions import Fraction as F
from itertools import combinations, product
import json
from math import prod
from pathlib import Path

from sympy import Matrix, eye


def spin_sum_check():
    # Each half is an open 3-by-2 rectangle. Four sites are possible ports.
    edges = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    configs = list(product((-1, 1), repeat=6))
    base = [2 ** sum(spin[u] == spin[v] for u, v in edges) for spin in configs]
    total = sum(base)

    def g(sites):
        return F(sum(weight * prod(spin[i] for i in sites)
                     for spin, weight in zip(configs, base)), total)

    t = F(1, 3)  # all equal-to-unequal edge ratios are two
    records = []
    for count in range(1, 5):
        ports = list(range(count))
        part = F(0)
        for order in range(0, count + 1, 2):
            part += t ** order * sum(g(subset) ** 2 for subset in combinations(ports, order))
        direct = [0] * 7  # the partition function and six moments
        for i, left in enumerate(configs):
            for j, right in enumerate(configs):
                w = base[i] * base[j] * 2 ** sum(left[k] == right[k] for k in ports)
                a, b, c, d = left[4], left[5], right[4], right[5]
                terms = (1, a*b, a*c, a*d, b*c, b*d, a*b*c*d)
                for k, val in enumerate(terms):
                    direct[k] += w * val
        z = direct[0]
        assert F(z, total**2) == F(3, 2) ** count * part
        ab, ac, ad, bc, bd, abcd = [F(v, z) for v in direct[1:]]
        # Left and right are mirror halves.
        wick = ab**2 + ac*bd + ad*bc
        deficit = wick - abcd
        port_mass = 2*t**2 * sum(g((4, k))**2 * g((5, k))**2 for k in ports)
        certificate = port_mass / part**2
        assert 0 < certificate <= deficit
        assert (certificate == deficit) == (count == 1)
        A = Matrix([[g((i, j)) if i != j else 0 for j in ports] for i in ports])
        assert t * max(sum(A.row(i)) for i in ports) < 1
        determinant = F((eye(count) - t**2 * A**2).det())
        assert 0 < part**2 * determinant <= 1
        records.append({"ports": count, "interface_multiplier": str(part),
                        "determinant": str(determinant), "singleton_bound": str(certificate),
                        "full_graph_deficit": str(deficit)})
    return records


def finite_window():
    data = Path(__file__).resolve().parents[1] / "output" / "wide-separator-verification.json"
    slab = json.loads(data.read_text())["uniform_slabs"][0]
    mass = F(slab["opposite_sign_first_two_bond_certificate"]) * F(slab["opposite_wick_denominator"])
    relative = mass / (32 * 3 * F(5, 4)**4)
    assert relative > F(58966, 10**14)
    return {"sum_of_ordinary_deficits_lower": str(mass),
            "maximum_bulk_relative_deficit_lower": str(relative)}


if __name__ == "__main__":
    print(json.dumps({"open_prism_transfer": finite_window(),
                      "finite_interface": spin_sum_check()}, indent=2))
