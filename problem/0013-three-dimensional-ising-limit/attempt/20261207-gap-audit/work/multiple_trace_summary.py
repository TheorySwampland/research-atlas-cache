"""Evaluate ratio estimates and delete-one independent-chain uncertainties."""
from math import sqrt
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "output"
METRIC = ("all", "separated_ends", "trace_one_r0", "trace_two_r0",
          "trace_one_r1", "trace_two_r1", "root_one_r0", "root_two_r0",
          "root_one_r1", "root_two_r1")


def estimate(rows, coeff, denominator):
    def ratio(data):
        sums = [sum(row[j] for row in data) for j in range(10)]
        return sum(w * sums[j] for j, w in coeff.items()) / sums[denominator]
    n = len(rows)
    leave = [ratio(rows[:j] + rows[j + 1:]) for j in range(n)]
    center = sum(leave) / n
    error = sqrt((n - 1) / n * sum((u - center) ** 2 for u in leave))
    return ratio(rows), error


def summarize(path):
    raw = [list(map(float, row.split())) for row in path.read_text().splitlines()]
    assert len(raw) >= 2 and all(len(row) == 24 for row in raw)
    assert len({tuple(row[j] for j in (0, 2, 3)) for row in raw}) == 1
    assert len({row[1] for row in raw}) == len(raw)
    samples = [row[4:14] for row in raw]
    for row in samples:
        assert row[0] >= row[1] >= max(row[6:])
        for offset in (2, 6):
            a,b,c,d = row[offset:offset+4]
            assert min(a,d) >= b and c >= max(a,d)
        assert all(row[j+4] >= row[j] for j in range(2,6))
    name = path.stem.removeprefix("multiple-trace-")
    output = []
    def add(title, coef, den, count):
        value, se = estimate(samples, coef, den)
        output.append(f"{name}\t{title}\t{value:.9g}\t{se:.5g}\t{count}")
    for j in range(1, 10):
        count = int(sum(row[14+j] for row in raw))
        add(METRIC[j], {j: 1}, 0, count)
        if j in (3,5,7,9):
            add(METRIC[j] + "_given_one", {j: 1}, j-1, count)
    for j in (3,5):
        add(METRIC[j+4] + "_minus_trace", {j+4: 1, j: -1}, 0,
            int(sum(row[14+j+4] - row[14+j] for row in raw)))
    return output


def main():
    files = sorted(p for p in OUT.glob("multiple-trace-*.tsv")
                   if any(token in p.name for token in ("chain-", "confirm-", "extended-")))
    print("batch\tmetric\testimate\tchain_jackknife_se\tobserved_events")
    for p in files:
        print("\n".join(summarize(p)))


if __name__ == "__main__":
    main()
