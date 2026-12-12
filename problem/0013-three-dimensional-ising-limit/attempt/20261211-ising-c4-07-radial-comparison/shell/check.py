"""Finite checks for the algebra in reverse.md and local links. Standard library only."""

from itertools import product
from math import cosh, exp, fsum, sinh, sqrt, tanh
from pathlib import Path
import re


def verify_star(beta):
    spins = tuple(product((-1, 1), repeat=5))
    uniform = len(spins)
    neighbors = tuple(product((-1, 1), repeat=4))
    slope = fsum(tanh(beta * sum(y)) * y[0] for y in neighbors) / len(neighbors)
    residual = {y: tanh(beta * sum(y)) - slope * sum(y) for y in neighbors}
    variance = fsum(v * v for v in residual.values()) / len(neighbors)
    assert variance > 0
    alpha = {
        x: -residual[x[1:]]
        + x[0] * (variance - residual[x[1:]] * tanh(beta * sum(x[1:])))
        for x in spins
    }
    assert abs(fsum(alpha.values())) < 1e-12
    for j in range(5):
        assert abs(fsum(alpha[x] * x[j] for x in spins)) < 1e-12

    def horizontal(x):
        return x[0] * sum(x[1:]) + x[1] * x[2] + x[3] * x[4]

    def ab(x, y):
        return exp(beta * sum(a * b for a, b in zip(x, y)))

    def change(x, j, a):
        return x[:j] + (a,) + x[j + 1 :]

    # Perron boundary of a symmetric horizontal star with two additional leaf edges.
    q = dict.fromkeys(spins, 1.0)
    v = {x: exp(beta * horizontal(x) / 2) for x in spins}
    transfer = {(x, y): ab(x, y) for x in spins for y in spins}
    for _ in range(500):
        z = {x: v[x] * fsum(transfer[x, y] * v[y] * q[y] for y in spins)
             for x in spins}
        norm = sqrt(fsum(a * a for a in z.values()))
        z = {x: a / norm for x, a in z.items()}
        delta = max(abs(z[x] - q[x]) for x in spins)
        q = z
        if delta < 1e-15:
            break
    assert delta < 1e-14
    rho = {x: v[x] * q[x] for x in spins}
    joint = {(x, y): rho[x] * rho[y] * transfer[x, y] for x in spins for y in spins}
    total = fsum(joint.values())
    marg = {x: fsum(joint[x, y] for y in spins) for x in spins}
    prob = {(x, y): w / marg[x] for (x, y), w in joint.items()}
    density = {k: w * uniform**2 / total for k, w in joint.items()}
    psi = {(x, y): alpha[x] * y[0] / density[x, y] for x in spins for y in spins}
    jac = {x: fsum(prob[x, y] / density[x, y] for y in spins) for x in spins}

    def local(j, x, transpose):
        return fsum(
            a * b * prob[change(x, j, b), y] *
            (psi[y, change(x, j, a)] if transpose else psi[change(x, j, a), y])
            for a, b in product((-1, 1), repeat=2) for y in spins
        )

    errors = []
    values = []
    for j in range(5):
        for x in spins:
            errors.append(abs(local(j, x, True)))
            val = local(j, x, False)
            expected = 0.0
            if j == 0:
                expected = (2 * variance * sinh(2 * beta) * cosh(beta * sum(x[1:]))
                            * sqrt(jac[change(x, 0, 1)] * jac[change(x, 0, -1)]))
                values.append(val)
            errors.append(abs(val - expected))
    print(f"beta={beta:.4g} error={max(errors):.3g} minimum={min(values):.6g}")
    assert min(values) > 0 and max(errors) < 2e-11


def verify_document():
    root = Path(__file__).resolve().parent
    links = 0
    for path in root.glob("*.md"):
        data = path.read_text()
        assert data.count("$$") % 2 == 0, path
        assert data.count("$") % 2 == 0, path
        assert "\x00" not in data, path
        for target in re.findall(r"\]\(([^)]+\.(?:md|py)(?:#[^)]*)?)\)", data):
            if "://" in target:
                continue
            link = target.split("#", 1)[0]
            if link:
                assert (root / link).exists(), (path.name, target)
                links += 1
    print(f"checked {links} relative link targets")


if __name__ == "__main__":
    for coupling in (0.1, 0.22, 0.37, 0.6):
        verify_star(coupling)
    verify_document()
