"""Compare the lower-dimensional source contours with the physical edge residues."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from runpy import run_path

data = run_path(str(Path(__file__).with_name("check-common-triple-physical-poles.py")))
K, det, eta, E, s = (data["data"][n] for n in ("K", "det", "k", "E", "s"))
a, b, c = (data[n] for n in ("a", "b", "c"))
eta = eta[3:]
expected_slopes = (
    (56, -406, -406, 584),
    (-1, 164, -826, 1946),
    (Fraction(-43, 3), Fraction(452, 3), Fraction(518, 3), Fraction(-868, 3)),
)
directions = (E[0], E[-1], [x-s*y for x, y in zip(E[0], E[1])])
axis_variables = (a, b, c)
for i, (v, axis) in enumerate(zip(directions, axis_variables)):
    # Evaluate a rank-one pencil at 0 and 1 to find each exact slope.
    shifted = [[e_j - eta_j*w for e_j, w in zip(e, v)] for e, eta_j in zip(E, eta)]
    slopes = tuple(K(det(shifted[j:j+3]))/det(E[j:j+3])-1 for j in range(4))
    rational_slopes = tuple(Fraction(str(z)) for z in slopes)
    assert Counter(rational_slopes) == Counter(expected_slopes[i])
    residue_sum = K.one  # residue at the lower endpoint u=0
    for j, slope in enumerate(slopes):
        if rational_slopes[j] <= 0:
            continue
        pole = -1 / (slope * axis)
        remaining = K.one
        for m, other in enumerate(slopes):
            if m != j:
                remaining *= 1 + other * axis * pole
        residue_sum += 1 / (pole * (1-pole) * slope * axis * remaining)
    other_axes = tuple(j for j in range(3) if i != j)
    assert residue_sum == data["edges"][other_axes]
print("All three physical edge coefficients equal the lower endpoint plus negative-axis residues.")
