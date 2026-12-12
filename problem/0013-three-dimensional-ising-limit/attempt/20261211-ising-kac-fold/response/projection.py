"""projection.md (3)–(4).  Bits from least to most significant are d,a,b,j,J."""


def all_spaces():
    even = tuple(x for x in range(32) if x.bit_count() % 2 == 0)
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


def weight(space, rows):
    assert sorted(x for row in rows for x in row) == list(range(5))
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
    for space in all_spaces():
        if p in space or all((w & p) in (0, p) for w in space):
            value = sum(c * weight(space, rows) for c, rows in polynomial())
            assert value == 8 * (space in positive), (space, value)
            checked.add(space)
    assert len(checked) == 27 and positive <= checked
    print("27 spaces checked, four positive, all other contributions zero.")


if __name__ == "__main__":
    main()
