"""Read paired seam reports and bound the incremental variance charge."""
import csv
import json
import math
from pathlib import Path
from statistics import mean, pstdev, pvariance

OUTPUT = Path(__file__).resolve().parent.parent / "output"
STAGES = (8, 32, 128)


def read_chain(path):
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    draws = [rows[i:i+3] for i in range(0, len(rows), 3)]
    if not draws or any(tuple(int(r["stage"]) for r in draw) != STAGES for draw in draws):
        raise ValueError(f"missing or misordered stages in {path}")
    return draws


def estimate(chains, before, after):
    draws = [draw for chain in chains for draw in chain]
    unit = mean(float(r["t16"]) for draw in draws for r in draw)
    gain = mean(float(d[after]["k4"])-float(d[before]["k4"]) for d in draws) / unit**2
    charge = 3*pvariance(float(d[after]["t16"])-float(d[before]["v4"]) for d in draws) / unit**2
    return {"fourth_gain": gain, "charge_upper": charge, "net_lower": gain-charge}


def main():
    panels = []
    for side in (32, 64, 128):
        paths = [OUTPUT/"raw"/"seam-forest"/f"reveal-{side}-{i}-256.csv" for i in range(4)]
        chains = [read_chain(path) for path in paths]
        if len({len(chain) for chain in chains}) != 1:
            raise ValueError("different lengths for equally weighted chains")
        for s,t in ((0,1),(1,2),(0,2)):
            center = estimate(chains,s,t)
            leaves = [estimate(chains[:i]+chains[i+1:],s,t) for i in range(4)]
            se = {k:math.sqrt(3)*pstdev(x[k] for x in leaves) for k in center}
            panels.append(dict(L=side, before=STAGES[s], after=STAGES[t], central=center,
                               chain_se=se, files=[str(path.relative_to(OUTPUT)) for path in paths]))
    (OUTPUT/"seam-forest-increment.json").write_text(json.dumps(panels,indent=2)+"\n")


if __name__ == "__main__":
    main()
