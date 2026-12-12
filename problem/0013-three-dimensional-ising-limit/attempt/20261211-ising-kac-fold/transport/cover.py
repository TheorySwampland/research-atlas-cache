"""Exact spin second moment on C_3 x C_3 x C_L, exp(2 beta) = 2."""
from fractions import Fraction

WIDTH = 3
AREA = WIDTH**2
STATES = 1 << AREA


def spin(state, x, y):
    return 2 * ((state >> (x % WIDTH + WIDTH * (y % WIDTH))) & 1) - 1


def layer_weight(state):
    identical = sum(
        spin(state, x, y) == spin(state, x + dx, y + dy)
        for x in range(WIDTH)
        for y in range(WIDTH)
        for dx, dy in [(1, 0), (0, 1)]
    )
    return 1 << identical


def layer_field(state):
    return sum(
        (2 if x == 0 else -1) * spin(state, x, y)
        for x in range(WIDTH)
        for y in range(WIDTH)
    )


WEIGHT = [layer_weight(s) for s in range(STATES)]
FIELD = [layer_field(s) for s in range(STATES)]


def multiply(row):
    """Multiply a row on the right by the transfer matrix D [[2,1],[1,2]]^tensor AREA."""
    values = [x * d for x, d in zip(row, WEIGHT)]
    for axis in range(AREA):
        step = 1 << axis
        for block in range(0, STATES, step * 2):
            for i in range(block, block + step):
                a, b = values[i], values[i + step]
                values[i], values[i + step] = 2 * a + b, a + 2 * b
    return values


def compare(lengths):
    partition = {n: 0 for n in lengths}
    second = {n: 0 for n in lengths}
    for start in range(STATES):
        row = [0] * STATES
        row[start] = 1
        history = [row]
        for _ in range(max(lengths)):
            history.append(multiply(history[-1]))
        for n in lengths:
            partition[n] += history[n][start]
            # Reversal symmetry gives (T^a)_{j,i} = D_j (T^a)_{i,j} / D_i.
            weighted = 0
            for j, field in enumerate(FIELD):
                if field:
                    paths = sum(history[r][j] * history[n - r][j] for r in range(n))
                    weighted += WEIGHT[j] * field * paths
            assert weighted % WEIGHT[start] == 0
            second[n] += n * FIELD[start] * (weighted // WEIGHT[start])
    answer = {}
    for n in lengths:
        answer[n] = Fraction(second[n], 2 * AREA * n * partition[n])
        print(n, partition[n], second[n], answer[n])
    return answer


if __name__ == "__main__":
    value = compare([4, 8])
    difference = value[8] - value[4]
    print("difference", difference, float(difference))
    assert Fraction(-153, 10**6) < difference < Fraction(-151, 10**6)
