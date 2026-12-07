"""Exact subset summation of the unique-contact root in a 2 by 2 column."""
import math

import numpy as np


class SquareColumn:
    def __init__(self, beta):
        self.beta = beta
        states = np.arange(16)[:, None]
        self.sign = 1 - 2 * ((states >> np.arange(4)) & 1)
        self.slice = np.stack([self.sign * ((mask >> np.arange(4)) & 1)
                               for mask in range(16)])
        self.local = []
        for spins in self.slice:
            energy = sum(spins[:, i] * spins[:, j]
                         for i, j in [(0, 1), (2, 3), (0, 2), (1, 3)])
            self.local.append(np.exp(beta * energy) / 16)
        self.vertical = np.exp(beta * np.einsum("aix,bjx->abij", self.slice, self.slice))

    def partition(self, masks, wall=0., marks=()):
        # Every absent spin has an independent normalized trace of one.
        vec = None
        for j, mask in enumerate(masks):
            weights = self.local[mask].copy()
            if j == 0 or j == len(masks) - 1:
                weights *= np.exp(wall * self.slice[mask].sum(axis=1))
            for plane, point in marks:
                if j == plane:
                    weights *= self.sign[:, point]
            if vec is not None:
                weights *= vec @ self.vertical[masks[j-1], mask]
            vec = weights
        return float(vec.sum())

    def physical(self, layers):
        masks = [15] * layers
        def value(*marks):
            return self.partition(masks, self.beta, marks)
        z = value()
        cov = 0.
        for y, multiplicity in [(0, 4), (1, 8), (3, 4)]:
            left, right = (0, 0), (layers - 1, y)
            cov += multiplicity * (value(left, right)/z - value(left)*value(right)/z**2)
        return cov


def compare(column, k):
    depth = k - 3  # active layers strictly between the two near-cap layers
    count = 1 << (4*depth)
    full = count - 1
    masks = [tuple((subset >> (4*j)) & 15 for j in range(depth))
             for subset in range(count)]
    vac2 = np.array([column.partition(row)**2 for row in masks])
    zcap = column.partition([15]*(depth+2), column.beta)
    zfree = column.partition([15]*(depth+6))
    leaf = (math.sinh(column.beta) * math.cosh(column.beta))**2
    single, released = 0., 0.
    for y, multiplicity in [(0, 4), (1, 8), (3, 4)]:
        target = 1 | (1 << (4*(depth-1)+y))
        root_weight = {}
        for subset, row in enumerate(masks):
            if subset & target != target:
                continue
            spin_z = column.partition(row, marks=((0, 0), (depth-1, y)))
            weight = math.sqrt(vac2[subset]) * spin_z
            optional = subset ^ target
            omit = optional
            while omit:
                weight -= root_weight[subset ^ omit] * vac2[omit]
                omit = (omit - 1) & optional
            root_weight[subset] = weight
            assert weight >= -1e-11
            rest = (14,) + masks[full ^ subset] + (15 ^ (1 << y),)
            physical_rest = column.partition(rest, column.beta)
            free_rest = column.partition((15, 15) + rest + (15, 15))
            factor = multiplicity * leaf * weight
            single += factor * (physical_rest/zcap)**2
            released += factor * (free_rest/zfree)**2
    total = column.physical(depth+2)
    shorter = column.physical(depth) if depth > 1 else None
    # At depth one each remaining spin sees both wall fields; test only k>=5.
    if shorter is not None:
        lower = math.tanh(column.beta)**2 * math.exp(-8*column.beta) * shorter
        assert 0 < lower <= single * (1+1e-9)
    assert 0 < single <= min(total, released)*(1+1e-9)
    return (k, total, single, released)


if __name__ == "__main__":
    print("beta k native_total native_single released_single")
    for beta in (.221654626, .36):
        for k in (4, 5, 6):
            print(beta, *compare(SquareColumn(beta), k), flush=True)
