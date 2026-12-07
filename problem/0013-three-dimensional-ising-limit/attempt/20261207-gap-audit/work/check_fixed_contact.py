"""Summarize fixed-root prices and check the four-site W=2 calibration by transfer."""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

from check_wall_root import SquareColumn


def main():
    data = Path(__file__).resolve().parents[1]/'output'
    groups = defaultdict(list)
    with (data/'fixed-contact-price.tsv').open() as stream:
        for r in csv.DictReader(stream, delimiter='\t'):
            counts = np.fromstring(r['successes'], sep=',')
            groups[r['geometry'], int(r['row'])].append(counts/int(r['sweeps']))
    for key, chains in sorted(groups.items()):
        a = np.stack(chains)
        price = a.mean()
        se = max(a.std(ddof=1)/np.sqrt(a.size), a.mean(axis=1).std(ddof=1)/np.sqrt(len(a)))
        print(*key, 'R', price, se, 'minus_log_R_squared', -2*np.log(price), 2*se/price)

    with (data/'fixed-contact-calibration.tsv').open() as stream:
        root = next(csv.DictReader(stream, delimiter='\t'))
    model = SquareColumn(.221654626)
    levels = int(root['k'])-1
    active = [15]*levels
    rest = active.copy()
    for v in map(int, root['vertices'].split(',')):
        rest[v//4] ^= 1 << (v%4)
    # Both wings have two free layers including the cap itself.
    wing = [15,15]
    ref = model.partition(rest, model.beta)/model.partition(active, model.beta)
    ref *= model.partition(wing+active+wing)/model.partition(wing+rest+wing)
    print('calibration transfer R', ref)
    assert abs(ref-.94641238129027)<1e-12


if __name__ == '__main__':
    main()
