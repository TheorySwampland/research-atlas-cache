"""projection.md (3)–(4).  Bits from least to most significant are d,a,b,j,J."""


def all_spaces(width, even_only):
    even = tuple(x for x in range(1 << width) if not even_only or x.bit_count() % 2 == 0)
    spaces = {frozenset({0})}
    while spaces:
        yield from spaces
        spaces = {
            space.union(x ^ y for y in space)
            for space in spaces
            for x in even
            if x not in space
        }


def polynomial():
    d, a, b, j, J = range(5)
    yield -1, ((d, a, b), (j, J))
    yield 1, ((d, a, b), (j,), (J,))
    yield 1, ((d, j), (a, b, J))
    yield -1, ((d,), (j,), (a, b, J))
    yield 1, ((d,), (j, J), (a, b))
    yield -1, ((j,), (d, J), (a, b))
    yield -2, ((d,), (j, J), (a,), (b,))
    yield 2, ((j,), (d, J), (a,), (b,))
    for x, y in ((a, b), (b, a)):
        yield 1, ((x,), (j, J), (d, y))
        yield -1, ((x,), (j,), (J,), (d, y))
        yield -1, ((x,), (d, j), (y, J))
        yield 1, ((x,), (d,), (j,), (y, J))


def weight(space, rows, width=5):
    assert sorted(x for row in rows for x in row) == list(range(width))
    r = sum(1 << x for i, row in enumerate(rows) if i & 1 for x in row)
    s = sum(1 << x for i, row in enumerate(rows) if i & 2 for x in row)
    return sum(
        (-1) ** ((s & v).bit_count() % 2)
        for v in space
        if all(((v ^ r) & w).bit_count() % 2 == 0 for w in space)
    )


def span(*bits):
    space = frozenset({0})
    for word in bits:
        x = int(word[::-1], 2)
        space = space.union(x ^ y for y in space)
    return space


def main():
    positive = {
        span("10100", "11011"),
        span("11000", "10111"),
        span("11110", "00011"),
        span("11000", "10100", "00011"),
    }
    p = 24
    checked = set()
    for space in all_spaces(5, True):
        if p in space or all((w & p) in (0, p) for w in space):
            value = sum(c * weight(space, rows) for c, rows in polynomial())
            assert value == 8 * (space in positive), (space, value)
            checked.add(space)
    assert len(checked) == 27 and positive <= checked
    print("27 spaces checked, four positive, all other contributions zero.")


def check_loss():
    """loss.md (1)–(2), arbitrary binary subspaces of dimension at most four."""
    d, a, b, c = range(4)
    positive = [0] * 5
    checked = set()
    for space in all_spaces(4, False):
        value = -weight(space, ((d, a, b, c),), 4)
        value += weight(space, ((d,), (a, b, c)), 4)
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            value += weight(space, ((d, x), (y, z)), 4)
            value -= weight(space, ((d,), (x,), (y, z)), 4)
        assert value in (0, 4)
        checked.add(space)
        positive[len(space).bit_length() - 1] += value == 4
    assert len(checked) == 67 and positive == [0, 4, 12, 4, 0]
    print("67 spaces checked for loss.md, 20 positive, all others zero.")


if __name__ == "__main__":
    main()
    check_loss()
