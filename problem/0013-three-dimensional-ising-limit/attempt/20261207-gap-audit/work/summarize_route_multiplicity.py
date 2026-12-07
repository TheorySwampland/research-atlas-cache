from pathlib import Path
from math import sqrt
from statistics import mean
import sys


def rows(path):
    return {(int(a[0]), int(a[1])): list(map(float, a))
            for line in Path(path).read_text().splitlines() if line and not line.startswith('#')
            for a in [line.split()]}


def report(new, old):
    data, baseline = rows(new), rows(old)
    assert data.keys() == baseline.keys()
    for key, a in data.items():
        ref = baseline[key]
        assert a[:5] == ref[:5] and a[5] == ref[15] and a[12] == ref[7]
        assert all(x >= y for x, y in zip(a[5:13], a[6:13]))
        if len(a) == 21:
            assert a[13] == a[5] and a[20] == a[12]
            assert all(x >= y for x, y in zip(a[13:], a[14:]))
    for w in sorted({k[0] for k in data}):
        vals = [a for (width, _), a in data.items() if width == w]
        n = len(vals)
        print('W', w)
        for i in range(5, len(vals[0])):
            def estimate(sub, gap):
                return sum(a[i] - (a[12] if gap else 0) for a in sub) / sum(a[4] for a in sub)
            result = []
            for gap in (False, True):
                ps = [estimate(vals[:j] + vals[j+1:], gap) for j in range(n)]
                err = sqrt((n-1)/n * sum((x-mean(ps))**2 for x in ps))
                result += [round(estimate(vals, gap), 6), round(err, 6)]
            print(('ratio' if i < 13 else 'contact'), (i-5) % 8, *result)


if __name__ == '__main__':
    report(sys.argv[1], sys.argv[2])
