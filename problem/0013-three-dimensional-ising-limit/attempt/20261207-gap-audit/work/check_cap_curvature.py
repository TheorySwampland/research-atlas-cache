"""Check shifted curvature bounds with the original positive-cap transfer."""
import math

import numpy as np

from check_displacement import slice_transfer


BETA = 0.221654626


def cylinder_data(width, last):
    magnetization, advance = slice_transfer(width, BETA)
    pinned = np.zeros(len(magnetization))
    pinned[0] = 1
    edge = advance(pinned)
    center = np.dot(edge * magnetization, edge) / np.dot(edge, edge)
    marked = (magnetization - center) * edge
    plain, inserted = edge, marked
    log_scale = 0.0
    wall_cost = None
    free_energy, covariance = {}, {}
    for k in range(2, last + 1):
        partition = np.dot(edge, plain)
        free_energy[k] = log_scale + math.log(partition)
        if k == width:
            opposite_partition = np.dot(edge[::-1], plain)
            wall_cost = math.log(partition / opposite_partition)
        mean = np.dot(marked, plain) / partition
        covariance[k] = np.dot(marked, inserted) / partition - mean**2
        plain, inserted = advance(plain), advance(inserted)
        norm = np.linalg.norm(plain)
        plain, inserted = plain / norm, inserted / norm
        log_scale += math.log(norm)
    return free_energy, covariance, wall_cost


def verify(width):
    a = 1 / (1 + math.tanh(BETA))
    gamma = math.tanh(BETA)**2 * math.exp(-16 * BETA)
    energy, cov, wall_cost = cylinder_data(width, 4 * width + 6)
    delta = {k: energy[k] + energy[k + 2] - 2 * energy[k + 1]
             for k in range(2 * width, 4 * width + 5)}
    band = list(range(2 * width, 4 * width + 1))
    left = [delta[k] / (a*a * gamma * cov[k]) for k in band]
    right = [delta[k] / (a*a * cov[k + 2]) for k in band]
    assert min(left) >= 1 and max(right) <= 1
    for shift in range(1, 5):
        factor = math.exp(2 * shift * wall_cost / width)
        for k in band:
            assert delta[k + shift] <= factor * delta[k] + 1e-12

    def cost(u):
        return (energy[2 * width + u] + energy[4 * width + u]
                - 2 * energy[3 * width + u])
    triangle = a*a * sum(cov[2 * width + i + j + 2]
                         for i in range(width) for j in range(width))
    assert cost(0) <= triangle <= cost(2) / gamma
    print(f"{width}  {min(left):.5f}  {max(right):.7f}  "
          f"{cost(0):.9f}  {triangle:.9f}  {cost(2):.9f}  {cost(4):.9f}")


if __name__ == "__main__":
    print("W  min_lower_ratio  max_upper_ratio  D0  a^2*T  D2  D4")
    for w in (2, 3, 4):
        verify(w)
