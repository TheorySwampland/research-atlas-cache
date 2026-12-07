"""Enumerate all 4 by 4 layer states to check the two FK estimators."""
import numpy as np


WIDTH = 4
BETA = 0.221654626
SITES = WIDTH**2
states = np.arange(1 << SITES)
signs = 1 - 2 * ((states[:, None] >> np.arange(SITES)) & 1)
grid = np.arange(SITES).reshape(WIDTH, WIDTH)
edges = list(zip(grid[:, 1:].flat, grid[:, :-1].flat))
edges.extend(zip(grid[1:, :].flat, grid[:-1, :].flat))
within = np.exp(BETA * sum(signs[:, i] * signs[:, j] for i, j in edges))
site = signs[:, grid[1, 1]]


def next_layer(weight):
    """Contract the sixteen independent vertical bond kernels."""
    aligned, opposite = np.exp(BETA), np.exp(-BETA)
    out = weight.copy()
    for bit in range(SITES):
        pair = out.reshape(-1, 2, 1 << bit)
        a = pair[:, 0, :].copy()
        b = pair[:, 1, :].copy()
        pair[:, 0, :] = aligned * a + opposite * b
        pair[:, 1, :] = opposite * a + aligned * b
    return within * out


def moment(low, high, marked_layers, positive_ends):
    weight = within.copy()
    if positive_ends:
        weight[1:] = 0  # all spins positive in state zero
    marked = weight.copy()
    for z in range(low + 1, high + 1):
        weight = next_layer(weight)
        marked = next_layer(marked)
        if z in marked_layers:
            marked *= site
        normalizer = weight.sum()
        weight /= normalizer
        marked /= normalizer
    if positive_ends:
        return marked[0] / weight[0]
    return marked.sum() / weight.sum()


if __name__ == "__main__":
    # Both windows are single sites at W=4. Under ++ the site's
    # magnetization equals the probability it is in the boundary cluster.
    print("wall avoidance", 1 - moment(0, 12, {4}, True))
    print("free correlation", moment(-4, 12, {-1, 4}, False))
